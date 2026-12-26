"""Get the weather forecast by coordinates from the NOAA API"""

from collections import defaultdict
from datetime import datetime, time, timedelta

from SunCastPy.data.zones_url import SJU_ZONES
from SunCastPy.models.NOAA.alerts import get_alerts
from SunCastPy.models.NOAA.forecast import Forecast
from SunCastPy.models.NOAA.weekly_forecast import WeeklyForecast
from SunCastPy.utils.utils import (
    get_api_details,
    get_forecast_location_name,
    get_hourly_forecast_url,
    get_hourly_forecast_zone_url,
    get_request,
    verify_list_options,
)


# pylint: disable=too-many-instance-attributes,too-many-arguments,too-many-arguments
class LocalForecast:
    """Retrieve local weather data from NOAA. A location is required.

    Attributes:
        city (str): City or municipality name. Required if
                `latitude and longitude` are not provided. Defaults to None.
        latitude (float): Latitude coordinate. Required (along with `longitude`) if
                `city` is not provided. Defaults to None.
        longitude (float): Longitude coordinate. Required (along with `latitude`) if
                `city` is not provided. Defaults to None.
        summarize (bool): Summarize the forecast data by grouping overlapping timeframes
            without weather changes.
        limit (int): Maximum number of forecast entries.

    Raises:
        ValueError: If neither city nor both coordinates are provided.
    """

    def __init__(
        self,
        latitude: float | None = None,
        longitude: float | None = None,
        city: str | None = None,
        summarize: bool = False,
        limit: int = 8,
    ) -> None:
        _details: dict[str, dict] = {}
        _periods: str = ""
        self.periods: list[dict] = [{}]
        self.location: str = ""
        if city:
            self.location = verify_list_options(city, list(SJU_ZONES))
            _periods = SJU_ZONES[city]["url"]
            self.zone = SJU_ZONES[city]["forecastZone"].split("/")[-1]
        elif latitude is not None and longitude is not None:
            _details = get_api_details(latitude=latitude, longitude=longitude)
            self.location = get_forecast_location_name(
                get_hourly_forecast_zone_url(_details)
            )
            _periods = get_hourly_forecast_url(_details)
            self.zone = _details["properties"]["forecastZone"].split("/")[-1]
        else:
            raise ValueError("Missing city or latitude and longitude")
        self.alerts = get_alerts(self.zone)
        self.periods = get_request(_periods)["properties"]["periods"]
        self.forecast: list[Forecast] = [Forecast(**p) for p in self.periods]
        self.forecast = self.limit_forecast(limit=limit)
        if summarize:
            self.forecast = self._summarize_time_slots()

    def to_dict(self) -> dict:
        """Convert the LocalForecast to a dictionary.

        Returns:
            dict: Dict object representing the LocalForecast.
        """
        return {
            "location": self.location,
            "forecast": [
                forecast.model_dump(mode="json") for forecast in self.forecast
            ],
        }

    def group_by(self, group_by: str) -> dict[str, list[Forecast]]:
        """Filter the weather by forecast or date

        Args:
            group_by (str): [forecast, date]

        Returns:
            dict[str, list[Forecast]] | LocalForecast: Grouped data
        """
        match group_by:
            case "forecast":
                return self.group_by_forecast()
            case "date":
                return self.group_by_date().weekly
            case _:
                raise ValueError("No valid grouping method provided")

    def group_by_forecast(self) -> dict[str, list[Forecast]]:
        """Group the weather periods by forecast name.

        Returns:
            dict: Data with grouped weather forecast names.
        """
        result: dict = defaultdict(list)

        for current in self.forecast:
            result[current.short_forecast].append(current)

        return dict(result)

    def group_by_date(self) -> WeeklyForecast:
        """Return a WeeklyForecast view of the data."""
        return WeeklyForecast(self.forecast)

    def limit_forecast(self, limit: int) -> list[Forecast]:
        """Limit the forecast to the next input days.

        Args:
            limit (int): Days to limit the forecast

        Returns:
            list[Forecast]: Forecast list with limited days
        """
        _max_limit = 9

        if limit not in range(1, _max_limit):
            raise ValueError("Invalid number of days to limit the forecast.")
        # Count starts at 0
        limit -= 1
        start_time = self.forecast[0].start_time
        tz = start_time.tzinfo

        # Get future date in SAME timezone
        future_date = (start_time + timedelta(days=limit)).date()

        # Build end-of-day WITH timezone
        deadline = datetime.combine(future_date, time.max, tzinfo=tz)

        tmp = []
        for item in self.forecast:
            target_date = item.start_time
            if start_time <= target_date < deadline:
                tmp.append(item)

        return tmp

    def _summarize_time_slots(self) -> list[Forecast]:
        """Join concurrent time slots to tell when the forecast will change.
        E.g. Rain from 6 am - 10 am

        Args:
            data (list[ShortForecast]): Data containing the forecast information

        Returns:
            dict: Data with summarized time periods
        """
        # Start with an empty list to avoid having to check the first element
        result: list[Forecast] = []

        for current in self.forecast:
            # Make sure the climate stays the same before updating the end time
            current_forecast = current.short_forecast
            current_date = current.day_name
            if not result:
                result = [current]
            # See if the previous entry has the same value
            elif result[-1].short_forecast == current_forecast:
                # Verify that the previous end time matches the current start time
                # E.g [4-5, 5-6] -> [4-6]
                if result[-1].day_name != current_date:
                    result.append(current)
                elif (
                    result[-1].probability_of_precipitation
                    == current.probability_of_precipitation
                ):
                    if result[-1].end_time == current.start_time:
                        result[-1].end_time = current.end_time
                else:
                    result.append(current)
            else:
                result.append(current)

        return result
