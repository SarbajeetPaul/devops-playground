def test_root_returns_a_greeting(api):
    r = api.get("/")
    assert r.status_code == 200
    assert r.text.strip()

def test_health_reports_healthy(api):
    r = api.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "healthy"}

def test_version_endpoint_returns_a_version(api):
    r = api.get("/version")
    assert r.status_code == 200
    assert "version" in r.json()

def test_unknown_route_returns_404(api):
    assert api.get("/does-not-exist").status_code == 404