from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


# =========================================================
# ASSOCIATION TABLES
# =========================================================

craft_tags = db.Table(
    "craft_tags",

    db.Column(
        "craft_id",
        db.Integer,
        db.ForeignKey("craft.id"),
        primary_key=True
    ),

    db.Column(
        "tag_id",
        db.Integer,
        db.ForeignKey("tag.id"),
        primary_key=True
    )
)


# =========================================================
# USER
# =========================================================
user_follow= db.Table(
    "user_follow",
    db.Column(
        "follower_id",
        db.Integer,
        db.ForeignKey("user.id"),
        primary_key=True
    ),
    db.Column(
        "followed_id",
        db.Integer,
        db.ForeignKey("user.id"),
        primary_key=True
    )
)

# =========================================================
# USER - CRAFT FOLLOW ASSOCIATION TABLE
# =========================================================

craft_follow = db.Table(
    "craft_follow",

    db.Column(
        "user_id",
        db.Integer,
        db.ForeignKey("user.id"),
        primary_key=True
    ),

    db.Column(
        "craft_id",
        db.Integer,
        db.ForeignKey("craft.id"),
        primary_key=True
    )
)
class User(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(255),
        nullable=False
    )

    about = db.Column(
        db.Text,
        nullable=True
    )

    followed_users = db.relationship(
    "User",
    secondary=user_follow,

    primaryjoin=(
        id == user_follow.c.follower_id
    ),

    secondaryjoin=(
        id == user_follow.c.followed_id
    ),

    backref=db.backref(
        "followers",
        lazy="dynamic"
    ),

    lazy="dynamic"
)
 
    followed_crafts = db.relationship(
       
    "Craft",
    secondary=craft_follow,
    backref=db.backref(
        "followers",
        lazy="dynamic"
    ),
    lazy="dynamic"
)

# =========================================================
# CRAFT
# =========================================================

class Craft(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(200),
        nullable=False
    )

    craft_type = db.Column(
        db.String(120),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=True
    )

    material = db.Column(
        db.String(120),
        nullable=True
    )

    production_method = db.Column(
        db.Text,
        nullable=True
    )

    story = db.Column(
        db.Text,
        nullable=True
    )

    cultural_information = db.Column(
        db.Text,
        nullable=True
    )

    pattern = db.Column(
        db.String(200),
        nullable=True
    )

    location = db.Column(
        db.String(200),
        nullable=False
    )

    culture = db.Column(
        db.String(150),
        nullable=True
    )

    distinguished_features = db.Column(
        db.Text,
        nullable=True
    )

    latitude = db.Column(
        db.Float,
        nullable=True
    )

    longitude = db.Column(
        db.Float,
        nullable=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

    # Contributor relationship
    contributor = db.relationship(
        "User",
        backref="crafts"
    )

    tags = db.relationship(
        "Tag",
        secondary=craft_tags,
        backref="crafts"
    )

    parts = db.relationship(
        "CraftPart",
        backref="craft",
        cascade="all, delete-orphan"
    )

    measurements = db.relationship(
        "Measurement",
        backref="craft",
        cascade="all, delete-orphan"
    )

    images = db.relationship(
        "CraftImage",
        backref="craft",
        cascade="all, delete-orphan"
    )


# =========================================================
# TAG
# =========================================================

class Tag(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )


# =========================================================
# MEASUREMENT
# =========================================================

class Measurement(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        nullable=False
    )

    value = db.Column(
        db.Float,
        nullable=False
    )

    unit = db.Column(
        db.String(50),
        nullable=False
    )

    craft_id = db.Column(
        db.Integer,
        db.ForeignKey("craft.id"),
        nullable=False
    )


# =========================================================
# CRAFT IMAGE
# =========================================================

class CraftImage(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    image_path = db.Column(
        db.String(500),
        nullable=False
    )

    craft_id = db.Column(
        db.Integer,
        db.ForeignKey("craft.id"),
        nullable=False
    )


# =========================================================
# CRAFT PART
# =========================================================

class CraftPart(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(150),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=True
    )

    material = db.Column(
        db.String(150),
        nullable=True
    )

    technique = db.Column(
        db.String(150),
        nullable=True
    )

    tool = db.Column(
        db.String(150),
        nullable=True
    )

    color = db.Column(
        db.String(100),
        nullable=True
    )

    pattern = db.Column(
        db.String(150),
        nullable=True
    )

    craft_id = db.Column(
        db.Integer,
        db.ForeignKey("craft.id"),
        nullable=False
    )


# =========================================================
# CONTROLLED VOCABULARY
# =========================================================

class CraftType(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    definition = db.Column(
        db.Text,
        nullable=True
    )


class Material(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    definition = db.Column(
        db.Text,
        nullable=True
    )


class Technique(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    definition = db.Column(
        db.Text,
        nullable=True
    )


class Tool(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    definition = db.Column(
        db.Text,
        nullable=True
    )


class Pattern(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    definition = db.Column(
        db.Text,
        nullable=True
    )


# =========================================================
# COLOR HIERARCHY
# =========================================================

class Color(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    definition = db.Column(
        db.Text,
        nullable=True
    )

    parent_id = db.Column(
        db.Integer,
        db.ForeignKey("color.id"),
        nullable=True
    )

    parent = db.relationship(
        "Color",
        remote_side=[id],
        backref="shades"
    )