from faker import Faker

from app import create_app
from storage.models import db, User, Craft


fake = Faker()
app = create_app()


craft_examples = [
    {
        "name": "Handmade Ceramic Mug",
        "craft_type": "Pottery",
        "location": "Kütahya, Türkiye",
        "description": "A handmade ceramic mug decorated with traditional floral motifs.",
        "material": "Clay",
        "production_method": "Hand shaping and glazing",
        "story": "Inspired by traditional ceramic craftsmanship.",
        "cultural_information": "Kütahya is known for its long ceramic and tile-making tradition.",
        "pattern": "Floral"
    },
    {
        "name": "Handwoven Wool Rug",
        "craft_type": "Textile Weaving",
        "location": "Anatolia, Türkiye",
        "description": "A handwoven wool rug with geometric motifs.",
        "material": "Wool",
        "production_method": "Hand weaving",
        "story": "Traditional rugs often carry regional symbols and motifs.",
        "cultural_information": "Rug weaving has a long tradition in Anatolia.",
        "pattern": "Geometric"
    },
    {
        "name": "Traditional Woven Basket",
        "craft_type": "Basketry",
        "location": "Aegean Region, Türkiye",
        "description": "A handmade basket produced using natural plant fibers.",
        "material": "Natural Fiber",
        "production_method": "Basket weaving",
        "story": "Traditionally used for carrying and storing food and household items.",
        "cultural_information": "Basketry is a practical craft found in many rural communities.",
        "pattern": "Woven"
    },
    {
        "name": "Decorative Wood Carving",
        "craft_type": "Wood Carving",
        "location": "Safranbolu, Türkiye",
        "description": "Decorative wooden craft with hand-carved motifs.",
        "material": "Wood",
        "production_method": "Hand carving",
        "story": "Wood carving has traditionally been used in architecture and household objects.",
        "cultural_information": "Traditional wooden ornamentation is visible in historic houses and objects.",
        "pattern": "Floral"
    }
]


with app.app_context():

    if User.query.count() == 0:
        for _ in range(5):
            user = User(
                email=fake.unique.email(),
                password="123456",
                about=fake.sentence()
            )

            db.session.add(user)

        db.session.commit()

    users = User.query.all()

    if Craft.query.count() == 0:
        for index, craft_data in enumerate(craft_examples):

            owner = users[index % len(users)]

            craft = Craft(
                name=craft_data["name"],
                craft_type=craft_data["craft_type"],
                location=craft_data["location"],
                description=craft_data["description"],
                material=craft_data["material"],
                production_method=craft_data["production_method"],
                story=craft_data["story"],
                cultural_information=craft_data["cultural_information"],
                pattern=craft_data["pattern"],
                user_id=owner.id
            )

            db.session.add(craft)

        db.session.commit()

    print("Database seeded successfully.")