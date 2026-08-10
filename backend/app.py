from flask import Flask, jsonify
from flask_restful import Api
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from flask_cors import CORS

from config import Config
from models import db, bcrypt
from resources import (
    LoginResource,
    MeResource,
    NoteListResource,
    NoteResource,
    RegisterResource,
)


def create_app():
    """Construct the Flask application and register resources."""
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app, resources={r"/*": {"origins": "*"}})

    db.init_app(app)
    bcrypt.init_app(app)
    Migrate(app, db)
    JWTManager(app)

    api = Api(app)
    api.add_resource(RegisterResource, "/register")
    api.add_resource(LoginResource, "/login")
    api.add_resource(MeResource, "/me")
    api.add_resource(NoteListResource, "/notes")
    api.add_resource(NoteResource, "/notes/<int:note_id>")

    @app.route("/")
    def health_check():
        return jsonify({"message": "Productivity Tracker API is running"})

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
