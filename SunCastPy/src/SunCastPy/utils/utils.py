"""Standardize procedures and have a consistent error message."""

import json
from datetime import datetime
from difflib import get_close_matches

import requests


def get_request(url: str, timeout: int = 15) -> dict:  # pragma: no cover
    """Run requests.get and return the json output

    Args:
        url (str): URL for the API target

    Raises:
        HTTPError: Request failed

    Returns:
        dict: Response of the API call
    """

    response = requests.get(url=url, timeout=timeout)
    response.raise_for_status()

    return response.json()


def format_hour(hour: str | datetime) -> str:
    """Format datetime to hour E.g. 4:00 pm

    Args:
        hour (string | datetime): datetime string

    Returns:
        str: Hour with units.
    """
    if isinstance(hour, str):
        hour = datetime.fromisoformat(hour)
    return hour.strftime("%-I:%M %p").lower()


def format_date(date: str | datetime, dayname=True) -> str:
    """Format datetime %A %Y-%m-%d. E.g. Monday YYYY-MM-DD

    Args:
        date (string): datetime string

    Returns:
        str: Formatted date %A %Y-%m-%d
    """
    if isinstance(date, str):
        date = datetime.fromisoformat(date)

    if dayname:
        return date.strftime("%A %Y-%m-%d")

    return date.strftime("%Y-%m-%d")


def get_current_coordinates() -> dict[str, str]:
    """Retrieve the user's current latitude and longitude

    Returns:
        dict[str, str]: latitude, longitude
    """
    data = get_request("https://ipinfo.io")
    coordinates = data["loc"].split(",")
    return {
        "latitude": coordinates[0],
        "longitude": coordinates[1],
    }


def get_api_details(latitude: float, longitude: float, **kwargs) -> dict[str, dict]:
    """Get the details from NOAA given the coordinates

    Args:
        latitude (float): latitude
        longitude (float): longitude

    Returns:
        dict[str, dict]: data from NOAA
    """
    return get_request(
        f"https://api.weather.gov/points/{latitude},{longitude}", **kwargs
    )


def get_hourly_forecast_url(data: dict) -> str:
    """Get the url of the hourly forecast"""
    return data["properties"]["forecastHourly"]


def get_hourly_forecast_zone_url(data: dict) -> str:
    """Get the url of the forecast zone"""
    return data["properties"]["forecastZone"]


def get_forecast_location_name(url) -> str:
    """Get the name of the forecast location"""
    return get_request(url=url)["properties"]["name"]


def get_json_data(json_file) -> dict[str, dict[str, str]]:
    """Get the data from a json file"""
    with open(json_file, mode="r", encoding="utf-8") as fp:
        return json.load(fp)


def verify_list_options(verify_name: str, defaults_list: list) -> str:
    """Verify if the zone is valid otherwise raise error with suggested fix

    Args:
        zone_name (str): Name of the zone

    Raises:
        ValueError: Show that the zone is invalid and list of suggested names
    """
    if verify_name not in defaults_list:
        # Is it a lowercase mismatch?
        match = next(
            (c for c in defaults_list if c.casefold() == verify_name.casefold()), None
        )
        if match:
            return str(match)
        # Find the closest match
        suggestions = get_close_matches(
            verify_name,
            defaults_list,
            n=3,
            cutoff=0.4,
        )

        detail = f"Invalid value '{verify_name}'."

        if suggestions:
            detail += f" Did you mean: '{', '.join(suggestions)}'?"

        detail += f" Valid values: {', '.join(defaults_list)}."
        raise ValueError(detail)
    return verify_name
