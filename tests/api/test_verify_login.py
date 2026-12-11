import pytest
from playwright.sync_api import APIRequestContext

def test_verify_login_valid_credentials(api: APIRequestContext, test_user):
    response = api.post("/api/verifyLogin",
                        form={"email": test_user["email"], "password": test_user["password"]})
    body = response.json()