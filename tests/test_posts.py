import pytest


@pytest.mark.parametrize(
    "invalid_payload",
    [
        {"content": "No title", "category": "Tech"},               # нет title
        {"title": "No content", "category": "Tech"},               # нет content
        {"title": "Invalid tags", "content": "Hello", "category": "Tech", "tags": "not-a-list"},  # неверный тип tags
        {},  # пустой словарь
    ],
)
def test_create_post_validation_error(client, invalid_payload):
    response = client.post("/posts", json=invalid_payload)
    assert response.status_code == 422


def test_root(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Blog API is working!"}

def test_create_post_success(client):
    payload = {
        "title": "First post",
        "content": "Hello world",
        "category": "Tech",
        "tags": ["python", "fastapi"],
    }
    response = client.post("/posts", json=payload)
    data = response.json()

    assert response.status_code == 201
    assert data["id"] == 1
    assert "createdAt" in data
    assert "updatedAt" in data  
    assert data["title"] == payload["title"]
    assert data["content"] == payload["content"]
    assert data["category"] == payload["category"]
    assert data["tags"] == payload["tags"]

def test_create_post_default_tags(client):
    payload = {
        "title": "First post",
        "content": "Hello world",
        "category": "Tech"
    }
    response = client.post("/posts", json=payload)
    data = response.json()

    assert response.status_code == 201
    assert data["tags"] == []

def test_get_posts_empty(client):
    response = client.get("/posts")
    data = response.json()

    assert response.status_code == 200
    assert data == []

def test_get_post_by_id_success(client):
    payload = {
        "title": "First post",
        "content": "Hello world",
        "category": "Tech",
        "tags": ["python", "fastapi"],
    }
    client.post("/posts", json=payload)

    response = client.get("/posts/1")
    data = response.json()

    assert response.status_code == 200
    assert data["id"] == 1
    assert data["title"] == payload["title"]
    assert data["content"] == payload["content"]
    assert data["category"] == payload["category"]
    assert data["tags"] == payload["tags"]

def test_get_post_not_found(client):
    response = client.get("/posts/999")
    data = response.json()

    assert response.status_code == 404
    assert data["detail"] == "Post with id 999 not found" 

def test_delete_post_success(client):
    payload = {
        "title": "First post",
        "content": "Hello world",
        "category": "Tech",
        "tags": ["python", "fastapi"],
    }
    post_id = client.post("/posts", json=payload).json()["id"]
    response = client.delete(f"/posts/{post_id}")

    assert response.status_code == 204
    assert client.get(f"/posts/{post_id}").status_code == 404

def test_delete_post_not_found(client):
    response = client.delete("/posts/999")
    data = response.json()

    assert response.status_code == 404
    assert data["detail"] == "Post with id 999 not found"

def test_update_post_success(client):
    payload = {
        "title": "First post",
        "content": "Hello world",
        "category": "Tech",
        "tags": ["python", "fastapi"],
    }
    post_id = client.post("/posts", json=payload).json()["id"]

    update_payload = {
        "title": "Updated post",
        "content": "Updated content",
        "category": "Science",
        "tags": ["updated", "post"],
    }
    response = client.put(f"/posts/{post_id}", json=update_payload)
    data = response.json()

    assert response.status_code == 200
    assert data["id"] == post_id
    assert data["title"] == update_payload["title"]
    assert data["content"] == update_payload["content"]
    assert data["category"] == update_payload["category"]
    assert data["tags"] == update_payload["tags"]

def test_update_post_not_found(client):
    update_payload = {
        "title": "Updated post",
        "content": "Updated content",
        "category": "Science",
        "tags": ["updated", "post"],
    }
    response = client.put("/posts/999", json=update_payload)
    data = response.json()

    assert response.status_code == 404
    assert data["detail"] == "Post with id 999 not found"

def test_search_posts_by_term(client):
    payload1 = {
        "title": "First post",
        "content": "Hello world",
        "category": "Tech",
        "tags": ["python", "fastapi"],
    }
    payload2 = {
        "title": "Second post",
        "content": "Another post about FastAPI",
        "category": "Tech",
        "tags": ["fastapi", "tutorial"],
    }
    client.post("/posts", json=payload1)
    client.post("/posts", json=payload2)

    response = client.get("/posts", params={"term": "fastapi"})
    data = response.json()

    assert response.status_code == 200
    assert len(data) == 1
    assert data[0]["title"] == payload2["title"]