from playwright.sync_api import APIRequestContext

from models.brands import BrandsListResponse

def test_brands_list_matches_schema(api: APIRequestContext):
    response = api.get("/api/brandsList")
    data = BrandsListResponse.model_validate(response.json())
    assert data.responseCode == 200
    assert len(data.brand) > 0

def test_brands_have_unique_ids(api: APIRequestContext):
    data = BrandsListResponse.model_validate(api.get("/api/brandsList").json())

    ids = [brand.id for brand in data.brand]
    assert len(ids) == len(set(ids)), "Duplicate brand ids found"
