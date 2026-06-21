import allure
import pytest

from common.assertions import assert_db_result, assert_json_field, assert_status_code
from common.data_loader import load_json_data


CASES = load_json_data("data/api_cases.json")


@allure.epic("API Test Framework")
@allure.feature("JSON Data Driven API Tests")
@pytest.mark.api
@pytest.mark.parametrize("case", CASES, ids=[case["case_name"] for case in CASES])
def test_api_case(api_client, db_client, case):
    allure.dynamic.title(case["case_name"])

    response = api_client.request(
        method=case["method"],
        path=case["path"],
        params=case.get("params"),
        json=case.get("json"),
        headers=case.get("headers"),
    )

    assert_status_code(response, case["expected_status_code"])
    response_json = response.json()

    for expected_field in case.get("expected_fields", []):
        with allure.step(f"Assert response field {expected_field['jsonpath']}"):
            assert_json_field(
                response_json,
                expected_field["jsonpath"],
                expected_field["expected"],
            )

    for db_assertion in case.get("db_assertions", []):
        with allure.step(f"Assert database result {db_assertion['sql']}"):
            actual_value = db_client.query_one(
                db_assertion["sql"],
                tuple(db_assertion.get("params", [])),
            )
            assert_db_result(actual_value, db_assertion["expected"])
