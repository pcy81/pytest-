from jsonpath_ng import parse


def assert_status_code(response, expected_status_code: int) -> None:
    assert response.status_code == expected_status_code, (
        f"Expected status code {expected_status_code}, got {response.status_code}. "
        f"Response: {response.text}"
    )


def assert_json_field(response_json: dict, jsonpath: str, expected_value) -> None:
    matches = [match.value for match in parse(jsonpath).find(response_json)]
    assert matches, f"JSONPath not found: {jsonpath}. Response: {response_json}"
    assert expected_value in matches, (
        f"Expected {jsonpath} to contain {expected_value!r}, got {matches!r}"
    )


def assert_db_result(actual_value, expected_value) -> None:
    assert actual_value == expected_value, (
        f"Expected database value {expected_value!r}, got {actual_value!r}"
    )
