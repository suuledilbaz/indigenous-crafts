from flask import Blueprint, render_template, request, redirect, url_for
from storage.models import db, User, Craft, CraftImage, CraftPart



bp = Blueprint('main', __name__)


@bp.route("/")
def home():
    crafts = Craft.query.limit(6).all()
    return render_template("home.html", crafts=crafts)

@bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            return "This email is already registered."


        new_user = User(
            email=email,
            password=password
        )

        db.session.add(new_user)
        db.session.commit()

        return "Registration successful!"

    return render_template("register.html")

    
@bp.route("/login", methods=["GET", "POST"])       
def login(): 
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user is None:
            return "User not found."

        if user.password != password:
            return "Incorrect password."

        return "Login successful!"

    return render_template("login.html")



@bp.route("/create_craft", methods=["GET", "POST"])
def create_craft():
    if request.method == "POST":

        name = request.form["name"]
        craft_type = request.form["craft_type"]
        location = request.form["location"]

        culture = request.form.get("culture")
        description = request.form.get("description")
        material = request.form.get("material")
        production_method = request.form.get("production_method")
        pattern = request.form.get("pattern")
        story = request.form.get("story")
        cultural_information = request.form.get("cultural_information")
        distinguished_features = request.form.get("distinguished_features")

        latitude = request.form.get("latitude")
        longitude = request.form.get("longitude")

        image_url = request.form.get("image_url")

        user = User.query.first()

        if user is None:
            return "Please register a user first.", 400

        new_craft = Craft(
            name=name,
            craft_type=craft_type,
            location=location,
            culture=culture,
            description=description,
            material=material,
            production_method=production_method,
            pattern=pattern,
            story=story,
            cultural_information=cultural_information,
            distinguished_features=distinguished_features,
            latitude=float(latitude) if latitude else None,
            longitude=float(longitude) if longitude else None,
            user_id=user.id
        )

        db.session.add(new_craft)
        db.session.flush()

        # Image
        if image_url:
            craft_image = CraftImage(
                image_path=image_url,
                craft_id=new_craft.id
            )

            db.session.add(craft_image)

        # Optional Craft Part
        part_name = request.form.get("part_name")

        if part_name:

            craft_part = CraftPart(
                name=part_name,
                description=request.form.get("part_description"),
                material=request.form.get("part_material"),
                technique=request.form.get("part_technique"),
                tool=request.form.get("part_tool"),
                color=request.form.get("part_color"),
                pattern=request.form.get("part_pattern"),
                craft_id=new_craft.id
            )

            db.session.add(craft_part)

        db.session.commit()

        return redirect(
            url_for(
                "main.craft_detail",
                craft_id=new_craft.id
            )
        )

    return render_template("create_craft.html")

