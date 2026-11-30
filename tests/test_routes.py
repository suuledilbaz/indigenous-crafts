from storage.models import User
from storage.models import User, Craft

def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Discover Indigenous Crafts" in response.data

def test_register_user(client):
    response = client.post(
        "/register",
        data={
            "email": "newuser@example.com",
            "password": "Password123!"
        },
        follow_redirects=False
    )

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/")

def test_duplicate_email(client, app):
    client.post(
        "/register",
        data={
            "email": "duplicate@example.com",
            "password": "Password123!"
        }
    )

    response = client.post(
        "/register",
        data={
            "email": "duplicate@example.com",
            "password": "Password123!"
        }
    )

    assert response.status_code == 400

def test_login_success(client):
    client.post(
        "/register",
        data={
            "email": "login@example.com",
            "password": "Password123!"
        }
    )

    client.get("/logout")

    response = client.post(
        "/login",
        data={
            "email": "login@example.com",
            "password": "Password123!"
        },
        follow_redirects=False
    )

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/")

def test_login_wrong_password(client):
    client.post(
        "/register",
        data={
            "email": "wrongpass@example.com",
            "password": "Password123!"
        }
    )

    client.get("/logout")

    response = client.post(
        "/login",
        data={
            "email": "wrongpass@example.com",
            "password": "WrongPassword!"
        }
    )

    assert response.status_code == 401

def test_create_craft(client, app):
    client.post(
        "/register",
        data={
            "email": "craftuser@example.com",
            "password": "123456"
        }
    )

    response = client.post(
        "/create_craft",
        data={
            "name": "Handmade Ceramic Mug",
            "craft_type": "Pottery",
            "location": "Kütahya, Türkiye",
            "description": "A handmade ceramic mug.",
            "material": "Clay",
            "production_method": "Hand shaping and glazing",
            "story": "Inspired by traditional pottery.",
            "cultural_information": "Related to Kütahya ceramic tradition.",
            "pattern": "Floral"
        }
    )

    assert response.status_code == 302
    assert "/craft_detail/" in response.headers["Location"]

    with app.app_context():
        craft = Craft.query.filter_by(
            name="Handmade Ceramic Mug"
        ).first()

        assert craft is not None
        assert craft.craft_type == "Pottery"
        assert craft.location == "Kütahya, Türkiye"

    with app.app_context():
        craft = Craft.query.filter_by(
            name="Handmade Ceramic Mug"
        ).first()

        assert craft is not None
        assert craft.craft_type == "Pottery"
        assert craft.location == "Kütahya, Türkiye"
        assert craft.material == "Clay"

def test_search_craft(client):
    client.post(
        "/register",
        data={
            "email": "searchuser@example.com",
            "password": "123456"
        }
    )

    client.post(
        "/create_craft",
        data={
            "name": "Handmade Ceramic Mug",
            "craft_type": "Pottery",
            "location": "Kütahya, Türkiye",
            "description": "A handmade ceramic mug.",
            "material": "Clay",
            "production_method": "Hand shaping",
            "story": "",
            "cultural_information": "",
            "pattern": "Floral"
        }
    )

    response = client.get("/crafts?q=Ceramic")

    assert response.status_code == 200
    assert b"Handmade Ceramic Mug" in response.data


def test_craft_detail_not_found(client):
    response = client.get("/craft_detail/999")

    assert response.status_code == 404