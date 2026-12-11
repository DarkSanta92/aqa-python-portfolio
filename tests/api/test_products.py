from models.api_models import ProductResponse


def test_get_single_product_schema(api_session, api_base_url):
    response = api_session.get(f"{api_base_url}/products/1")

    assert response.status_code == 200
    product = ProductResponse(**response.json())
    assert product.id == 1

def test_get_nonexistent_product_returns_404(api_session, api_base_url):
    response = api_session.get(f"{api_base_url}/products/999999")
    assert response.status_code == 404

