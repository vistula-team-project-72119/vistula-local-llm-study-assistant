def test_create_summary_saves_and_returns_result(client):
    response = client.post("/api/summaries", json={"text": "This is a sufficiently long study passage for the automated API test."})
    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["model"] == "test-fake-model"
    assert len(body["key_points"]) == 3


def test_history_returns_saved_summary(client):
    client.post("/api/summaries", json={"text": "This is a sufficiently long study passage for the automated API test."})
    response = client.get("/api/summaries")
    assert response.status_code == 200
    assert len(response.json()["items"]) == 1


def test_short_input_is_rejected(client):
    response = client.post("/api/summaries", json={"text": "too short"})
    assert response.status_code == 422


def test_missing_text_is_rejected(client):
    response = client.post("/api/summaries", json={})
    assert response.status_code == 422


def test_history_limit_is_bounded(client):
    response = client.get("/api/summaries?limit=1000")
    assert response.status_code == 422
