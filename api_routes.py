from flask import Blueprint, session
from flask_restx import Api, Resource, fields

from storage.models import (
    db,
    Craft,
    User
)


api_bp = Blueprint(
    "api",
    __name__,
    url_prefix="/api"
)


api = Api(
    api_bp,
    version="1.0",
    title="Indigenous Crafts API",
    description="REST API for the Indigenous Crafts application",
    doc="/docs/"
)


craft_namespace = api.namespace(
    "crafts",
    description="Craft operations"
)


craft_input_model = api.model(
    "CraftInput",
    {
        "name": fields.String(
            required=True,
            example="Traditional Willow Basket"
        ),
        "craft_type": fields.String(
            required=True,
            example="Basketry"
        ),
        "location": fields.String(
            required=True,
            example="Connemara, Ireland"
        ),
        "culture": fields.String(
            example="Irish Rural Craft Tradition"
        ),
        "description": fields.String(
            example="A traditional handwoven willow basket."
        ),
        "material": fields.String(
            example="Willow"
        ),
        "production_method": fields.String(
            example="Hand weaving"
        ),
        "pattern": fields.String(
            example="Woven lattice"
        ),
        "story": fields.String(
            example="Traditionally used in rural communities."
        ),
        "cultural_information": fields.String(
            example="Associated with traditional rural basket making."
        ),
        "distinguished_features": fields.String(
            example="Strong woven construction and curved handle."
        ),
        "latitude": fields.Float(
            example=53.46
        ),
        "longitude": fields.Float(
            example=-9.80
        )
    }
)


def craft_to_dict(craft):
    return {
        "id": craft.id,
        "name": craft.name,
        "craft_type": craft.craft_type,
        "location": craft.location,
        "culture": craft.culture,
        "description": craft.description,
        "material": craft.material,
        "production_method": craft.production_method,
        "pattern": craft.pattern,
        "story": craft.story,
        "cultural_information": craft.cultural_information,
        "distinguished_features": craft.distinguished_features,
        "latitude": craft.latitude,
        "longitude": craft.longitude,
        "tags": [
            tag.name
            for tag in craft.tags
        ],
        "measurements": [
            {
                "name": measurement.name,
                "value": measurement.value,
                "unit": measurement.unit
            }
            for measurement in craft.measurements
        ]
    }


@craft_namespace.route("")
class CraftListResource(Resource):

    @craft_namespace.doc(
        description="Return all crafts."
    )
    def get(self):

        crafts = Craft.query.all()

        return [
            craft_to_dict(craft)
            for craft in crafts
        ], 200


    @craft_namespace.expect(
        craft_input_model,
        validate=True
    )
    @craft_namespace.doc(
        description="Create a new craft. Login is required."
    )
    def post(self):

        user_id = session.get(
            "user_id"
        )

        if user_id is None:
            return {
                "message": "Authentication required."
            }, 401

        user = db.session.get(
            User,
            user_id
        )

        if user is None:
            session.clear()

            return {
                "message": "Invalid user session."
            }, 401

        data = api.payload

        new_craft = Craft(
            name=data["name"],
            craft_type=data["craft_type"],
            location=data["location"],
            culture=data.get("culture"),
            description=data.get("description"),
            material=data.get("material"),
            production_method=data.get(
                "production_method"
            ),
            pattern=data.get("pattern"),
            story=data.get("story"),
            cultural_information=data.get(
                "cultural_information"
            ),
            distinguished_features=data.get(
                "distinguished_features"
            ),
            latitude=data.get("latitude"),
            longitude=data.get("longitude"),
            user_id=user.id
        )

        db.session.add(
            new_craft
        )

        db.session.commit()

        return craft_to_dict(
            new_craft
        ), 201


@craft_namespace.route(
    "/<int:craft_id>"
)
class CraftResource(Resource):

    @craft_namespace.doc(
        description="Return one craft by ID."
    )
    def get(
        self,
        craft_id
    ):

        craft = db.session.get(
            Craft,
            craft_id
        )

        if craft is None:
            return {
                "message": "Craft not found."
            }, 404

        return craft_to_dict(
            craft
        ), 200