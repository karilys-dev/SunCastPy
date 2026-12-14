# Examples

- All of these examples will get the data for the next 2 days.

## City

- For all of these examples the city of San Juan will be used.

### Summarized

`forecast --city="San Juan" --flatten --limit=2`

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

`forecast --city="San Juan" --no-flatten --limit=2`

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

`forecast --city="San Juan" --flatten --limit=2 --group-by=date`

```console
[INFO]  Forecast for San Juan
[INFO]  Sunday 2026-12-13
[INFO]  2026-12-13      4:00 pm - 9:00 pm       Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-13      9:00 pm - 12:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  50
[INFO]  Monday 2026-12-14
[INFO]  2026-12-14      12:00 am - 6:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-14      6:00 am - 9:00 am       Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-14      9:00 am - 3:00 pm       Forecast = Isolated Rain Showers                Probability of Precipitation =  20
[INFO]  2026-12-14      3:00 pm - 12:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-13      4:00 pm - 9:00 pm       Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-13      9:00 pm - 12:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  50
[INFO]  2026-12-14      12:00 am - 6:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-14      6:00 am - 9:00 am       Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-14      9:00 am - 3:00 pm       Forecast = Isolated Rain Showers                Probability of Precipitation =  20
[INFO]  2026-12-14      3:00 pm - 12:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  30
```

---

### Group by forecast

`forecast --city="San Juan" --flatten --limit=2 --group-by=forecast`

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
[INFO]  2026-12-13      4:00 pm - 9:00 pm       Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-13      9:00 pm - 12:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  50
[INFO]  2026-12-14      12:00 am - 6:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  40
[INFO]  2026-12-14      6:00 am - 9:00 am       Forecast = Scattered Rain Showers               Probability of Precipitation =  30
[INFO]  2026-12-14      9:00 am - 3:00 pm       Forecast = Isolated Rain Showers                Probability of Precipitation =  20
[INFO]  2026-12-14      3:00 pm - 12:00 am      Forecast = Scattered Rain Showers               Probability of Precipitation =  30
```

---

## Zone

- Save the html report for each zone

`forecast --flatten --limit=2  --zone="San Juan and Vicinity" -o=/tmp/artifacts/sju_zone`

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

---

## Coordinates

- For this example the target city is **Silicon Valley**, which is generally centered around 37.3700° N, -122.0400° W

`forecast --flatten --limit=2  --latitude=37.3700 --longitude=-122.0400`

``` console
[INFO]  Forecast for Santa Clara Valley Including San Jose
[INFO]  2026-12-13      12:00 pm - 6:00 pm      Forecast = Sunny                Probability of Precipitation =  0
[INFO]  2026-12-13      6:00 pm - 12:00 am      Forecast = Mostly Clear         Probability of Precipitation =  0
[INFO]  2026-12-14      12:00 am - 6:00 am      Forecast = Clear                Probability of Precipitation =  0
[INFO]  2026-12-14      6:00 am - 6:00 pm       Forecast = Sunny                Probability of Precipitation =  0
[INFO]  2026-12-14      6:00 pm - 10:00 pm      Forecast = Clear                Probability of Precipitation =  0
[INFO]  2026-12-14      10:00 pm - 12:00 am     Forecast = Mostly Clear         Probability of Precipitation =  0
```
