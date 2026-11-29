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

        # --------------------------------------------------
        # CREATE CRAFT
        # --------------------------------------------------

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

        # ID is needed before creating image / parts
        db.session.flush()


        # --------------------------------------------------
        # IMAGE
        # --------------------------------------------------

        if image_url:

            craft_image = CraftImage(
                image_path=image_url,
                craft_id=new_craft.id
            )

            db.session.add(craft_image)


        # --------------------------------------------------
        # MULTIPLE CRAFT PARTS
        # --------------------------------------------------

        part_names = request.form.getlist("part_name")
        part_descriptions = request.form.getlist("part_description")
        part_materials = request.form.getlist("part_material")
        part_techniques = request.form.getlist("part_technique")
        part_tools = request.form.getlist("part_tool")
        part_colors = request.form.getlist("part_color")
        part_patterns = request.form.getlist("part_pattern")


        for index, part_name in enumerate(part_names):

            if not part_name.strip():
                continue

            craft_part = CraftPart(
                name=part_name,

                description=(
                    part_descriptions[index]
                    if index < len(part_descriptions)
                    else None
                ),

                material=(
                    part_materials[index]
                    if index < len(part_materials)
                    else None
                ),

                technique=(
                    part_techniques[index]
                    if index < len(part_techniques)
                    else None
                ),

                tool=(
                    part_tools[index]
                    if index < len(part_tools)
                    else None
                ),

                color=(
                    part_colors[index]
                    if index < len(part_colors)
                    else None
                ),

                pattern=(
                    part_patterns[index]
                    if index < len(part_patterns)
                    else None
                ),

                craft_id=new_craft.id
            )

            db.session.add(craft_part)


        # --------------------------------------------------
        # SAVE EVERYTHING
        # --------------------------------------------------

        db.session.commit()


        # Redirect to the newly-created craft
        return redirect(
            url_for(
                "main.craft_detail",
                craft_id=new_craft.id
            )
        )


    return render_template("create_craft.html")

@bp.route("/crafts")
def crafts():

    search_query = request.args.get("q", "").strip()

    if search_query:
        all_crafts = Craft.query.filter(
            Craft.name.ilike(f"%{search_query}%")
        ).all()
    else:
        all_crafts = Craft.query.all()

    return render_template(
        "crafts.html",
        crafts=all_crafts
    )


@bp.route("/craft_detail/<int:craft_id>")
def craft_detail(craft_id):

    craft = db.session.get(
        Craft,
        craft_id
    )

    if craft is None:
        return "Craft not found.", 404

    return render_template(
        "craft_detail.html",
        craft=craft
    )

@bp.route("/admin/seed-images")
def seed_images_route():
    from seed_images import seed_images

    seed_images()

    return "Craft images seeded successfully."