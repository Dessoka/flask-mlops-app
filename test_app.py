from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Flask ML App is running!" in response.data


def test_predict():
    client = app.test_client()
    response = client.post("/predict", json={"text": "hello"})
    assert response.status_code == 200
    assert b"success" in response.data