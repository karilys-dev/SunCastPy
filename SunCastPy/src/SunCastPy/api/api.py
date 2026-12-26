# mypy: disable-error-code="return, no-untyped-def"
"""Module used for forecast API"""

from collections import namedtuple
from importlib.metadata import version
from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, Query, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import Field
from starlette import status
from SunCastPy.api.example import (
    city_forecast_example,
    city_not_found_example,
    forecast_response,
    zone_forecast_example,
    zone_not_found_example,
)
from SunCastPy.data.zones_url import SJU_ZONES
from SunCastPy.report.city import get_city_forecast as city_forecast
from SunCastPy.report.zone import get_forecast_all_cities_in_zone as zone_report
from SunCastPy.utils.html_renderer import BASE_DIR
from SunCastPy.utils.utils import format_hour

City = Annotated[str, Field(description="City name")]
Date = Annotated[str, Field(description="Forecast date")]

templates = Jinja2Templates(directory=BASE_DIR / "templates")
app = FastAPI(
    title="SunCast API",
    description="Weather forecast API for Puerto Rico.",
    version=version("SunCastPy"),
)
env = templates.env
app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static",
)


@app.get(
    "/api/city/{city}",
    status_code=status.HTTP_200_OK,
    summary="Get city forecast as json",
    description="Retrieve the weather forecast for a Puerto Rico city as json.",
    # response_model=LocalForecastResponse,
    responses=forecast_response(city_forecast_example(), city_not_found_example()),
)
def forecast_city(
    city: str = Path(min_length=3, max_length=12),
    summarize: bool = Query(default=True),
    limit: int = Query(ge=1, le=7, default=1),
):
    """
    Returns the forecast for the requested city.
    """

    try:
        return (
            city_forecast(
                {
                    "city": city,
                    "summarize": summarize,
                    "limit": limit,
                }
            )
            .group_by_date()
            .weekly
        )

    except Exception as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.get(
    "/api/zone/{zone_name}",
    status_code=status.HTTP_200_OK,
    summary="Get zone forecast as json",
    description="Retrieve the weather forecast for a Puerto Rico zone as json.",
    responses=forecast_response(
        zone_forecast_example(),
        zone_not_found_example(),
    ),
)
def forecast_zone(
    zone_name: str = Path(min_length=3, max_length=50),
    summarize: bool = Query(default=True),
    limit: int = Query(ge=1, le=7, default=1),
):
    """
    Returns the forecast for the requested city.
    """

    try:
        return zone_report(zone_name, summarize, limit)[0]

    except Exception as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.get(
    "/forecast/{city}",
    response_class=HTMLResponse,
    name="forecast",
    summary="Get municipality forecast",
    description="Retrieve the weather forecast for a Puerto Rico municipality.",
)
def report_city(
    request: Request,
    city: str = Path(min_length=3, max_length=12),
    summarize: bool = Query(default=True),
    limit: int = Query(ge=1, le=7, default=1),
):
    """
    Returns the html report for the requested city.
    """

    try:
        data = city_forecast(
            kwargs={
                "city": city,
                "summarize": summarize,
                "limit": limit,
            }
        )
        template = env.get_template("forecast.html.j2")
        html_content = template.render(
            request=request,
            summarize=summarize,
            limit=limit,
            grouped=data.group_by("date"),
            format_hour=format_hour,
            location=data.location,
            alerts=data.alerts,
            show_api_controls=True,
        )

        return HTMLResponse(content=html_content)
    except Exception as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.get(
    "/",
    response_class=HTMLResponse,
    summary="Home Page",
    description="Show list of Puerto Rico municipalities with buttons that redirect to "
    "forecast report for the municipality.",
)
def home_page(request: Request):
    """
    Returns the html index for all cities.
    """
    try:
        Location = namedtuple("Location", "file name")
        location = [
            Location(file=f"/forecast/{zone}", name=zone) for zone in SJU_ZONES.keys()
        ]
        template = env.get_template("index.html.j2")
        html_content = template.render(
            request=request,
            locations=location,
        )
        return HTMLResponse(content=html_content)
    except Exception as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
