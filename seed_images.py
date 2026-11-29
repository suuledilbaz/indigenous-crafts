from app import create_app
from storage.models import db, Craft, CraftImage


IMAGES = {
    "Diné Handwoven Rug":
        "https://sma-search-api.ku.edu/271eaba00a5896ad7d382f6b3cfa5eeedb2599d8ed4071cc8fc9bad7b36fd308/2007.6918view2.jpg",

    "Māori Kete":
        "https://co3-api-mediastorage.s3.ap-southeast-2.amazonaws.com/18083/preview",

    "Inuit Soapstone Carving":
    "https://commons.wikimedia.org/wiki/Special:Redirect/file/National_Museum_of_Ethnology,_Osaka_-_Soapstone_carving_(cross_and_shaman%27s_drum)_-_Inuit_people_in_Canada_-_Made_by_Johanasie_Tulugak_in_1989.jpg",

    "Ainu Attus Robe":
    "https://commons.wikimedia.org/wiki/Special:Redirect/file/Ainu_attush_robe,_Hokkaido,_Japan,_19th_c.JPG",

    "Wayuu Mochila Bag":
        "https://souvenirscolombia.com.co/public/catalogo/mochiladiseo5.PNG",

    "Zapotec Wool Rug":
    "https://commons.wikimedia.org/wiki/Special:Redirect/file/RugsTexSaleTeotitlan1.JPG",
    "Sámi Duodji Bracelet":
        "https://kilacph.dk/cdn/shop/collections/Noa-Brown-5056-09.jpg?v=1695649702",

    "Anishinaabe Birchbark Basket":
        "https://northhouse.org/images/cache/assets/uploads/course_images/Marion_Wiigwaas_Makak_1-700x700.jpg",
}


def seed_images():

    for craft_name, image_url in IMAGES.items():

        craft = Craft.query.filter_by(
            name=craft_name
        ).first()

        if craft is None:
            print(f"Craft not found: {craft_name}")
            continue

        # Delete old image records
        for old_image in list(craft.images):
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