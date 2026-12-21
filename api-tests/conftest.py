import os
import time

import pytest
import requests

BASE_URL = os.environ.get("BASE_URL" , "http://localhost:8080").rstrip("/")

class Api:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()

    def get(self, path, **kwargs):
        return self.session.get(f"{self.base_url}{path}", timeout=5, **kwargs)
    
    def post(self, path, **kwargs):
        return self.session.post(f"{self.base_url}{path}", timeout=5, **kwargs)

@pytest.fixture(scope="session")
def api():
    deadline = time.time() + 60
    last = "no response"
    while time.time() < deadline:
        try:
            if requests.get(f"{BASE_URL}/health", timeout=2).status_code == 200:
                return Api(BASE_URL)
            last = f"HTTP {r.status_code}"
        except requests.RequestException as exc:
            last = str(exc)
        time.sleep(2)
    pytest.exit(f"API not reachable at {BASE_URL}: {last}", returncode=2)