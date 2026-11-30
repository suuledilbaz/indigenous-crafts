from flask import Flask, app
from storage.models import db


def create_app():
    app = Flask(__name__)

    app.config.from_object("config")

    db.init_app(app)

    from routes import bp
    app.register_blueprint(bp)

    from api_routes import api_bp
    app.register_blueprint(api_bp)

    with app.app_context():
        db.create_all()

    return app


app = create_app()