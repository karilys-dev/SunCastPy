# Usage

The cli can be used to show the weather on the terminal without needing to load the html webpages. Which can be used for isolating and debugging errors.

## Methods

The python package supports getting the weather by one of three methods

1. City
2. Zone
3. Coordinates

### City

- Get the weather from any of the 78 cities/municipalities of Puerto Rico.

### Zone

- Shows the weather for multiple cities covered in a zone defined by the Weather Service Provider.
- Requires output directory.
- Only html output is supported for now.

### Coordinates

- Gets the weather from a set of `--latitude --longitude`coordinates.
- This is the only method that can get the weather for a city outside of Puerto Rico.

## Optional Customizations

- These are supported by any of the [methods](#methods) that gets the weather.
  - --summarize, --no-summarize
  - --group-by, -g {forecast,date}
  - --limit {1,2,3,4,5,6,7}
  - --output
  
```bash exec="1" source="console" result="text"
forecast --help
```
