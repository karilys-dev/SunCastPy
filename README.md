# SunCastPy
![SunCastPy](./docs/assets/logo.png)
<!-- --8<-- [start:overview] -->
A Python-powered weather application for Puerto Rico, providing easy access to National Weather Service (NWS) forecasts through a web interface, REST API, and command-line interface.

## Overview

SunCastPy retrieves and processes weather forecast data from the National Weather Service (NWS), making it accessible through a simple web application.

The application provides a landing page with a list of Puerto Rico municipalities. Users can select a municipality to view its forecast without needing to interact directly with API endpoints or command-line tools.
<!-- --8<-- [end:overview] -->

<!-- --8<-- [start:features] -->
## Features

- **Web Interface:** Browse Puerto Rico municipalities and view their weather forecasts.
- **Docker:** Run the application using a prebuilt container image.
- **Forecast Customization:** Optionally limit the number of forecast periods or request summarized forecast information.
- **REST API:** Access forecast data programmatically through FastAPI.
- **CLI:** Retrieve forecast information through the command line.
- **NWS Integration:** Retrieve weather data from the National Weather Service.
- **HTML Reports:** Generate formatted weather reports using Jinja templates.
<!-- --8<-- [end:features] -->
## Getting Started

- The easiest way to run SunCastPy is using the published Docker image.
- Alternatively, SunCastPy can run using python and the cli


### Run with Docker

<!-- --8<-- [start:docker] -->
#### Requirements

- Docker Engine
- Internet connectivity to retrieve NWS forecast data

#### Pull the image

```bash
docker pull ghcr.io/karilys-dev/suncastpy:latest
```

#### Start the container

```bash
docker run --rm -d \
    --name suncastpy \
    -p 8000:8000 \
    ghcr.io/karilys-dev/suncastpy:latest
```

#### Open the application

Navigate to:

<http://localhost:8000>

The application is served locally through Uvicorn.

#### Stop the container

```bash
docker stop suncastpy
```
<!-- --8<-- [end:docker] -->
<!-- --8<-- [start:web_interface] -->

## Using the Web Interface

SunCastPy is designed to make accessing weather forecasts straightforward.

1. Open the application in your browser. <http://localhost:8000>
2. Browse the list of available Puerto Rico municipalities on the landing page.
3. Select a municipality to view its weather forecast.
4. Optionally adjust the forecast using the available **Limit** or **Summarize** controls at the top of the page.

The application handles the underlying API requests automatically. Users do not need to know individual API endpoints or construct requests manually.
<!-- --8<-- [end:web_interface] -->

![SunCastPy Demo](./docs/images/forecast.gif)

## REST API

SunCastPy also provides a REST API powered by FastAPI.

The API supports programmatic access to forecast information and provides the functionality used by the web interface.

For developers interested in exploring the API, the following interactive documentation is available while the application is running:

- **Swagger UI:** <http://localhost:8000/docs>
- **ReDoc:** <http://localhost:8000/redoc>

The API provides additional flexibility for integrating forecast data into other applications and workflows.

See the [Python API documentation](https://karilys-dev.github.io/SunCastPy/python-reference/) for additional information.

## Command-Line Interface (CLI)

SunCastPy includes a command-line interface for retrieving weather forecast information without using the web application.

CLI usage examples and available options will be documented here.

See the [CLI documentation](https://karilys-dev.github.io/SunCastPy/user-guide/cli/cli/).

## Development

### Technologies

- Python
- FastAPI
- Uvicorn
- Docker and Docker Compose
- Jinja2
- pytest
- GitHub Actions

### Running Tests

#### Pytest

Install the development dependencies:

```bash
pip install -e ".[tests]"
```

Run the test suite:

```bash
pytest
```

#### Additional tests

- Additional tests can be found at ./scripts/ci-cd
  - [robot-framework](./scripts/ci-cd/run-robot.sh)
  - [semgrep](./scripts/ci-cd/run-semgrep.sh)

### Project Documentation

Detailed documentation covering installation, configuration, CLI usage, API functionality, and development is available in the [project documentation](https://karilys-dev.github.io/SunCastPy/).
