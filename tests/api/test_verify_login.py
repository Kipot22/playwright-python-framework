import pytest
from playwright.sync_api import APIRequestContext

VERIFY_LOGIN = "/api/verifyLogin"
USER_NOT_FOUND_MESSAGE = "User not found!"
BAD_REQUEST_MESSAGE = "Bad request, email or password parameter is missing in POST request."

def test_verify_login_valid_credentials(api: APIRequestContext, test_user):
    body = api.post(VERIFY_LOGIN,
        form={"email": test_user["email"], "password": test_user["password"]}).json()
    assert body["responseCode"] == 200
    assert body["message"] == "User exists!"

def test_verify_login_wrong_password(api: APIRequestContext, test_user):
    body = api.post(VERIFY_LOGIN,
        form={"email": test_user["email"], "password": "wrong"}).json()
    assert body["responseCode"] == 404
    assert body["message"] == USER_NOT_FOUND_MESSAGE

def test_verify_login_password_is_case_sensitive(api: APIRequestContext, test_user):
    body = api.post(VERIFY_LOGIN,
        form={"email": test_user["email"], "password": test_user["password"].upper()}).json()
    assert body["responseCode"] == 404
    assert body["message"] == USER_NOT_FOUND_MESSAGE

def test_verify_login_email_is_case_insensitive(api: APIRequestContext, test_user):
    body = api.post(VERIFY_LOGIN, form={"email": test_user["email"].upper(), "password": test_user["password"]}).json()
    assert body["responseCode"] == 200

def test_verify_login_unknown_email(api: APIRequestContext, test_user):
    body = api.post(VERIFY_LOGIN,
        form={"email": "nobody@example.com", "password": test_user["password"]}).json()
    assert body["responseCode"] == 404
    assert body["message"] == USER_NOT_FOUND_MESSAGE

def test_verify_login_empty_form(api: APIRequestContext):
    body = api.post(VERIFY_LOGIN, form={}).json()
    assert body["responseCode"] == 400
    assert body["message"] == BAD_REQUEST_MESSAGE

@pytest.mark.parametrize("form",
                         [
                             pytest.param({"email": "", "password": "Test12345!"}, id="empty_email"),
                             pytest.param({"email": "nobody@example.com", "password": ""}, id="empty_password"),
                         ],)
def test_verify_login_empty_parameters(api: APIRequestContext, form):
    body = api.post(VERIFY_LOGIN, form=form).json()
    assert body["responseCode"] in (400, 404)
    assert body["message"] == BAD_REQUEST_MESSAGE

@pytest.mark.parametrize("method", ["GET", "PUT", "DELETE"])
def test_verify_login_wrong_method(api: APIRequestContext, method):
    body = api.fetch(VERIFY_LOGIN, method=method).json()
    assert body["responseCode"] == 405
    assert body["message"] == "This request method is not supported."

def test_verify_login_invalid_parameter(api: APIRequestContext, test_user):
    body = api.post(VERIFY_LOGIN,
        form={"name": test_user["email"], "password": test_user["password"]}).json()
    assert body["responseCode"] == 400
    assert body["message"] == BAD_REQUEST_MESSAGE

def test_verify_login_broken_parameter(api: APIRequestContext, test_user):
    body = api.post(VERIFY_LOGIN,
        form={"name": test_user["email"], "pass": test_user["password"]}).json()
    assert body["responseCode"] == 400
    assert body["message"] == BAD_REQUEST_MESSAGE

@pytest.mark.parametrize("email",
                         [
                             pytest.param("nobody@example.com", id="unknown_email"),
                             pytest.param("' OR '1'='1", id="sql_injection"),
                         ],)
def test_verify_login_sql_injection(api: APIRequestContext, email):
    body = api.post(VERIFY_LOGIN,
        form={"email": email, "password": "Test12345!"}).json()
    assert body["responseCode"] == 404
    assert body["message"] == USER_NOT_FOUND_MESSAGE

@pytest.mark.parametrize("form",
                         [
                             pytest.param({}, id="empty_form"),
                             pytest.param({"password": "Test12345!"}, id="missing_email"),
                             pytest.param({"email": "nobody@example.com"}, id="missing_password"),
                             pytest.param({"name": "nobody@example.com", "password": "Test12345!"}, id="wrong_email_key"),
                             pytest.param({"name": "nobody@example.com", "pass": "Test12345!"}, id="wrong_both_keys"),
                         ],)
def test_verify_login_missing_required_parameters(api: APIRequestContext, form):
    body = api.post(VERIFY_LOGIN, form=form).json()
    assert body["responseCode"] == 400
    assert body["message"] == BAD_REQUEST_MESSAGE