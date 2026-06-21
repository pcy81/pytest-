import pytest

from common.db_client import DBClient
from common.request_client import RequestClient


@pytest.fixture(scope="session")
def api_client():
    return RequestClient()


@pytest.fixture(scope="session")
def db_client():
    return DBClient()
