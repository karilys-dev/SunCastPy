"""API examples"""

from typing import Any

ForecastExample = dict[str, Any]


def forecast_example() -> list[ForecastExample]:
    """Forecast Example

    Returns:
        list[ForecastExample]: Forecast Example
    """
    return [
        {
            "short_forecast": "string",
            "start_time": "2026-12-21T23:48:10.462Z",
            "end_time": "2026-12-21T23:48:10.462Z",
            "temperature": 0,
            "temperature_unit": "string",
            "wind_speed": "string",
            "wind_direction": "string",
            "probability_of_precipitation": 0,
            "image_url": "string",
        }
    ]


def city_forecast_example() -> dict[str, dict[str, list[ForecastExample]]]:
    """City Forecast Example

    Returns:
        dict[str, dict[str, list[ForecastExample]]]: City Forecast Example
    """
    return {"San Juan": {"2026-12-21": forecast_example()}}


def zone_forecast_example() -> dict[str, dict[str, list[ForecastExample]]]:
    """Zone Forecast Example

    Returns:
        dict[str, dict[str, list[ForecastExample]]]: Zone Forecast Example
    """
    return {
        city: {"2026-12-21": forecast_example()}
        for city in ["San Juan", "Bayamón", "Carolina"]
    }


def forecast_response(
    example: dict[str, dict[str, list[ForecastExample]]],
    not_found_example: dict[str, str] | None = None,
) -> dict[int | str, dict[str, Any]]:
    """Auto generate responses for success or not found if provided

    Args:
        example (dict[str, dict[str, list[ForecastExample]]]): city or zone example
        not_found_example (dict[str, str] | None, optional): city or zone not found
            example. Defaults to None.

    Returns:
        dict[int | str, dict[str, Any]]: responses
    """
    responses = {
        200: {
            "description": "Successful response",
            "content": {
                "application/json": {
                    "example": example,
                }
            },
        }
    }

    if not_found_example:
        responses[404] = {
            "description": "Resource not found",
            "content": {
                "application/json": {
                    "example": not_found_example,
                }
            },
        }

    return responses


def zone_not_found_example():
    """Zone Not Found Example

    Returns:
        _type_: Zone Not Found Example
    """
    return {
        "detail": (
            "Invalid value 'narnia'. Valid values: Central Interior, "
            "Culebra, Eastern Interior, Mayaguez and Vicinity, "
            "North Central, Northeast, Northwest, Ponce and Vicinity, "
            "San Juan and Vicinity, Southeast, Southwest, Vieques, "
            "Western Interior."
        )
    }


def city_not_found_example():
    """City Not Found Example

    Returns:
        _type_: City Not Found Example
    """
    return {
        "detail": (
            "Invalid value 'narnia'. Did you mean: 'Maricao, Guanica, Carolina'? Valid "
            "zones: Adjuntas, Aguada, Aguadilla, Aguas Buenas, Aibonito, Anasco, "
            "Arecibo, Arroyo, Barceloneta, Barranquitas, Bayamon, Cabo Rojo, Caguas, "
            "Camuy, Canovanas, Carolina, Catano, Cayey, Ceiba, Ciales, Cidra, Coamo, "
            "Comerio, Corozal, Culebra, Dorado, Fajardo, Florida, Guanica, Guayama, "
            "Guayanilla, Guaynabo, Gurabo, Hatillo, Hormigueros, Humacao, Isabela, "
            "Jayuya, Juana Diaz, Juncos, Lajas, Lares, Las Marias, Las Piedras, Loiza, "
            "Luquillo, Manati, Maricao, Maunabo, Mayaguez, Moca, Morovis, Naguabo, "
            "Naranjito, Orocovis, Patillas, Penuelas, Ponce, Quebradillas, Rincon, "
            "Rio Grande, Sabana Grande, Salinas, San German, San Juan, San Lorenzo, "
            "San Sebastian, Santa Isabel, Toa Alta, Toa Baja, Trujillo Alto, Utuado, "
            "Vega Alta, Vega Baja, Vieques, Villalba, Yabucoa, Yauco."
        )
    }
