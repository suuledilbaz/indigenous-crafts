from app import app

from storage.models import (
    db,
    CraftType,
    Material,
    Technique,
    Tool,
    Pattern,
    Color
)


def get_or_create(model, name, definition=None, parent=None):
    existing = model.query.filter_by(
        name=name
    ).first()

    if existing:
        return existing

    item = model(
        name=name,
        definition=definition
    )

    if parent is not None:
        item.parent = parent

    db.session.add(item)

    return item


def seed_vocabularies():

    # =====================================================
    # CRAFT TYPES
    # =====================================================

    craft_types = [
        (
            "Basketry",
            "The craft of making baskets and related woven containers from flexible natural or processed materials."
        ),
        (
            "Textile",
            "Crafts produced using fibers, yarns or fabrics through weaving, knitting, embroidery or similar techniques."
        ),
        (
            "Carving",
            "The shaping of wood, stone, bone or other materials by cutting or removing material."
        ),
        (
            "Jewelry",
            "Decorative wearable objects created from materials such as metal, beads, leather, bone or fibers."
        ),
        (
            "Pottery",
            "Objects made by shaping clay or similar ceramic materials and usually hardening them through firing."
        )
    ]

    for name, definition in craft_types:
        get_or_create(
            CraftType,
            name,
            definition
        )


    # =====================================================
    # MATERIALS
    # =====================================================

    materials = [
        (
            "Wool",
            "Natural animal fiber commonly used in weaving, felting and textile production."
        ),
        (
            "Willow",
            "Flexible woody material traditionally used in basketry and woven structures."
        ),
        (
            "Leather",
            "Processed animal hide used in clothing, accessories, bindings and decorative crafts."
        ),
        (
            "Birch Bark",
            "Flexible bark obtained from birch trees and traditionally used for containers, baskets and decorative objects."
        ),
        (
            "Wood",
            "Natural material obtained from trees and commonly used for carving, construction and decorative crafts."
        ),
        (
            "Cotton",
            "Natural plant fiber widely used for textiles, weaving and embroidery."
        ),
        (
            "Stone",
            "Natural mineral material commonly shaped or carved for decorative, functional or ceremonial objects."
        )
    ]

    for name, definition in materials:
        get_or_create(
            Material,
            name,
            definition
        )


    # =====================================================
    # TECHNIQUES
    # =====================================================

    techniques = [
        (
            "Weaving",
            "The interlacing of threads, fibers or flexible materials to create a structured surface or object."
        ),
        (
            "Twining",
            "A weaving technique in which two or more flexible elements are twisted around structural elements."
        ),
        (
            "Carving",
            "The process of shaping material by cutting, scraping or removing portions from its surface."
        ),
        (
            "Binding",
            "The joining or securing of materials by wrapping or fastening them together."
        ),
        (
            "Embroidery",
            "The decoration of fabric using stitched thread or yarn."
        ),
        (
            "Felting",
            "The process of matting and pressing fibers together to form a dense textile material."
        )
    ]

    for name, definition in techniques:
        get_or_create(
            Technique,
            name,
            definition
        )


    # =====================================================
    # TOOLS
    # =====================================================

    tools = [
        (
            "Awl",
            "A pointed hand tool used for piercing or marking materials such as leather, wood or fibers."
        ),
        (
            "Knife",
            "A cutting tool used for shaping, trimming or preparing craft materials."
        ),
        (
            "Loom",
            "A frame or device used to hold threads under tension during weaving."
        ),
        (
            "Needle",
            "A slender pointed tool used for sewing, embroidery and related textile techniques."
        ),
        (
            "Chisel",
            "A shaped cutting tool used for carving or removing material from wood, stone or similar surfaces."
        )
    ]

    for name, definition in tools:
        get_or_create(
            Tool,
            name,
            definition
        )


    # =====================================================
    # PATTERNS
    # =====================================================

    patterns = [
        (
            "Geometric",
            "A pattern based on repeated shapes, lines, angles or structured mathematical forms."
        ),
        (
            "Floral",
            "A decorative pattern inspired by flowers, leaves and other plant forms."
        ),
        (
            "Striped",
            "A pattern consisting of repeated parallel bands or lines."
        ),
        (
            "Symbolic",
            "A pattern containing motifs that communicate cultural, spiritual or social meaning."
        ),
        (
            "Abstract",
            "A non-representational pattern based on shapes, forms, colors or visual rhythm."
        )
    ]

    for name, definition in patterns:
        get_or_create(
            Pattern,
            name,
            definition
        )


    # =====================================================
    # COLORS
    # =====================================================

    blue = get_or_create(
        Color,
        "Blue",
        "A primary color commonly associated with a wide range of cool shades."
    )

    get_or_create(
        Color,
        "Navy",
        "A very dark shade of blue.",
        parent=blue
    )

    get_or_create(
        Color,
        "Turquoise",
        "A blue-green shade named after the turquoise mineral.",
        parent=blue
    )

    get_or_create(
        Color,
        "Baby Blue",
        "A light and soft shade of blue.",
        parent=blue
    )


    brown = get_or_create(
        Color,
        "Brown",
        "A natural earth color commonly associated with wood, leather and plant materials."
    )

    get_or_create(
        Color,
        "Dark Brown",
        "A deep and dark shade of brown.",
        parent=brown
    )

    get_or_create(
        Color,
        "Light Brown",
        "A pale or softened shade of brown.",
        parent=brown
    )


    red = get_or_create(
        Color,
        "Red",
        "A primary color often used as a strong decorative or symbolic color."
    )

    get_or_create(
        Color,
        "Dark Red",
        "A deep shade of red.",
        parent=red
    )


    green = get_or_create(
        Color,
        "Green",
        "A color strongly associated with plants and natural environments."
    )

    get_or_create(
        Color,
        "Olive Green",
        "A muted yellow-green shade similar to the color of green olives.",
        parent=green
    )


    # =====================================================
    # SAVE
    # =====================================================

    db.session.commit()

    print("Controlled vocabulary seeded successfully.")


if __name__ == "__main__":

    with app.app_context():
        seed_vocabularies()