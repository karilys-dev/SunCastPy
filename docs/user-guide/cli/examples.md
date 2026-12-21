# Examples

- All of these examples will get the data for the next 2 days.

## City

- For all of these examples the city of San Juan will be used.

### Summarized

```
forecast --city="San Juan" --summarize --limit=2
```

``` console
[INFO]  Forecast for San Juan
[INFO]  2026-12-13      4:00 pm - 9:00 pm       Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-13      9:00 pm - 12:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  50
[INFO]  2026-12-14      12:00 am - 6:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-14      6:00 am - 9:00 am       Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-14      9:00 am - 3:00 pm       Forecast = Isolated Rain Showers                Probability of Precipitation =  20
[INFO]  2026-12-14      3:00 pm - 12:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  30
```

---

### No Summary

```
forecast --city="San Juan" --no-summarize --limit=2
```

``` console
[INFO]  Forecast for San Juan
[INFO]  2026-12-13      4:00 pm - 5:00 pm       Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-13      5:00 pm - 6:00 pm       Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-13      6:00 pm - 7:00 pm       Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-13      7:00 pm - 8:00 pm       Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-13      8:00 pm - 9:00 pm       Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-13      9:00 pm - 10:00 pm      Forecast = Scattered Rain Showers               Probability of Precipitation =  50
[INFO]  2026-12-13      10:00 pm - 11:00 pm     Forecast = Scattered Rain Showers               Probability of Precipitation =  50
[INFO]  2026-12-13      11:00 pm - 12:00 am     Forecast = Scattered Rain Showers               Probability of Precipitation =  50
[INFO]  2026-12-14      12:00 am - 1:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-14      1:00 am - 2:00 am       Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-14      2:00 am - 3:00 am       Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-14      3:00 am - 4:00 am       Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-14      4:00 am - 5:00 am       Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-14      5:00 am - 6:00 am       Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-14      6:00 am - 7:00 am       Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-14      7:00 am - 8:00 am       Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-14      8:00 am - 9:00 am       Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-14      9:00 am - 10:00 am      Forecast = Isolated Rain Showers                Probability of Precipitation =  20
[INFO]  2026-12-14      10:00 am - 11:00 am     Forecast = Isolated Rain Showers                Probability of Precipitation =  20
[INFO]  2026-12-14      11:00 am - 12:00 pm     Forecast = Isolated Rain Showers                Probability of Precipitation =  20
[INFO]  2026-12-14      12:00 pm - 1:00 pm      Forecast = Isolated Rain Showers                Probability of Precipitation =  20
[INFO]  2026-12-14      1:00 pm - 2:00 pm       Forecast = Isolated Rain Showers                Probability of Precipitation =  20
[INFO]  2026-12-14      2:00 pm - 3:00 pm       Forecast = Isolated Rain Showers                Probability of Precipitation =  20
[INFO]  2026-12-14      3:00 pm - 4:00 pm       Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-14      4:00 pm - 5:00 pm       Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-14      5:00 pm - 6:00 pm       Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-14      6:00 pm - 7:00 pm       Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-14      7:00 pm - 8:00 pm       Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-14      8:00 pm - 9:00 pm       Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-14      9:00 pm - 10:00 pm      Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-14      10:00 pm - 11:00 pm     Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-14      11:00 pm - 12:00 am     Forecast = Scattered Rain Showers               Probability of Precipitation =  30
```

---

### Group by date

```
forecast --city="San Juan" --summarize --limit=2 --group-by=date
```

``` console
[INFO]  Forecast for San Juan
[INFO]  Sunday 2026-12-13
[INFO]  2026-12-13      4:00 pm - 9:00 pm       Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-13      9:00 pm - 12:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  50
[INFO]  Monday 2026-12-14
[INFO]  2026-12-14      12:00 am - 6:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-14      6:00 am - 9:00 am       Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-14      9:00 am - 3:00 pm       Forecast = Isolated Rain Showers                Probability of Precipitation =  20
[INFO]  2026-12-14      3:00 pm - 12:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  30
```

---

### Group by forecast

```
forecast --city="San Juan" --summarize --limit=2 --group-by=forecast
```

``` console
[INFO]  Forecast for San Juan
[INFO]  Scattered Rain Showers
[INFO]  2026-12-13      4:00 pm - 9:00 pm       Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-13      9:00 pm - 12:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  50
[INFO]  2026-12-14      12:00 am - 6:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-14      6:00 am - 9:00 am       Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-14      3:00 pm - 12:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  Isolated Rain Showers
[INFO]  2026-12-14      9:00 am - 3:00 pm       Forecast = Isolated Rain Showers                Probability of Precipitation =  20
```

<a id="export-city"></a>

### Export
#### html
- The html file name will be index.html
- The content is the same page as the [Web Interface](../web-interface/web-interface.md)
#### json
```console
forecast --summarize --limit=1  --city="San Juan" -o=/tmp/artifacts/sju_zone
```
```console
--format=json
[INFO]  Forecast for San Juan
[INFO]  Creating html report
[INFO]  File was successfully exported.
[INFO]  Report saved to output directory.
```
```json
{
    "Monday 2026-12-21": [
        {
            "short_forecast": "Isolated Rain Showers",
            "start_time": "2026-12-21T18:00:00-04:00",
            "end_time": "2026-12-21T21:00:00-04:00",
            "temperature": 82,
            "temperature_unit": "F",
            "wind_speed": "12 mph",
            "wind_direction": "ESE",
            "probability_of_precipitation": 8,
            "image_url": "https://api.weather.gov/icons/land/night/rain_showers?size=small"
        },
        {
            "short_forecast": "Mostly Clear",
            "start_time": "2026-12-21T21:00:00-04:00",
            "end_time": "2026-12-22T00:00:00-04:00",
            "temperature": 81,
            "temperature_unit": "F",
            "wind_speed": "7 mph",
            "wind_direction": "SE",
            "probability_of_precipitation": 2,
            "image_url": "https://api.weather.gov/icons/land/night/few?size=small"
        }
    ]
}
```

---

## Zone

### Show output in console
```
forecast --summarize --limit=2 --zone="Southwest" 
```
``` console
[INFO]  Initiating forecast retrieval for all cities in [Southwest]
[INFO]  Getting forecast for Cabo Rojo
[INFO]  Getting forecast for Guanica
[INFO]  Getting forecast for Lajas
[INFO]  Forecast for Cabo Rojo
[INFO]  Thursday 2026-12-17
[INFO]  2026-12-17      3:00 pm - 6:00 pm       Forecast = Sunny                Probability of Precipitation =  0
[INFO]  2026-12-17      6:00 pm - 12:00 am      Forecast = Mostly Clear         Probability of Precipitation =  0
[INFO]  Friday 2026-12-18
[INFO]  2026-12-18      12:00 am - 6:00 am      Forecast = Mostly Clear         Probability of Precipitation =  0
[INFO]  2026-12-18      6:00 am - 3:00 pm       Forecast = Sunny                Probability of Precipitation =  0
[INFO]  2026-12-18      3:00 pm - 9:00 pm       Forecast = Isolated Rain Showers                Probability of Precipitation =  10
[INFO]  2026-12-18      9:00 pm - 12:00 am      Forecast = Mostly Clear         Probability of Precipitation =  0
[INFO]  Forecast for Guanica
[INFO]  Thursday 2026-12-17
[INFO]  2026-12-17      2:00 pm - 6:00 pm       Forecast = Sunny                Probability of Precipitation =  0
[INFO]  2026-12-17      6:00 pm - 12:00 am      Forecast = Mostly Clear         Probability of Precipitation =  0
[INFO]  Friday 2026-12-18
[INFO]  2026-12-18      12:00 am - 6:00 am      Forecast = Mostly Clear         Probability of Precipitation =  0
[INFO]  2026-12-18      6:00 am - 6:00 pm       Forecast = Sunny                Probability of Precipitation =  0
[INFO]  2026-12-18      6:00 pm - 12:00 am      Forecast = Mostly Clear         Probability of Precipitation =  0
[INFO]  Forecast for Lajas
[INFO]  Thursday 2026-12-17
[INFO]  2026-12-17      3:00 pm - 6:00 pm       Forecast = Sunny                Probability of Precipitation =  0
[INFO]  2026-12-17      6:00 pm - 12:00 am      Forecast = Mostly Clear         Probability of Precipitation =  0
[INFO]  Friday 2026-12-18
[INFO]  2026-12-18      12:00 am - 6:00 am      Forecast = Mostly Clear         Probability of Precipitation =  0
[INFO]  2026-12-18      6:00 am - 3:00 pm       Forecast = Sunny                Probability of Precipitation =  0
[INFO]  2026-12-18      3:00 pm - 9:00 pm       Forecast = Isolated Rain Showers                Probability of Precipitation =  0
[INFO]  2026-12-18      9:00 pm - 12:00 am      Forecast = Mostly Clear         Probability of Precipitation =  0
```

### Export
#### html

```
forecast --summarize --limit=2  --zone="San Juan and Vicinity" -o=/tmp/artifacts/sju_zone
```

``` console
[INFO]  Initiating forecast retrieval for all cities in [San Juan and Vicinity]
[INFO]  Getting forecast for Bayamon
[INFO]  Getting forecast for Carolina
[INFO]  Getting forecast for Catano
[INFO]  Getting forecast for Guaynabo
[INFO]  Getting forecast for San Juan
[INFO]  Getting forecast for Toa Alta
[INFO]  Getting forecast for Toa Baja
[INFO]  Getting forecast for Trujillo Alto
[INFO]  File was successfully exported.
[INFO]  File was successfully exported.
[INFO]  File was successfully exported.
[INFO]  File was successfully exported.
[INFO]  File was successfully exported.
[INFO]  File was successfully exported.
[INFO]  File was successfully exported.
[INFO]  File was successfully exported.
[INFO]  File was successfully exported.
[INFO]  Created all reports for each city.
```

#### json
```
forecast --summarize --limit=1  --zone="Southwest" -o=/tmp/artifacts/sju_zone --format=json
```
```
[INFO]  Initiating forecast retrieval for all cities in [Southwest]
[INFO]  Getting forecast for Cabo Rojo
[INFO]  Getting forecast for Guanica
[INFO]  Getting forecast for Lajas
[INFO]  File was successfully exported.
```

```json
    {
        "Cabo Rojo": {
            "Monday 2026-12-21": [
                {
                    "short_forecast": "Clear",
                    "start_time": "2026-12-21T18:00:00-04:00",
                    "end_time": "2026-12-21T21:00:00-04:00",
                    "temperature": 79,
                    "temperature_unit": "F",
                    "wind_speed": "12 mph",
                    "wind_direction": "ESE",
                    "probability_of_precipitation": 0,
                    "image_url": "https://api.weather.gov/icons/land/night/skc?size=small"
                },
                {
                    "short_forecast": "Mostly Clear",
                    "start_time": "2026-12-21T21:00:00-04:00",
                    "end_time": "2026-12-22T00:00:00-04:00",
                    "temperature": 77,
                    "temperature_unit": "F",
                    "wind_speed": "10 mph",
                    "wind_direction": "E",
                    "probability_of_precipitation": 2,
                    "image_url": "https://api.weather.gov/icons/land/night/few?size=small"
                }
            ]
        },
        "Guanica": {
            "Monday 2026-12-21": [
                {
                    "short_forecast": "Isolated Rain Showers",
                    "start_time": "2026-12-21T18:00:00-04:00",
                    "end_time": "2026-12-21T21:00:00-04:00",
                    "temperature": 80,
                    "temperature_unit": "F",
                    "wind_speed": "12 mph",
                    "wind_direction": "ESE",
                    "probability_of_precipitation": 7,
                    "image_url": "https://api.weather.gov/icons/land/night/rain_showers?size=small"
                },
                {
                    "short_forecast": "Mostly Clear",
                    "start_time": "2026-12-21T21:00:00-04:00",
                    "end_time": "2026-12-22T00:00:00-04:00",
                    "temperature": 77,
                    "temperature_unit": "F",
                    "wind_speed": "9 mph",
                    "wind_direction": "E",
                    "probability_of_precipitation": 3,
                    "image_url": "https://api.weather.gov/icons/land/night/few?size=small"
                }
            ]
        },
        "Lajas": {
            "Monday 2026-12-21": [
                {
                    "short_forecast": "Clear",
                    "start_time": "2026-12-21T18:00:00-04:00",
                    "end_time": "2026-12-21T21:00:00-04:00",
                    "temperature": 81,
                    "temperature_unit": "F",
                    "wind_speed": "12 mph",
                    "wind_direction": "ESE",
                    "probability_of_precipitation": 0,
                    "image_url": "https://api.weather.gov/icons/land/night/skc?size=small"
                },
                {
                    "short_forecast": "Mostly Clear",
                    "start_time": "2026-12-21T21:00:00-04:00",
                    "end_time": "2026-12-22T00:00:00-04:00",
                    "temperature": 78,
                    "temperature_unit": "F",
                    "wind_speed": "9 mph",
                    "wind_direction": "E",
                    "probability_of_precipitation": 2,
                    "image_url": "https://api.weather.gov/icons/land/night/few?size=small"
                }
            ]
        }
    }
```

---

## Coordinates

- For this example the target city is **Silicon Valley**, which is generally centered around 37.3700° N, -122.0400° W

```
forecast --summarize --limit=2  --latitude=37.3700 --longitude=-122.0400
```

``` console
[INFO]  Forecast for Santa Clara Valley Including San Jose
[INFO]  2026-12-13      12:00 pm - 6:00 pm      Forecast = Sunny                Probability of Precipitation =  0
[INFO]  2026-12-13      6:00 pm - 12:00 am      Forecast = Mostly Clear         Probability of Precipitation =  0
[INFO]  2026-12-14      12:00 am - 6:00 am      Forecast = Clear                Probability of Precipitation =  0
[INFO]  2026-12-14      6:00 am - 6:00 pm       Forecast = Sunny                Probability of Precipitation =  0
[INFO]  2026-12-14      6:00 pm - 10:00 pm      Forecast = Clear                Probability of Precipitation =  0
[INFO]  2026-12-14      10:00 pm - 12:00 am     Forecast = Mostly Clear         Probability of Precipitation =  0
```

- Export is the same as [City/Export](#export-city)