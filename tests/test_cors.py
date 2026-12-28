from fastapi.testclient import TestClient

from app.main import app


def test_www_production_origin_passes_cors_preflight():
    client = TestClient(app)

    response = client.options(
        "/api/auth/login",
        headers={
            "Origin": "https://www.uiya-alumni.ci",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "authorization,content-type",
        },
    )

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "https://www.uiya-alumni.ci"
    assert response.headers["access-control-allow-credentials"] == "true"
