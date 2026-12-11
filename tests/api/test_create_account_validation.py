import uuid

import pytest
from playwright.sync_api import APIRequestContext

from test_data.emails import INVALID_EMAILS, VALID_EMAIL_TEMPLATES
from test_data.users import build_user


@pytest.mark.parametrize("template", VALID_EMAIL_TEMPLATES)
def test_create_account_valid_email(api: APIRequestContext, users_to_delete, template):
    user = build_user(email=template.format(uid=uuid.uuid4().hex[:8]))
    users_to_delete.append(user)

    body = api.post("/api/createAccount", form=user).json()

    assert body["responseCode"] == 201
    assert body["message"] == "User created!"


@pytest.mark.parametrize("email", INVALID_EMAILS)
def test_create_account_invalid_email(api: APIRequestContext, users_to_delete, email):
    user = build_user(email=email.format(uid=uuid.uuid4().hex[:8]))
    users_to_delete.append(user)  # in case the API wrongly accepts it

    body = api.post("/api/createAccount", form=user).json()

    assert body["responseCode"] == 400, f"API accepted invalid email '{email}': {body}"
