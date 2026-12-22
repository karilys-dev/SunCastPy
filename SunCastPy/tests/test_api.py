import logging
import re

import pytest
from fastapi.testclient import TestClient
from SunCastPy.api.api import app

logger = logging.getLogger(__name__)
client = TestClient(app)
DEFAULTS = {
    "city": "San Juan",
    "summarize": True,
    "limit": 1,
}
SAMPLE_DAY = "Sunday 2026-03-22"


def validate_values(params, expected_data_group_by_dayname, response, response_data):
    # The count of forecast values changes if its summarized or not
    if params["summarize"]:
        count = expected_data_group_by_dayname[SAMPLE_DAY]["summarized"]
    else:
        count = expected_data_group_by_dayname[SAMPLE_DAY]["default"]

    assert response.status_code == 200, response.text
    assert response_data is not None
    assert len(response_data.keys()) == params["limit"]
    assert len(response_data[SAMPLE_DAY]) == count


class Test_City_Forecast:
    @pytest.mark.parametrize(
        ("overrides"),
        (
            pytest.param({}, id="default"),
            pytest.param({"summarize": False}, id="summarize_false"),
            pytest.param({"limit": 3}, id="limit_3"),
        ),
    )
    def test_get_city_forecast(
        self, mock_get_request, overrides, request, expected_data_group_by_dayname
    ):
        """Verify the forecast endpoint returns the expected JSON."""
        params = {**DEFAULTS, **overrides}
        logger.info("Test values:")
        for key, val in params.items():
            logger.info(f"{key} = {val}")
        html_city = params["city"].replace(" ", "%20")

        # Only add the extra url parameters if its not using default values
        current_id = request.node.callspec.id
        if current_id == "default":
            response = client.get(f"/api/city/{html_city}")
        else:
            response = client.get(
                f"/api/city/{html_city}?summarize={params['summarize']}&limit={params['limit']}"
            )

        # Run the command and verify outputs
        response_data = response.json()
        validate_values(params, expected_data_group_by_dayname, response, response_data)

    def test_city_report(self, mock_get_request):
        html_city = DEFAULTS["city"].replace(" ", "%20")
        response = client.get(f"/forecast/{html_city}")
        assert response.status_code == 200, response.text
        assert response.headers["content-type"].startswith("text/html")
        assert "<html" in response.text.lower()
        assert SAMPLE_DAY in response.text


class Test_Invalid_Input:
    @pytest.mark.parametrize(
        ("url"),
        (
            pytest.param("api/city/Test", id="city"),
            pytest.param("api/zone/Test Zone", id="zone"),
            pytest.param("forecast/Test", id="city_report"),
        ),
    )
    def test_exceded_limit(self, mock_city, mock_get_request, url):
        response = client.get(f"/{url}?summarize={DEFAULTS['summarize']}&limit=10")

        assert response.status_code == 422, response.text

        error = response.json()["detail"][0]

        assert error["type"] == "less_than_equal"
        assert error["loc"] == ["query", "limit"]
        assert error["msg"] == "Input should be less than or equal to 7"

    @pytest.mark.parametrize(
        ("url"),
        (
            pytest.param("api/city/unknown", id="city"),
            pytest.param("api/zone/unknown", id="zone"),
            pytest.param("forecast/unknown", id="city_report"),
        ),
    )
    def test_invalid_param(self, mock_city, mock_get_request, url):
        response = client.get(f"/{url}?summarize={DEFAULTS['summarize']}")

        assert response.status_code == 404, response.text

        expected_pattern = (
            r"^Invalid value 'unknown'\. Valid values: Test( Zone)?(, Second)?\.$"
        )

        assert re.search(expected_pattern, response.json()["detail"])


class Test_Zone_Forecast:
    @pytest.mark.parametrize(
        ("overrides"),
        (
            pytest.param({}, id="default"),
            pytest.param({"summarize": False}, id="summarize_false"),
            pytest.param({"limit": 3}, id="limit_3"),
        ),
    )
    def test_get_zone_forecast(
        self,
        mock_get_request,
        overrides,
        request,
        expected_data_group_by_dayname,
        mock_city,
    ):
        """Verify the forecast endpoint returns the expected JSON."""
        params = {**DEFAULTS, **overrides}
        logger.info("Test values:")
        for key, val in params.items():
            logger.info(f"{key} = {val}")
        html_city = "Test Zone".replace(" ", "%20")

        # Only add the extra url parameters if its not using default values
        current_id = request.node.callspec.id
        if current_id == "default":
            response = client.get(f"api/zone/{html_city}")
        else:
            response = client.get(
                f"api/zone/{html_city}?summarize={params['summarize']}&limit={params['limit']}"
            )

        # Run the command and verify outputs
        response_data = response.json()["Test"]
        validate_values(params, expected_data_group_by_dayname, response, response_data)


class Test_Home_Page:
    def test_home_page_template_exception(self, monkeypatch):
        err_msg = "Template not found"

        def mock_get_template(*args, **kwargs):
            raise Exception(err_msg)

        monkeypatch.setattr(
            "SunCastPy.api.api.env.get_template",
            mock_get_template,
        )

        response = client.get("/")

        assert response.status_code == 404
        assert response.json()["detail"] == err_msg

    def test_home_page(self, mock_get_request):
        response = client.get("/")
        assert response.status_code == 200, response.text
        assert response.headers["content-type"].startswith("text/html")
        assert "<html" in response.text.lower()

        expected = (
            f'<div class="card"> '
            f'<a href="/forecast/{DEFAULTS["city"]}">'
            f"{DEFAULTS['city']}</a> </div>"
        )

        normalized_response = re.sub(r"\s+", " ", response.text)

        assert expected in normalized_response, (
            f"Expected button for city {DEFAULTS['city']}"
        )
