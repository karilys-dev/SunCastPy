"""Auto generate the response model of Local Forecast Model"""

from typing import Any

from pydantic import BaseModel, ConfigDict, create_model
from SunCastPy.models.NOAA.forecast import Forecast


def create_response_model(cls: type) -> type[BaseModel]:
    """Auto generate the response model of a python class

    Args:
        cls (type): Python Class

    Returns:
        type[BaseModel]: Response Model
    """
    annotations: dict[str, Any] = {}

    for base in reversed(cls.__mro__):
        annotations.update(getattr(base, "__annotations__", {}))

    fields = {name: (annotation, ...) for name, annotation in annotations.items()}

    return create_model(
        f"{cls.__name__}Response",
        __config__=ConfigDict(from_attributes=True),
        **fields,  # type: ignore
    )


LocalForecastResponse = create_response_model(Forecast)
