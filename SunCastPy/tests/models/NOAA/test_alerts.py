import json

import pytest
from conftest import TEST_DATA_DIR
from pydantic import ValidationError
from SunCastPy.models.NOAA.alerts import Alerts, AlertsProperties, get_alerts

ZONES_REFERENCES = {
    "empty": "PRZ009",
    "alerted": "PRZ010",
}


@pytest.fixture(autouse=True)
def mock_alerts_data(monkeypatch):
    """Mock test data

    Raises:
        ValueError: Undefined url. No expected output was defined

    Returns:
        _type_: Mocked test data
    """

    def fake_get_request(url: str):
        if "https://api.weather.gov/alerts/active/zone" in url:
            PRZ = url.split("/")[-1]
            return json.loads(
                TEST_DATA_DIR.joinpath(f"NOAA_Alerts_{PRZ}.json").read_text(
                    encoding="utf-8"
                )
            )
        raise ValueError(f"Unexpected URL: {url}")

    monkeypatch.setattr("SunCastPy.models.NOAA.alerts.get_request", fake_get_request)


class Test_Variable:
    def test_no_alerts(self, mock_alerts_data):
        expected = Alerts([])
        result = get_alerts(ZONES_REFERENCES["empty"])
        assert expected == result
        assert isinstance(result.alerts, list)
        assert len(result.alerts) == 0

    def test_alerted(self, mock_alerts_data):
        result = get_alerts(ZONES_REFERENCES["alerted"])
        assert isinstance(result.alerts, list)
        assert len(result.alerts) == 3
        assert isinstance(result.alerts[0], AlertsProperties)
        for alert in result.alerts:
            assert alert.event in alert.headline
            assert alert.onset.strftime("%B %-d at %-I:%M%p") in alert.headline
            assert alert.ends.strftime("%B %-d at %-I:%M%p") in alert.headline

    def test_raises_error(self, alert_data_prz010):
        with pytest.raises(
            AttributeError,
            match="'str' object has no attribute 'get'",
        ):
            Alerts(alert_data_prz010)
        with pytest.raises(
            ValidationError, match="11 validation errors for AlertsProperties"
        ):
            AlertsProperties(**{"dummy": None})
