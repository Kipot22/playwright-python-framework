
from playwright.sync_api import APIRequestContext

def test_verify_login_valid_credentials(api: APIRequestContext, test_user):
    body = api.post(
        "/api/verifyLogin",
        form={"email": test_user["email"], "password": test_user["password"]}).json()
    assert body["responseCode"] == 200
    assert body["message"] == "User exists!"

def test_verify_login_wrong_password(api: APIRequestContext, test_user):
    body = api.post(
        "/api/verifyLogin",
        form={"email": test_user["email"], "password": "wrong"}).json()
    assert body["responseCode"] == 404
    assert body["message"] == "User not found!"

def test_verify_login_unknown_email(api: APIRequestContext, test_user):
    body = api.post(
        "/api/verifyLogin",
        form={"email": "nobody@example.com", "password": test_user["password"]}).json()
    assert body["responseCode"] == 404
    assert body["message"] == "User not found!"

def test_verify_login_empty_form(api: APIRequestContext):
    body = api.post("/api/verifyLogin", form={}).json()
    assert body["responseCode"] == 400
    assert body["message"] == "Bad request, email or password parameter is missing in POST request."

def test_verify_login_missing_email(api: APIRequestContext, test_user):
    body = api.post(
        "/api/verifyLogin",
        form={"password": test_user["password"]}).json()
    assert body["responseCode"] == 400
    assert body["message"] == "Bad request, email or password parameter is missing in POST request."

def test_verify_login_missing_password(api: APIRequestContext, test_user):
    body = api.post(
        "/api/verifyLogin",
        form={"email": test_user["email"]}).json()
    assert body["responseCode"] == 400
    assert body["message"] == "Bad request, email or password parameter is missing in POST request."

def test_verify_login_wrong_method(api: APIRequestContext, test_user):
    body = api.delete(
        "/api/verifyLogin").json()
    assert body["responseCode"] == 405
    assert body["message"] == "This request method is not supported."

def test_verify_login_invalid_parameter(api: APIRequestContext, test_user):
    body = api.post(
        "/api/verifyLogin",
        form={"name": test_user["email"], "password": test_user["password"]}).json()
    assert body["responseCode"] == 400
    assert body["message"] == "Bad request, email or password parameter is missing in POST request."

def test_verify_login_broken_parameter(api: APIRequestContext, test_user):
    body = api.post(
        "/api/verifyLogin",
        form={"name": test_user["email"], "pass": test_user["password"]}).json()
    assert body["responseCode"] == 400
    assert body["message"] == "Bad request, email or password parameter is missing in POST request."