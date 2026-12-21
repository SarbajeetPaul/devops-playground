import uuid

import pytest

def unique_text():
    return f"pytest-{uuid.uuid4()}"

def test_create_note_returns_201_and_the_note(api):
    text = unique_text()
    r = api.post("/notes", json={"text": text})
    assert r.status_code == 201
    body = r.json()
    assert body["text"] == text
    assert body["id"] > 0

def test_create_note_appears_in_the_list(api):
    text = unique_text()
    api .post("/notes", json={"text": text})
    notes = api.get("/notes").json()
    assert text in [n["text"] for n in notes]

@pytest.mark.parametrize("payload", [{}, {"text": ""}, {"text": "   "}])
def test_invalid_note_is_rejected_with_400(api, payload):
    r = api.post("/notes", json=payload)
    assert r.status_code == 400
    assert "error" in r.json()

def test_malformed_json_is_rejected_with_400(api):
    r = api.post("/notes", data="{not json", headers={"Content-Type": "application/json"})
    assert r.status_code == 400