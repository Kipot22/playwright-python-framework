from playwright.sync_api import APIRequestContext

from test_data.users import build_user

def test_user_lifecycle(api: APIRequestContext):
    user = build_user()
    credentials = {"email": user["email"], "password": user["password"]}

    # 1. Create account
    body = api.post("/api/createAccount", form=user).json()
    assert body["responseCode"] == 201
    assert body["message"] == "User created!"

    # 2. Login works
    body = api.post("/api/verifyLogin", form=credentials).json()
    assert body["responseCode"] == 200
    assert body["message"] == "User exists!"

    # 3. User details are saved correctly
    body = api.get("api/getUserDetailByEmail", params={"email": user["email"]}).json()
    assert body["responseCode"] == 200
    assert body["user"]["email"] == user["email"]
    assert body["user"]["name"] == user["name"]

    # 4. Update account
    updated_user = {**user, "name": "Updated Name", "city": "Krakow"}
    body = api.put("/api/updateAccount", form=updated_user).json()
    assert body["responseCode"] == 200
    assert body["message"] == "User updated!"

    # 5. Changes are saved
    body = api.get("api/getUserDetailByEmail", params={"email": user["email"]}).json()
    assert body["user"]["name"] == "Updated Name"
    assert body["user"]["city"] == "Krakow"

    # 6. Delete account
    body = api.delete("/api/deleteAccount", form=credentials).json()
    assert body["responseCode"] == 200
    assert body["message"] == "Account deleted!"

    # 7. Login no longer works
    body = api.post("/api/verifyLogin", form=credentials).json()
    assert body["responseCode"] == 404
    assert body["message"] == "User not found!"
