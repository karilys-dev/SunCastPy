"""Module that creates a report for a zone"""

import logging
from pathlib import Path

from SunCastPy.data.zones_url import SJU_ZONES_GROUPED
from SunCastPy.models.NOAA.alerts import Alerts
from SunCastPy.models.NOAA.base_local_forecast import LocalForecast
from SunCastPy.models.NOAA.forecast import Forecast
from SunCastPy.models.NOAA.weekly_forecast import weekly_to_dict
from SunCastPy.utils.current_weather import print_current_weather
from SunCastPy.utils.export_file import export_html, export_json
from SunCastPy.utils.html_renderer import render_html, render_index
from SunCastPy.utils.utils import verify_list_options

logger = logging.getLogger(__name__)


def get_forecast_all_cities_in_zone(
    zone_name: str,
    summarize: bool,
    limit: int,
) -> tuple[
    dict[str, dict[str, list[Forecast]]],
    Alerts,
]:  # skipped: reason covered in robot framework
    """Given a zone name get the forecast for all of the corresponding cities

    Args:
        zone_name (str): Name of the zone
        summarize (bool): Group the timeframes when the values are similar
        limit (int): limit of days to show

    Returns:
        dict[str, LocalForecast]: Forecasts for all of the cities in the zone
    """
    zone_name = verify_list_options(zone_name, list(SJU_ZONES_GROUPED))
    forecast_cities = {}
    logger.info(f"Initiating forecast retrieval for all cities in [{zone_name}]")
    alerts: Alerts = None  # pyright: ignore[reportAssignmentType]
    for city in SJU_ZONES_GROUPED[zone_name]["cities"]:
        logger.info(f"Getting forecast for {city}")
        current_data = LocalForecast(
            city=city,
            summarize=summarize,
            limit=limit,
        )
        if not alerts:
            alerts = current_data.alerts
        forecast_cities[city] = current_data.group_by("date")
    return forecast_cities, alerts


def create_html_multi_city(
    data: dict, output_dir: Path, alerts
):  # skipped: reason covered in robot framework
    """Create the html file for each city

    Args:
        data (dict): Dictionary with city and forecast values
        output_dir (Path): Where to save the files
    """
    locations: list[dict] = []
    for city, grouped_weather in data.items():
        city_file = f"{city}.html"
        locations.append({"file": city_file, "name": city})
        html = render_html(
            grouped_data=grouped_weather,
            location=city,
            template="forecast.html.j2",
            alerts=alerts,
        )
        export_html(data=html, output_dir=output_dir, name=city_file)

    index_html = render_index(locations=locations)

    export_html(data=index_html, output_dir=output_dir, name="index.html")
    logger.info("Created all reports for each city.")


def zone_to_dict(forecast_data: dict[str, dict[str, list[Forecast]]]) -> dict:
    """Serialize weekly forecasts into a dictionary.

    Args:
        forecast_data (dict[str, dict[str, list[Forecast]]]): A dictionary mapping dates
            to lists of forecast objects.

    Returns:
        A dictionary mapping dates to lists of JSON-serializable forecast
        dictionaries.
    """
    return {city: weekly_to_dict(data) for city, data in forecast_data.items()}


def main(zone: str, output: Path, formatter: str, summarize: bool, limit: int) -> None:
    """Create the report for the zone

    Args:
        zone (str): Name of the zone
        output (Path): Where will the html pages be saved
        summarize (bool, optional): Join concurrent time slots.
        limit (int): limit of days to show
    """
    forecast_data, alerts = get_forecast_all_cities_in_zone(
        zone_name=zone,
        summarize=summarize,
        limit=limit,
    )
    if not output:
        for city, city_data in forecast_data.items():
            logger.info(f"Forecast for {city}")
            print_current_weather(current_weather=city_data, alerts=alerts)
    else:
        match formatter:
            case "html":
                create_html_multi_city(
                    data=forecast_data, output_dir=output, alerts=alerts
                )
            case "json":
                json_data = zone_to_dict(forecast_data)

                export_json(
                    data=json_data, output_dir=output, name=f"forecast_{zone}.json"
                )
