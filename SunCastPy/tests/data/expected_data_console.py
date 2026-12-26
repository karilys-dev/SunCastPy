data = {
    "date": """
            Sunday 2026-03-22
            2026-03-22 4:00 pm - 6:00 pm Forecast = Chance Rain Showers Probability of Precipitation =  60
            2026-03-22 6:00 pm - 9:00 pm Forecast = Scattered Rain Showers Probability of Precipitation =  50
            2026-03-22 9:00 pm - 12:00 am Forecast = Isolated Rain Showers Probability of Precipitation =  20
            Monday 2026-03-23
            2026-03-23 12:00 am - 6:00 am Forecast = Scattered Rain Showers Probability of Precipitation =  30
            2026-03-23 6:00 am - 9:00 am Forecast = Scattered Showers And Thunderstorms Probability of Precipitation =  50
            2026-03-23 9:00 am - 3:00 pm Forecast = Chance Showers And Thunderstorms Probability of Precipitation =  60
            2026-03-23 3:00 pm - 6:00 pm Forecast = Scattered Showers And Thunderstorms Probability of Precipitation =  50
            2026-03-23 6:00 pm - 9:00 pm Forecast = Chance Rain Showers Probability of Precipitation =  55
            2026-03-23 9:00 pm - 12:00 am Forecast = Chance Rain Showers Probability of Precipitation =  60
            Tuesday 2026-03-24
            2026-03-24 12:00 am - 3:00 am Forecast = Scattered Rain Showers Probability of Precipitation =  40
            2026-03-24 3:00 am - 12:00 pm Forecast = Chance Rain Showers Probability of Precipitation =  60
            2026-03-24 12:00 pm - 6:00 pm Forecast = Chance Rain Showers Probability of Precipitation =  70
            2026-03-24 6:00 pm - 12:00 am Forecast = Scattered Rain Showers Probability of Precipitation =  40
        """.strip(),  # noqa: E501
    "forecast": """
            Chance Rain Showers
            2026-03-22 4:00 pm - 6:00 pm Forecast = Chance Rain Showers Probability of Precipitation =  60
            2026-03-23 6:00 pm - 9:00 pm Forecast = Chance Rain Showers Probability of Precipitation =  55
            2026-03-23 9:00 pm - 12:00 am Forecast = Chance Rain Showers Probability of Precipitation =  60
            2026-03-24 3:00 am - 12:00 pm Forecast = Chance Rain Showers Probability of Precipitation =  60
            2026-03-24 12:00 pm - 6:00 pm Forecast = Chance Rain Showers Probability of Precipitation =  70
            Scattered Rain Showers
            2026-03-22 6:00 pm - 9:00 pm Forecast = Scattered Rain Showers Probability of Precipitation =  50
            2026-03-23 12:00 am - 6:00 am Forecast = Scattered Rain Showers Probability of Precipitation =  30
            2026-03-24 12:00 am - 3:00 am Forecast = Scattered Rain Showers Probability of Precipitation =  40
            2026-03-24 6:00 pm - 12:00 am Forecast = Scattered Rain Showers Probability of Precipitation =  40
            Isolated Rain Showers
            2026-03-22 9:00 pm - 12:00 am Forecast = Isolated Rain Showers Probability of Precipitation =  20
            Scattered Showers And Thunderstorms
            2026-03-23 6:00 am - 9:00 am Forecast = Scattered Showers And Thunderstorms Probability of Precipitation =  50
            2026-03-23 3:00 pm - 6:00 pm Forecast = Scattered Showers And Thunderstorms Probability of Precipitation =  50
            Chance Showers And Thunderstorms
            2026-03-23 9:00 am - 3:00 pm Forecast = Chance Showers And Thunderstorms Probability of Precipitation =  60
        """.strip(),  # noqa: E501
    None: """
        2026-03-22 4:00 pm - 6:00 pm Forecast = Chance Rain Showers Probability of Precipitation =  60
        2026-03-22 6:00 pm - 9:00 pm Forecast = Scattered Rain Showers Probability of Precipitation =  50
        2026-03-22 9:00 pm - 12:00 am Forecast = Isolated Rain Showers Probability of Precipitation =  20
        2026-03-23 12:00 am - 6:00 am Forecast = Scattered Rain Showers Probability of Precipitation =  30
        2026-03-23 6:00 am - 9:00 am Forecast = Scattered Showers And Thunderstorms Probability of Precipitation =  50
        2026-03-23 9:00 am - 3:00 pm Forecast = Chance Showers And Thunderstorms Probability of Precipitation =  60
        2026-03-23 3:00 pm - 6:00 pm Forecast = Scattered Showers And Thunderstorms Probability of Precipitation =  50
        2026-03-23 6:00 pm - 9:00 pm Forecast = Chance Rain Showers Probability of Precipitation =  55
        2026-03-23 9:00 pm - 12:00 am Forecast = Chance Rain Showers Probability of Precipitation =  60
        2026-03-24 12:00 am - 3:00 am Forecast = Scattered Rain Showers Probability of Precipitation =  40
        2026-03-24 3:00 am - 12:00 pm Forecast = Chance Rain Showers Probability of Precipitation =  60
        2026-03-24 12:00 pm - 6:00 pm Forecast = Chance Rain Showers Probability of Precipitation =  70
        2026-03-24 6:00 pm - 12:00 am Forecast = Scattered Rain Showers Probability of Precipitation =  40
        """.strip(),  # noqa: E501
    "Zone": """
        Initiating forecast retrieval for all cities in [Test Zone]
        Getting forecast for Test
        Getting forecast for Second
        Forecast for Test
        Sunday 2026-03-22
        2026-03-22 4:00 pm - 6:00 pm Forecast = Chance Rain Showers Probability of Precipitation =  60
        2026-03-22 6:00 pm - 9:00 pm Forecast = Scattered Rain Showers Probability of Precipitation =  50
        2026-03-22 9:00 pm - 12:00 am Forecast = Isolated Rain Showers Probability of Precipitation =  20
        Monday 2026-03-23
        2026-03-23 12:00 am - 6:00 am Forecast = Scattered Rain Showers Probability of Precipitation =  30
        2026-03-23 6:00 am - 9:00 am Forecast = Scattered Showers And Thunderstorms Probability of Precipitation =  50
        2026-03-23 9:00 am - 3:00 pm Forecast = Chance Showers And Thunderstorms Probability of Precipitation =  60
        2026-03-23 3:00 pm - 6:00 pm Forecast = Scattered Showers And Thunderstorms Probability of Precipitation =  50
        2026-03-23 6:00 pm - 9:00 pm Forecast = Chance Rain Showers Probability of Precipitation =  55
        2026-03-23 9:00 pm - 12:00 am Forecast = Chance Rain Showers Probability of Precipitation =  60
        Forecast for Second
        Sunday 2026-03-22
        2026-03-22 4:00 pm - 6:00 pm Forecast = Chance Rain Showers Probability of Precipitation =  60
        2026-03-22 6:00 pm - 9:00 pm Forecast = Scattered Rain Showers Probability of Precipitation =  50
        2026-03-22 9:00 pm - 12:00 am Forecast = Isolated Rain Showers Probability of Precipitation =  20
        Monday 2026-03-23
        2026-03-23 12:00 am - 6:00 am Forecast = Scattered Rain Showers Probability of Precipitation =  30
        2026-03-23 6:00 am - 9:00 am Forecast = Scattered Showers And Thunderstorms Probability of Precipitation =  50
        2026-03-23 9:00 am - 3:00 pm Forecast = Chance Showers And Thunderstorms Probability of Precipitation =  60
        2026-03-23 3:00 pm - 6:00 pm Forecast = Scattered Showers And Thunderstorms Probability of Precipitation =  50
        2026-03-23 6:00 pm - 9:00 pm Forecast = Chance Rain Showers Probability of Precipitation =  55
        2026-03-23 9:00 pm - 12:00 am Forecast = Chance Rain Showers Probability of Precipitation =  60
        """.strip(),  # noqa: E501
    "Alerts": """
        Current watches, warnings, and advisories
        High Surf Advisory issued December 26 at 4:17AM AST until December 27 at 6:00AM AST by NWS San Juan PR
        Rip Current Statement issued December 26 at 4:17AM AST until December 28 at 6:00PM AST by NWS San Juan PR
        Coastal Flood Advisory issued December 26 at 4:17AM AST until December 26 at 6:00PM AST by NWS San Juan PR
        """.strip(),  # noqa: E501
}
