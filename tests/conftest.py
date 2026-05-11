import copy

import pytest
from fastapi.testclient import TestClient

import src.app as app_module

_BASELINE_ACTIVITIES = copy.deepcopy(app_module.activities)


@pytest.fixture
def reset_activities_state():
    app_module.activities = copy.deepcopy(_BASELINE_ACTIVITIES)
    yield
    app_module.activities = copy.deepcopy(_BASELINE_ACTIVITIES)


@pytest.fixture
def client(reset_activities_state):
    with TestClient(app_module.app) as test_client:
        yield test_client
