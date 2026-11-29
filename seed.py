from faker import Faker

from app import create_app
from storage.models import (
    db,
    User,
    Craft,
    Tag,
    Measurement,
    CraftPart,
)


fake = Faker()


CRAFTS = [
    {
        "name": "Diné Handwoven Rug",
        "craft_type": "Textile Weaving",
        "culture": "Diné (Navajo)",
        "location": "Navajo Nation, Arizona, USA",
        "latitude": 36.0672,
        "longitude": -109.1880,
        "description": (
            "A handwoven textile traditionally produced on upright looms, "
            "known for carefully constructed geometric compositions."
        ),
        "material": "Wool",
        "production_method": "Hand weaving on an upright loom",
        "pattern": "Geometric",
        "story": (
            "Diné weaving is an important textile tradition passed through "
            "generations and closely connected with family and community knowledge."
        ),
        "cultural_information": (
            "Weaving is associated with Diné cultural knowledge, artistic practice "
            "and intergenerational learning."
        ),
        "distinguished_features": (
            "Strong geometric structure, hand-spun or prepared wool, and dense weaving."
        ),
        "tags": ["weaving", "textile", "wool", "geometric"],
        "measurements": [
            ("Width", 90, "cm"),
            ("Length", 150, "cm"),
        ],
        "parts": [
            {
                "name": "Woven Body",
                "description": "Main textile surface of the rug.",
                "material": "Wool",
                "technique": "Hand weaving",
                "tool": "Upright loom",
                "color": "Red, Black, Cream",
                "pattern": "Geometric",
            }
        ],
    },

    {
        "name": "Māori Kete",
        "craft_type": "Basketry",
        "culture": "Māori",
        "location": "Aotearoa New Zealand",
        "latitude": -40.9006,
        "longitude": 174.8860,
        "description": (
            "A woven basket traditionally created using plant fibres such as harakeke."
        ),
        "material": "Harakeke fibre",
        "production_method": "Plaiting and weaving",
        "pattern": "Woven geometric structure",
        "story": (
            "Kete are practical and culturally significant woven objects that can "
            "serve many purposes."
        ),
        "cultural_information": (
            "The knowledge required for preparing fibres and weaving is traditionally "
            "shared through Māori weaving practices."
        ),
        "distinguished_features": (
            "Flexible plant fibres, structured plaiting and integrated handles."
        ),
        "tags": ["basketry", "weaving", "plant-fibre", "maori"],
        "measurements": [
            ("Width", 35, "cm"),
            ("Height", 30, "cm"),
        ],
        "parts": [
            {
                "name": "Basket Body",
                "material": "Harakeke fibre",
                "technique": "Weaving",
                "tool": "Hand preparation tools",
                "color": "Natural",
                "pattern": "Plaited",
            },
            {
                "name": "Handles",
                "material": "Harakeke fibre",
                "technique": "Braiding",
                "tool": "Hand",
                "color": "Natural",
                "pattern": "Braided",
            },
        ],
    },

    {
        "name": "Inuit Soapstone Carving",
        "craft_type": "Stone Carving",
        "culture": "Inuit",
        "location": "Nunavut, Canada",
        "latitude": 64.2823,
        "longitude": -96.4911,
        "description": (
            "A hand-carved stone sculpture often representing animals, people "
            "or subjects connected with northern life."
        ),
        "material": "Soapstone",
        "production_method": "Hand carving and polishing",
        "pattern": "Figurative",
        "story": (
            "Stone carving became an internationally recognized form of Inuit art "
            "and continues to be practiced by artists across Arctic communities."
        ),
        "cultural_information": (
            "Many carvings reflect observations of animals, people and life in Arctic environments."
        ),
        "distinguished_features": "Smooth polished surfaces and simplified sculptural forms.",
        "tags": ["carving", "stone", "inuit", "sculpture"],
        "measurements": [
            ("Height", 22, "cm"),
            ("Width", 15, "cm"),
        ],
        "parts": [],
    },

    {
        "name": "Ainu Attus Robe",
        "craft_type": "Textile",
        "culture": "Ainu",
        "location": "Hokkaido, Japan",
        "latitude": 43.2203,
        "longitude": 142.8635,
        "description": (
            "A traditional Ainu robe made using fibres obtained from tree bark."
        ),
        "material": "Elm bark fibre",
        "production_method": "Fibre preparation and weaving",
        "pattern": "Decorative linear motifs",
        "story": (
            "Attus textiles demonstrate extensive knowledge of harvesting, "
            "preparing and weaving plant fibres."
        ),
        "cultural_information": (
            "Textile production is one expression of Ainu material culture and craftsmanship."
        ),
        "distinguished_features": "Bark-fibre cloth with distinctive decorative motifs.",
        "tags": ["textile", "ainu", "bark-fibre", "weaving"],
        "measurements": [
            ("Length", 120, "cm"),
        ],
        "parts": [],
    },

    {
        "name": "Wayuu Mochila Bag",
        "craft_type": "Textile Bag",
        "culture": "Wayuu",
        "location": "La Guajira, Colombia",
        "latitude": 11.3548,
        "longitude": -72.5205,
        "description": (
            "A colourful handmade shoulder bag produced using crochet and woven techniques."
        ),
        "material": "Cotton or synthetic yarn",
        "production_method": "Crochet and weaving",
        "pattern": "Geometric",
        "story": (
            "Mochila bags are strongly associated with Wayuu textile craftsmanship."
        ),
        "cultural_information": (
            "Their patterns and construction demonstrate highly developed textile skills."
        ),
        "distinguished_features": "Bright colours, circular body and long woven strap.",
        "tags": ["bag", "crochet", "wayuu", "geometric"],
        "measurements": [
            ("Height", 30, "cm"),
            ("Diameter", 25, "cm"),
        ],
        "parts": [
            {
                "name": "Bag Body",
                "material": "Yarn",
                "technique": "Crochet",
                "tool": "Crochet hook",
                "color": "Multicolour",
                "pattern": "Geometric",
            },
            {
                "name": "Shoulder Strap",
                "material": "Yarn",
                "technique": "Weaving",
                "tool": "Hand loom",
                "color": "Multicolour",
                "pattern": "Geometric",
            },
        ],
    },

    {
        "name": "Zapotec Wool Rug",
        "craft_type": "Textile Weaving",
        "culture": "Zapotec",
        "location": "Teotitlán del Valle, Oaxaca, Mexico",
        "latitude": 17.0297,
        "longitude": -96.5190,
        "description": (
            "A wool textile woven on a loom and associated with the weaving "
            "traditions of Teotitlán del Valle."
        ),
        "material": "Wool",
        "production_method": "Loom weaving",
        "pattern": "Geometric",
        "story": (
            "Families in Teotitlán del Valle maintain long-standing weaving traditions."
        ),
        "cultural_information": (
            "Textile knowledge is commonly transmitted through family workshops."
        ),
        "distinguished_features": "Dense wool construction and bold geometric motifs.",
        "tags": ["zapotec", "rug", "wool", "weaving"],
        "measurements": [
            ("Width", 80, "cm"),
            ("Length", 140, "cm"),
        ],
        "parts": [],
    },

    {
        "name": "Sámi Duodji Bracelet",
        "craft_type": "Handicraft",
        "culture": "Sámi",
        "location": "Sápmi, Northern Scandinavia",
        "latitude": 68.9690,
        "longitude": 23.2900,
        "description": (
            "A handcrafted bracelet inspired by Sámi duodji traditions."
        ),
        "material": "Leather and metal thread",
        "production_method": "Braiding and hand stitching",
        "pattern": "Braided",
        "story": (
            "Duodji refers to Sámi craft traditions that combine utility, "
            "skill and cultural knowledge."
        ),
        "cultural_information": (
            "Materials and designs vary according to maker, region and intended use."
        ),
        "distinguished_features": "Braided decorative surface with leather construction.",
        "tags": ["duodji", "sami", "leather", "braiding"],
        "measurements": [
            ("Length", 19, "cm"),
        ],
        "parts": [],
    },

    {
        "name": "Anishinaabe Birchbark Basket",
        "craft_type": "Basketry",
        "culture": "Anishinaabe",
        "location": "Great Lakes Region, North America",
        "latitude": 46.5000,
        "longitude": -84.5000,
        "description": (
            "A container made from birch bark and traditionally assembled "
            "with natural materials."
        ),
        "material": "Birch bark",
        "production_method": "Cutting, folding and stitching",
        "pattern": "Natural and decorative",
        "story": (
            "Birch bark has long been used in the Great Lakes region to create "
            "lightweight and practical objects."
        ),
        "cultural_information": (
            "The craft reflects detailed knowledge of local materials and their properties."
        ),
        "distinguished_features": "Lightweight bark body with stitched edges.",
        "tags": ["basketry", "birch-bark", "anishinaabe", "natural-material"],
        "measurements": [
            ("Height", 20, "cm"),
            ("Width", 28, "cm"),
        ],
        "parts": [],
    },
]


def get_or_create_tag(name):
    tag = Tag.query.filter_by(name=name).first()

    if tag is None:
        tag = Tag(name=name)
        db.session.add(tag)

    return tag


def seed_database():
    # Don't create duplicates every time the app starts
    if Craft.query.count() > 0:
        print("Craft data already exists. Seed skipped.")
        return

    user = User.query.first()

    if user is None:
        user = User(
            email=fake.unique.email(),
            password="123456",
            about="Craft enthusiast and demo contributor.",
        )

        db.session.add(user)
        db.session.flush()

    for data in CRAFTS:

        craft = Craft(
            name=data["name"],
            craft_type=data["craft_type"],
            culture=data["culture"],
            location=data["location"],
            latitude=data["latitude"],
            longitude=data["longitude"],
            description=data["description"],
            material=data["material"],
            production_method=data["production_method"],
            pattern=data["pattern"],
            story=data["story"],
            cultural_information=data["cultural_information"],
            distinguished_features=data["distinguished_features"],
            user_id=user.id,
        )

        db.session.add(craft)
        db.session.flush()

        for tag_name in data["tags"]:
            craft.tags.append(get_or_create_tag(tag_name))

        for measurement_name, value, unit in data["measurements"]:
            measurement = Measurement(
                name=measurement_name,
                value=value,
                unit=unit,
                craft_id=craft.id,
            )

            db.session.add(measurement)

        for part_data in data["parts"]:
            part = CraftPart(
                name=part_data["name"],
                description=part_data.get("description"),
                material=part_data.get("material"),
                technique=part_data.get("technique"),
                tool=part_data.get("tool"),
                color=part_data.get("color"),
                pattern=part_data.get("pattern"),
                craft_id=craft.id,
            )

            db.session.add(part)

    db.session.commit()

    print(f"{len(CRAFTS)} crafts created successfully.")


if __name__ == "__main__":
    app = create_app()

    with app.app_context():
        seed_database()