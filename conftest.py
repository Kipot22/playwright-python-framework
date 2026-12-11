from test_data.users import build_user
import pytest
from playwright.sync_api import APIRequestContext, Playwright
import logging

BASE_URL = "https://automationexercise.com"
logger = logging.getLogger(__name__)

@pytest.fixture(scope="session")
def api(playwright: Playwright):
    context = playwright.request.new_context(base_url=BASE_URL)
    yield context
    context.dispose()

@pytest.fixture
def test_user(api: APIRequestContext):
    user = build_user()
    response = api.post("/api/createAccount", form=user)
    assert response.json()["responseCode"] == 201, response.text()
    logger.info("User created: %s", user["email"])
    yield user

    response = api.delete("/api/deleteAccount", form={"email": user["email"], "password": user["password"]})
    logger.info("User deleted: %s -> %s", user["email"], response.json()["message"])

@pytest.fixture
def users_to_delete(api: APIRequestContext):
    users = []
    yield users
    for user in users:
        api.delete("/api/deleteAccount", form={"email": user["email"], "password": user["password"]})
        logger.info("Cleanup: deleted %s", user["email"])