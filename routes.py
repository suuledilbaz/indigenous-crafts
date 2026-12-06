import os

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session
)

from storage.models import (
    db,
    User,
    Craft,
    CraftImage,
    CraftPart,
    Tag,
    Measurement,
    CraftType,
    Material,
    Technique,
    Tool,
    Pattern,
    Color
)


bp = Blueprint("main", __name__)


# =========================================================
# HOME
# =========================================================

@bp.route("/")
def home():

    crafts = Craft.query.limit(6).all()

    return render_template(
        "home.html",
        crafts=crafts
    )


# =========================================================
# REGISTER
# =========================================================

@bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        email = request.form["email"].strip()
        password = request.form["password"]

        existing_user = User.query.filter_by(
            email=email
        ).first()

        if existing_user:
            return "This email is already registered.", 400

        new_user = User(
            email=email,
            password=password
        )

        db.session.add(new_user)
        db.session.commit()

        session["user_id"] = new_user.id

        return redirect(
            url_for("main.home")
        )

    return render_template(
        "register.html"
    )


# =========================================================
# LOGIN
# =========================================================

@bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"].strip()
        password = request.form["password"]

        user = User.query.filter_by(
            email=email
        ).first()

        if user is None:
            return "User not found.", 404

        if user.password != password:
            return "Incorrect password.", 401

        session["user_id"] = user.id

        return redirect(
            url_for("main.home")
        )

    return render_template(
        "login.html"
    )


# =========================================================
# LOGOUT
# =========================================================

@bp.route("/logout")
def logout():

    session.clear()

    return redirect(
        url_for("main.home")
    )


# =========================================================
# CREATE CRAFT
# =========================================================

@bp.route(
    "/create_craft",
    methods=["GET", "POST"]
)
def create_craft():

    # --------------------------------------------------
    # AUTHENTICATION CHECK
    # --------------------------------------------------

    user_id = session.get(
        "user_id"
    )

    if user_id is None:

        return redirect(
            url_for("main.login")
        )

    user = db.session.get(
        User,
        user_id
    )

    if user is None:

        session.clear()

        return redirect(
            url_for("main.login")
        )


    # --------------------------------------------------
    # POST
    # --------------------------------------------------

    if request.method == "POST":

        # --------------------------------------------------
        # BASIC INFORMATION
        # --------------------------------------------------

        name = request.form["name"]

        craft_type = request.form[
            "craft_type"
        ]

        location = request.form[
            "location"
        ]

        culture = request.form.get(
            "culture"
        )

        description = request.form.get(
            "description"
        )

        material = request.form.get(
            "material"
        )

        production_method = request.form.get(
            "production_method"
        )

        pattern = request.form.get(
            "pattern"
        )

        story = request.form.get(
            "story"
        )

        cultural_information = request.form.get(
            "cultural_information"
        )

        distinguished_features = request.form.get(
            "distinguished_features"
        )

        latitude = request.form.get(
            "latitude"
        )

        longitude = request.form.get(
            "longitude"
        )




        # =================================================
        # CONTROLLED VOCABULARY - ADD NEW
        # =================================================

        # --------------------------------------------------
        # CRAFT TYPE
        # --------------------------------------------------

        if craft_type == "__add_new__":

            new_name = request.form.get(
                "craft_type_new"
            )

            new_definition = request.form.get(
                "craft_type_definition"
            )

            if new_name:

                new_name = new_name.strip()

                existing = CraftType.query.filter_by(
                    name=new_name
                ).first()

                if existing is None:

                    new_item = CraftType(
                        name=new_name,
                        definition=new_definition
                    )

                    db.session.add(
                        new_item
                    )

                craft_type = new_name


        # --------------------------------------------------
        # MATERIAL
        # --------------------------------------------------

        if material == "__add_new__":

            new_name = request.form.get(
                "material_new"
            )

            new_definition = request.form.get(
                "material_definition"
            )

            if new_name:

                new_name = new_name.strip()

                existing = Material.query.filter_by(
                    name=new_name
                ).first()

                if existing is None:

                    new_item = Material(
                        name=new_name,
                        definition=new_definition
                    )

                    db.session.add(
                        new_item
                    )

                material = new_name


        # --------------------------------------------------
        # PATTERN
        # --------------------------------------------------

        if pattern == "__add_new__":

            new_name = request.form.get(
                "pattern_new"
            )

            new_definition = request.form.get(
                "pattern_definition"
            )

            if new_name:

                new_name = new_name.strip()

                existing = Pattern.query.filter_by(
                    name=new_name
                ).first()

                if existing is None:

                    new_item = Pattern(
                        name=new_name,
                        definition=new_definition
                    )

                    db.session.add(
                        new_item
                    )

                pattern = new_name


        # =================================================
        # CREATE CRAFT
        # =================================================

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
            latitude=(
                float(latitude)
                if latitude
                else None
            ),
            longitude=(
                float(longitude)
                if longitude
                else None
            ),
            user_id=user.id
        )

        db.session.add(
            new_craft
        )

        # ID needed for related objects
        db.session.flush()


        # =================================================
        # MULTIPLE CRAFT PARTS
        # =================================================

        part_names = request.form.getlist(
            "part_name"
        )

        part_descriptions = request.form.getlist(
            "part_description"
        )

        part_materials = request.form.getlist(
            "part_material"
        )

        part_techniques = request.form.getlist(
            "part_technique"
        )

        part_tools = request.form.getlist(
            "part_tool"
        )

        part_colors = request.form.getlist(
            "part_color"
        )

        part_patterns = request.form.getlist(
            "part_pattern"
        )


        for index, part_name in enumerate(
            part_names
        ):

            if not part_name.strip():
                continue

            craft_part = CraftPart(
                name=part_name.strip(),

                description=(
                    part_descriptions[index]
                    if index < len(
                        part_descriptions
                    )
                    else None
                ),

                material=(
                    part_materials[index]
                    if index < len(
                        part_materials
                    )
                    else None
                ),

                technique=(
                    part_techniques[index]
                    if index < len(
                        part_techniques
                    )
                    else None
                ),

                tool=(
                    part_tools[index]
                    if index < len(
                        part_tools
                    )
                    else None
                ),

                color=(
                    part_colors[index]
                    if index < len(
                        part_colors
                    )
                    else None
                ),

                pattern=(
                    part_patterns[index]
                    if index < len(
                        part_patterns
                    )
                    else None
                ),

                craft_id=new_craft.id
            )

            db.session.add(
                craft_part
            )


        # =================================================
        # TAGS
        # =================================================

        tags_input = request.form.get(
            "tags",
            ""
        )

        tag_names = [
            tag.strip().lower()
            for tag in tags_input.split(",")
            if tag.strip()
        ]


        for tag_name in tag_names:

            tag = Tag.query.filter_by(
                name=tag_name
            ).first()

            if tag is None:

                tag = Tag(
                    name=tag_name
                )

                db.session.add(
                    tag
                )

            new_craft.tags.append(
                tag
            )


        # =================================================
        # MEASUREMENTS
        # =================================================

        measurement_names = request.form.getlist(
            "measurement_name"
        )

        measurement_values = request.form.getlist(
            "measurement_value"
        )

        measurement_units = request.form.getlist(
            "measurement_unit"
        )


        for index, measurement_name in enumerate(
            measurement_names
        ):

            if not measurement_name.strip():
                continue

            if (
                index >= len(
                    measurement_values
                )
                or not measurement_values[index]
            ):
                continue

            measurement = Measurement(
                name=measurement_name.strip(),

                value=float(
                    measurement_values[index]
                ),

                unit=(
                    measurement_units[index]
                    if index < len(
                        measurement_units
                    )
                    else "cm"
                ),

                craft_id=new_craft.id
            )

            db.session.add(
                measurement
            )


        # =================================================
        # SAVE
        # =================================================

        db.session.commit()


        return redirect(
            url_for(
                "main.craft_detail",
                craft_id=new_craft.id
            )
        )


    # --------------------------------------------------
    # GET
    # --------------------------------------------------

    return render_template(
        "create_craft.html",

        craft_types=CraftType.query.order_by(
            CraftType.name
        ).all(),

        materials=Material.query.order_by(
            Material.name
        ).all(),

        techniques=Technique.query.order_by(
            Technique.name
        ).all(),

        tools=Tool.query.order_by(
            Tool.name
        ).all(),

        patterns=Pattern.query.order_by(
            Pattern.name
        ).all(),

        colors=Color.query.order_by(
            Color.name
        ).all()
    )
@bp.route("/craft/<int:craft_id>/edit", methods=["GET", "POST"])

@bp.route(
    "/craft/<int:craft_id>/edit",
    methods=["GET", "POST"]
)
def edit_craft(craft_id):

    # --------------------------------------------------
    # AUTHENTICATION
    # --------------------------------------------------

    user_id = session.get("user_id")

    if user_id is None:
        return redirect(
            url_for("main.login")
        )

    craft = db.session.get(
        Craft,
        craft_id
    )

    if craft is None:
        return "Craft not found.", 404

    if craft.user_id != user_id:
        return "You are not allowed to edit this craft.", 403


    # --------------------------------------------------
    # POST - SAVE CHANGES
    # --------------------------------------------------

    if request.method == "POST":

        craft.name = request.form["name"]
        craft.location = request.form["location"]

        craft.culture = request.form.get("culture")
        craft.description = request.form.get("description")
        craft.production_method = request.form.get(
            "production_method"
        )
        craft.story = request.form.get("story")
        craft.cultural_information = request.form.get(
            "cultural_information"
        )
        craft.distinguished_features = request.form.get(
            "distinguished_features"
        )


        # =================================================
        # LOCATION
        # =================================================

        latitude = request.form.get("latitude")
        longitude = request.form.get("longitude")

        craft.latitude = (
            float(latitude)
            if latitude
            else None
        )

        craft.longitude = (
            float(longitude)
            if longitude
            else None
        )


        # =================================================
        # CRAFT TYPE
        # =================================================

        craft_type = request.form.get(
            "craft_type"
        )

        if craft_type == "__add_new__":

            new_name = request.form.get(
                "craft_type_new"
            )

            new_definition = request.form.get(
                "craft_type_definition"
            )

            if new_name:

                new_name = new_name.strip()

                existing = CraftType.query.filter_by(
                    name=new_name
                ).first()

                if existing is None:

                    db.session.add(
                        CraftType(
                            name=new_name,
                            definition=new_definition
                        )
                    )

                craft_type = new_name

        craft.craft_type = craft_type


        # =================================================
        # MATERIAL
        # =================================================

        material = request.form.get(
            "material"
        )

        if material == "__add_new__":

            new_name = request.form.get(
                "material_new"
            )

            new_definition = request.form.get(
                "material_definition"
            )

            if new_name:

                new_name = new_name.strip()

                existing = Material.query.filter_by(
                    name=new_name
                ).first()

                if existing is None:

                    db.session.add(
                        Material(
                            name=new_name,
                            definition=new_definition
                        )
                    )

                material = new_name

        craft.material = material


        # =================================================
        # PATTERN
        # =================================================

        pattern = request.form.get(
            "pattern"
        )

        if pattern == "__add_new__":

            new_name = request.form.get(
                "pattern_new"
            )

            new_definition = request.form.get(
                "pattern_definition"
            )

            if new_name:

                new_name = new_name.strip()

                existing = Pattern.query.filter_by(
                    name=new_name
                ).first()

                if existing is None:

                    db.session.add(
                        Pattern(
                            name=new_name,
                            definition=new_definition
                        )
                    )

                pattern = new_name

        craft.pattern = pattern


        # =================================================
        # TAGS
        # =================================================

        tags_input = request.form.get(
            "tags",
            ""
        )

        craft.tags.clear()

        tag_names = [
            tag.strip().lower()
            for tag in tags_input.split(",")
            if tag.strip()
        ]

        for tag_name in tag_names:

            tag = Tag.query.filter_by(
                name=tag_name
            ).first()

            if tag is None:

                tag = Tag(
                    name=tag_name
                )

                db.session.add(
                    tag
                )

            craft.tags.append(
                tag
            )


        # =================================================
        # MEASUREMENTS
        # =================================================

        Measurement.query.filter_by(
            craft_id=craft.id
        ).delete()

        measurement_names = request.form.getlist(
            "measurement_name"
        )

        measurement_values = request.form.getlist(
            "measurement_value"
        )

        measurement_units = request.form.getlist(
            "measurement_unit"
        )

        for index, measurement_name in enumerate(
            measurement_names
        ):

            if not measurement_name.strip():
                continue

            if (
                index >= len(measurement_values)
                or not measurement_values[index]
            ):
                continue

            db.session.add(
                Measurement(
                    name=measurement_name.strip(),

                    value=float(
                        measurement_values[index]
                    ),

                    unit=(
                        measurement_units[index]
                        if index < len(
                            measurement_units
                        )
                        else "cm"
                    ),

                    craft_id=craft.id
                )
            )


        # =================================================
        # IMAGES
        # =================================================

        image_urls = request.form.getlist(
            "image_url"
        )

        for existing_image in list(
            craft.images
        ):

            db.session.delete(
                existing_image
            )


        for image_url in image_urls:

            image_url = image_url.strip()

            if not image_url:
                continue

            db.session.add(
                CraftImage(
                    image_path=image_url,
                    craft_id=craft.id
                )
            )


        # =================================================
        # SAVE
        # =================================================

        db.session.commit()

        return redirect(
            url_for(
                "main.craft_detail",
                craft_id=craft.id
            )
        )


    # --------------------------------------------------
    # GET
    # --------------------------------------------------

    return render_template(
        "edit_craft.html",

        craft=craft,

        craft_types=CraftType.query.order_by(
            CraftType.name
        ).all(),

        materials=Material.query.order_by(
            Material.name
        ).all(),

        techniques=Technique.query.order_by(
            Technique.name
        ).all(),

        tools=Tool.query.order_by(
            Tool.name
        ).all(),

        patterns=Pattern.query.order_by(
            Pattern.name
        ).all(),

        colors=Color.query.order_by(
            Color.name
        ).all()
    )
# =========================================================
# CRAFT LIST / BROWSE CRAFTS
# =========================================================

@bp.route("/crafts")
def crafts():

    search_query = request.args.get(
        "q",
        ""
    ).strip()

    query = Craft.query

    # Stores component-match information
    component_matches = {}

    if search_query:

        search_pattern = f"%{search_query}%"

        query = query.filter(

            db.or_(

                # -------------------------------------------
                # MAIN CRAFT FIELDS
                # -------------------------------------------

                Craft.name.ilike(search_pattern),

                Craft.craft_type.ilike(search_pattern),

                Craft.culture.ilike(search_pattern),

                Craft.location.ilike(search_pattern),

                Craft.material.ilike(search_pattern),

                Craft.pattern.ilike(search_pattern),

                Craft.production_method.ilike(
                    search_pattern
                ),

                Craft.description.ilike(
                    search_pattern
                ),

                # -------------------------------------------
                # TAGS
                # -------------------------------------------

                Craft.tags.any(
                    Tag.name.ilike(
                        search_pattern
                    )
                ),

                # -------------------------------------------
                # CRAFT COMPONENTS
                # -------------------------------------------

                Craft.parts.any(
                    db.or_(

                        CraftPart.name.ilike(
                            search_pattern
                        ),

                        CraftPart.description.ilike(
                            search_pattern
                        ),

                        CraftPart.material.ilike(
                            search_pattern
                        ),

                        CraftPart.technique.ilike(
                            search_pattern
                        ),

                        CraftPart.tool.ilike(
                            search_pattern
                        ),

                        CraftPart.color.ilike(
                            search_pattern
                        ),

                        CraftPart.pattern.ilike(
                            search_pattern
                        )

                    )
                )

            )

        )


    all_crafts = query.order_by(
        Craft.id.desc()
    ).all()


    # =====================================================
    # FIND WHERE COMPONENT MATCH OCCURRED
    # =====================================================

    if search_query:

        search_lower = search_query.lower()

        for craft in all_crafts:

            matches = []

            for part in craft.parts:

                matched_fields = []

                fields = {
                    "Name": part.name,
                    "Material": part.material,
                    "Technique": part.technique,
                    "Tool": part.tool,
                    "Color": part.color,
                    "Pattern": part.pattern
                }

                for field_name, field_value in fields.items():

                    if (
                        field_value
                        and search_lower
                        in field_value.lower()
                    ):

                        matched_fields.append(
                            f"{field_name}: {field_value}"
                        )


                if matched_fields:

                    matches.append({
                        "part_name": part.name,
                        "fields": matched_fields
                    })


            if matches:

                component_matches[
                    craft.id
                ] = matches


    return render_template(
        "crafts.html",
        crafts=all_crafts,
        search_query=search_query,
        component_matches=component_matches
    )

# =========================================================
# CRAFT DETAIL
# =========================================================

@bp.route(
    "/craft_detail/<int:craft_id>"
)
def craft_detail(craft_id):

    craft = db.session.get(
        Craft,
        craft_id
    )

    if craft is None:
        return "Craft not found.", 404


    craft_type_definitions = {
        item.name: item.definition
        for item in CraftType.query.all()
    }

    material_definitions = {
        item.name: item.definition
        for item in Material.query.all()
    }

    technique_definitions = {
        item.name: item.definition
        for item in Technique.query.all()
    }

    tool_definitions = {
        item.name: item.definition
        for item in Tool.query.all()
    }

    pattern_definitions = {
        item.name: item.definition
        for item in Pattern.query.all()
    }

    color_definitions = {
        item.name: item.definition
        for item in Color.query.all()
    }


    # --------------------------------------------------
    # FOLLOW CRAFT STATUS
    # --------------------------------------------------

    is_following_craft = False

    user_id = session.get(
        "user_id"
    )

    if user_id:

        current_user = db.session.get(
            User,
            user_id
        )

        if current_user:

            is_following_craft = (
                current_user.followed_crafts
                .filter(
                    Craft.id == craft.id
                )
                .first()
                is not None
            )

# --------------------------------------------------
# SIMILAR CRAFTS
# --------------------------------------------------

    craft_tag_ids = [
    tag.id
    for tag in craft.tags
]

    similar_query = (
    Craft.query.filter(
        Craft.id != craft.id
    )
)

    if craft_tag_ids:

        similar_query = (
        similar_query
        .filter(
            db.or_(
                Craft.craft_type == craft.craft_type,
                Craft.tags.any(
                    Tag.id.in_(
                        craft_tag_ids
                    )
                )
            )
        )
    )

    else:

        similar_query = similar_query.filter(
            Craft.craft_type == craft.craft_type
        )
    
    similar_crafts = (
        similar_query
        .order_by(Craft.id.desc())
    .limit(3)
    .all()
)

    return render_template(
        "craft_detail.html",
        craft=craft,
        craft_type_definitions=craft_type_definitions,
        material_definitions=material_definitions,
        technique_definitions=technique_definitions,
        tool_definitions=tool_definitions,
        pattern_definitions=pattern_definitions,
        color_definitions=color_definitions,
        is_following_craft=is_following_craft,
        similar_crafts=similar_crafts
    )

@bp.route("/craft/<int:craft_id>/delete", methods=["POST"])
def delete_craft(craft_id):
    user_id = session.get("user_id")

    if user_id is None:
        return redirect(url_for("main.login"))

    craft = db.session.get(Craft, craft_id)

    if craft is None:
        return "Craft not found.", 404

    # Only the contributor can delete the craft
    if craft.user_id != user_id:
        return "You are not allowed to delete this craft.", 403

    db.session.delete(craft)
    db.session.commit()

    return redirect(url_for("main.crafts"))

@bp.route(
    "/profile/<int:user_id>",
    methods=["GET", "POST"]
)
@bp.route(
    "/profile/<int:user_id>",
    methods=["GET", "POST"]
)
def user_profile(user_id):

    # --------------------------------------------------
    # PROFILE USER
    # --------------------------------------------------

    user = db.session.get(
        User,
        user_id
    )

    if user is None:
        return "User not found.", 404


    # --------------------------------------------------
    # CURRENT LOGGED-IN USER
    # --------------------------------------------------

    logged_in_user_id = session.get(
        "user_id"
    )

    current_user = None

    if logged_in_user_id:

        current_user = db.session.get(
            User,
            logged_in_user_id
        )


    # --------------------------------------------------
    # UPDATE OWN PROFILE
    # --------------------------------------------------

    if request.method == "POST":

        if current_user is None:

            return redirect(
                url_for("main.login")
            )

        if current_user.id != user.id:

            return (
                "You are not allowed to edit this profile.",
                403
            )

        user.about = request.form.get(
            "about"
        )

        db.session.commit()

        return redirect(
            url_for(
                "main.user_profile",
                user_id=user.id
            )
        )


    # --------------------------------------------------
    # USER CRAFTS
    # --------------------------------------------------

    user_crafts = (
        Craft.query
        .filter_by(
            user_id=user.id
        )
        .order_by(
            Craft.id.desc()
        )
        .all()
    )


    # --------------------------------------------------
    # FOLLOW STATUS
    # --------------------------------------------------

    is_following = False

    if (
        current_user
        and current_user.id != user.id
    ):

        is_following = (
            current_user.followed_users
            .filter(
                User.id == user.id
            )
            .first()
            is not None
        )


    # --------------------------------------------------
    # FOLLOWED USERS / THEIR CRAFTS / FOLLOWED CRAFTS
    # --------------------------------------------------

    followed_users = []
    followed_user_crafts = []
    followed_crafts = []


    # Only show these sections on the user's own profile
    if (
        current_user
        and current_user.id == user.id
    ):

        followed_users = (
            current_user.followed_users
            .order_by(
                User.email
            )
            .all()
        )


        followed_user_ids = [
            followed_user.id
            for followed_user in followed_users
        ]


        if followed_user_ids:

            followed_user_crafts = (
                Craft.query
                .filter(
                    Craft.user_id.in_(
                        followed_user_ids
                    )
                )
                .order_by(
                    Craft.id.desc()
                )
                .all()
            )


        followed_crafts = (
            current_user.followed_crafts
            .order_by(
                Craft.id.desc()
            )
            .all()
        )


    # --------------------------------------------------
    # RENDER
    # --------------------------------------------------

    return render_template(
        "user_profile.html",
        profile_user=user,
        crafts=user_crafts,
        current_user=current_user,
        is_following=is_following,
        followed_users=followed_users,
        followed_user_crafts=followed_user_crafts,
        followed_crafts=followed_crafts
    )

    # --------------------------------------------------
    # FOLLOW STATUS
    # --------------------------------------------------

    is_following = False

    if (
        current_user
        and current_user.id != user.id
    ):

        is_following = (
            current_user.followed_users
            .filter(
                User.id == user.id
            )
            .first()
            is not None
        )


    # --------------------------------------------------
    # PROFILE PAGE
    # --------------------------------------------------

    return render_template(
        "user_profile.html",
        profile_user=user,
        crafts=user_crafts,
        current_user=current_user,
        is_following=is_following,
        followed_users=followed_users,
        followed_user_crafts=followed_user_crafts,
        followed_crafts=followed_crafts
    )

@bp.route(
    "/profile/<int:user_id>/follow",
    methods=["POST"]
)
def follow_user(user_id):

    logged_in_user_id = session.get(
        "user_id"
    )

    if logged_in_user_id is None:
        return redirect(
            url_for("main.login")
        )

    current_user = db.session.get(
        User,
        logged_in_user_id
    )

    user_to_follow = db.session.get(
        User,
        user_id
    )

    if user_to_follow is None:
        return "User not found.", 404

    # User cannot follow themselves
    if current_user.id == user_to_follow.id:
        return redirect(
            url_for(
                "main.user_profile",
                user_id=user_id
            )
        )

    already_following = (
        current_user.followed_users
        .filter(
            User.id == user_to_follow.id
        )
        .first()
    )

    if already_following is None:

        current_user.followed_users.append(
            user_to_follow
        )

        db.session.commit()

    return redirect(
        url_for(
            "main.user_profile",
            user_id=user_id
        )
    )


@bp.route(
    "/profile/<int:user_id>/unfollow",
    methods=["POST"]
)
def unfollow_user(user_id):

    logged_in_user_id = session.get(
        "user_id"
    )

    if logged_in_user_id is None:
        return redirect(
            url_for("main.login")
        )

    current_user = db.session.get(
        User,
        logged_in_user_id
    )

    user_to_unfollow = db.session.get(
        User,
        user_id
    )

    if user_to_unfollow is None:
        return "User not found.", 404

    following = (
        current_user.followed_users
        .filter(
            User.id == user_to_unfollow.id
        )
        .first()
    )

    if following is not None:

        current_user.followed_users.remove(
            user_to_unfollow
        )

        db.session.commit()

    return redirect(
        url_for(
            "main.user_profile",
            user_id=user_id
        )
    )

@bp.route(
    "/craft/<int:craft_id>/follow",
    methods=["POST"]
)
def follow_craft(craft_id):

    user_id = session.get("user_id")

    if user_id is None:
        return redirect(
            url_for("main.login")
        )

    current_user = db.session.get(
        User,
        user_id
    )

    craft = db.session.get(
        Craft,
        craft_id
    )

    if craft is None:
        return "Craft not found.", 404

    already_following = (
        current_user.followed_crafts
        .filter(
            Craft.id == craft.id
        )
        .first()
    )

    if already_following is None:

        current_user.followed_crafts.append(
            craft
        )

        db.session.commit()

    return redirect(
        url_for(
            "main.craft_detail",
            craft_id=craft.id
        )
    )


@bp.route(
    "/craft/<int:craft_id>/unfollow",
    methods=["POST"]
)
def unfollow_craft(craft_id):

    user_id = session.get("user_id")

    if user_id is None:
        return redirect(
            url_for("main.login")
        )

    current_user = db.session.get(
        User,
        user_id
    )

    craft = db.session.get(
        Craft,
        craft_id
    )

    if craft is None:
        return "Craft not found.", 404

    followed_craft = (
        current_user.followed_crafts
        .filter(
            Craft.id == craft.id
        )
        .first()
    )

    if followed_craft is not None:

        current_user.followed_crafts.remove(
            craft
        )

        db.session.commit()

    return redirect(
        url_for(
            "main.craft_detail",
            craft_id=craft.id
        )
    )