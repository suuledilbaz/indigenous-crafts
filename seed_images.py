from app import create_app
from storage.models import db, Craft, CraftImage

IMAGES = {
    "Diné Handwoven Rug":
        "https://sma-search-api.ku.edu/271eaba00a5896ad7d382f6b3cfa5eeedb2599d8ed4071cc8fc9bad7b36fd308/2007.6918view2.jpg",

    "Māori Kete":
        "https://co3-api-mediastorage.s3.ap-southeast-2.amazonaws.com/18083/preview",

    "Ainu Attus Robe":
        "https://hali.com/wp-content/uploads/2020/07/D5BA537F-8F79-4907-95BD-F04C7EA5352B.jpeg",

    "Sámi Duodji Bracelet":
        "https://kilacph.dk/cdn/shop/collections/Noa-Brown-5056-09.jpg?v=1695649702",
}


def seed_images():
    for craft_name, image_url in IMAGES.items():

        craft = Craft.query.filter_by(name=craft_name).first()

        if craft is None:
            print(f"Craft not found: {craft_name}")
            continue

        # Eski/kırık image varsa sil
        for old_image in craft.images:
            db.session.delete(old_image)

        db.session.flush()

        new_image = CraftImage(
            image_path=image_url,
            craft_id=craft.id
        )

        db.session.add(new_image)

        print(f"Updated image: {craft_name}")

    db.session.commit()
    print("Craft images updated successfully.")


if __name__ == "__main__":
    app = create_app()

    with app.app_context():
        seed_images()