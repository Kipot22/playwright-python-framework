from playwright.sync_api import APIRequestContext

from models.products import ProductsListResponse

def test_products_list_matches_schema(api: APIRequestContext):
    response = api.get("/api/productsList")
    data = ProductsListResponse.model_validate(response.json())
    assert data.responseCode == 200
    assert len(data.products) > 0

def test_products_have_unique_ids(api: APIRequestContext):
    data = ProductsListResponse.model_validate(api.get("/api/productsList").json())

    ids = [product.id for product in data.products]
    assert len(ids) == len(set(ids)), "Duplicate product ids found"
