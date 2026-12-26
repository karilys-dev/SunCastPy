"""Module that creates a report for a city"""

import logging
from pathlib import Path

from SunCastPy.models.NOAA.base_local_forecast import LocalForecast
from SunCastPy.models.NOAA.forecast import Forecast
from SunCastPy.models.NOAA.weekly_forecast import weekly_to_dict
from SunCastPy.utils.current_weather import print_current_weather
from SunCastPy.utils.export_file import export_html, export_json
from SunCastPy.utils.html_renderer import render_html

logger = logging.getLogger(__name__)


def get_city_forecast(kwargs: dict) -> LocalForecast:
    """Get the forecast for the city

    Args:
        kwargs (dict): Values required for LocalForecast class

    Returns:
        LocalForecast: Local Weather for the specified city
    """
    current_weather: LocalForecast | dict[str, list[Forecast]] = LocalForecast(**kwargs)
    logger.info(f"Forecast for {current_weather.location}")
    return current_weather


# pylint: disable=inconsistent-return-statements
# avoid adding an additional line to return None
def report_forecast(
    data: LocalForecast,
    output: Path | None = None,
    formatter: str = "",
    group_by: str | None = "",
    html_report: bool = False,
) -> str | None:
    """Create a report for the city.
    If output is provided it will create html. Otherwise print to console.

    Args:
        data (LocalForecast): Data containing the weather info
        output (Path | None, optional): Location to save html files. Defaults to None.
        group_by (str | None, optional): Group the data.
    """
    if output or html_report:  # skipped: reason covered in robot framework
        location: str = data.location
        grouped_weather: dict[str, list[Forecast]] = data.group_by("date")
        logger.info("Creating html report")
        html = render_html(
            grouped_data=grouped_weather,
            location=location,
            alerts=data.alerts,
            template="forecast.html.j2",
        )
        if output:
            match formatter:
                case "html":
                    export_html(data=html, output_dir=output, name="index.html")
                case "json":
                    export_json(
                        data=weekly_to_dict(grouped_weather),
                        output_dir=output,
                        name=f"forecast_{location}.json",
                    )
            logger.info("Report saved to output directory.")
        else:
            return html

    elif (
        group_by
    ):  # skipped: reason covered test_current_weather.py::test_print_LocalForecast
        print_current_weather(data.group_by(group_by), alerts=data.alerts)
    else:
        print_current_weather(current_weather=data, alerts=data.alerts)


def main(
    kwargs: dict,
    output: Path | None = None,
    formatter: str = "",
    group_by: str | None = "",
    html_report: bool = False,
):
    """Create the report for the city

    Args:
        kwargs (dict): Values required for LocalForecast class
        output (Path): Where will the html pages be saved
    """

    return report_forecast(
        data=get_city_forecast(kwargs=kwargs),
        output=output,
        formatter=formatter,
        group_by=group_by,
        html_report=html_report,
    )
