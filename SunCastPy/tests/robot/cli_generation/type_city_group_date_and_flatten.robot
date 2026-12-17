*** Settings ***
Resource            ${CURDIR}/../resources/keywords.robot
Resource            ${CURDIR}/../resources/cli_generation_setup.robot
Variables           ${CURDIR}/../resources/variables.py
Library             ${CURDIR}/../resources/HtmlKeywords.py

Suite Teardown      Browser Teardown


*** Variables ***
${OUTPUT_DIR}               NONE

@{CLI_ARGS}
...                         --group-by
...                         date
...                         --city
...                         ${DEFAULT_CITY}
...                         --summarize

@{CLI_ARGS_NO_FLATTEN}
...                         --group-by
...                         date
...                         --city
...                         ${DEFAULT_CITY}
...                         --no-summarize

@{EXPECTED_FILES}
...                         ${DEFAULT_HTML_FILE}


*** Test Cases ***
Verify Report Creation With Flatten Parameter
    Log    message=Running command with summarize    level=INFO
    Browser Setup    @{CLI_ARGS}
    Single Forecast Report    @{EXPECTED_FILES}
    ${rows_summarized}=    Get Forecast Row Count    file=${OUTPUT_DIR}/${DEFAULT_HTML_FILE}
    Remove File    path=${OUTPUT_DIR}/${DEFAULT_HTML_FILE}

    Log    message=Running command with no-summarize    level=INFO
    Generate Forecast Site
    ...    ${OUTPUT_DIR}
    ...    @{CLI_ARGS_NO_FLATTEN}
    Single Forecast Report    ${OUTPUT_DIR}/${DEFAULT_HTML_FILE}
    ${rows_not_summarized}=    Get Forecast Row Count    file=${OUTPUT_DIR}/index.html
    Should Be True    ${rows_summarized} < ${rows_not_summarized}
