
def test_api_get_request(playwright):
    request = playwright.request.new_context()
    response = request.get("https://jsonplaceholder.typicode.com/posts/1")

    assert response.status == 200
    json = response.json()
    print(json)
    assert json["userId"] == 1

    request.dispose()
    print("Test passed")
