"""Extract the alerts associated with the zone"""

from dataclasses import dataclass, field
from datetime import datetime

from pydantic import BaseModel, Field
from SunCastPy.utils.utils import get_request


# pylint: disable=too-few-public-methods
class AlertsProperties(BaseModel):
    """Extract the alerts associated with the zone

    Requires a single non-empty dictionary from get_alerts...[features][properties]
    """

    event: str = Field(alias="event")
    headline: str
    effective: datetime
    onset: datetime
    expires: datetime
    ends: datetime
    status: str
    message_type: str = Field(alias="messageType")
    severity: str
    certainty: str
    urgency: str

    def __str__(self) -> str:  # pragma: no cover
        return self.headline


@dataclass
class Alerts:
    """Class containing the alerts and title"""

    alerts: list[AlertsProperties] = field(default_factory=list)
    title: str = "Current watches, warnings, and advisories"

    def __post_init__(self):
        self.alerts = [
            AlertsProperties(**d.get("properties", {})) if isinstance(d, dict) else d
            for d in self.alerts
        ]


def get_alerts(zone: str) -> Alerts:
    """Extract the list of alerts associated with the zone

    Args:
        zone (str): code of the zone E.g. PRZ###

    Returns:
        list[Alerts]: List of alerts
    """
    response: dict = get_request(f"https://api.weather.gov/alerts/active/zone/{zone}")
    return Alerts(alerts=response.get("features", []))
