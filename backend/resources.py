from flask import request
from flask_restful import Resource, abort
from flask_jwt_extended import create_access_token, get_jwt_identity, jwt_required
from marshmallow import ValidationError

from models import db, Note, User
from schemas import NoteSchema, UserSchema

user_schema = UserSchema()
note_schema = NoteSchema()


def get_current_user():
    """Return the authenticated user from the current JWT identity."""
    user_id = get_jwt_identity()
    try:
        user_id = int(user_id)
    except (TypeError, ValueError):
        abort(401, message="Invalid user identity token")
    user = User.query.get(user_id)
    if user is None:
        abort(401, message="User not found")
    return user


class RegisterResource(Resource):
    """Register a new user and issue a JWT token."""

    def post(self):
        request_data = request.get_json() or {}
        if not request_data:
            abort(400, message="JSON body is required")

        try:
            user_schema.load(request_data)
        except ValidationError as error:
            abort(400, message=error.messages)

        if User.query.filter_by(username=request_data.get("username")).first():
            abort(400, message="Username already exists")
        if User.query.filter_by(email=request_data.get("email")).first():
            abort(400, message="Email already exists")

        user = User(
            username=request_data["username"],
            email=request_data["email"],
        )
        user.password = request_data["password"]

        db.session.add(user)
        db.session.commit()

        access_token = create_access_token(identity=str(user.id))
        return {"user": user.to_dict(), "access_token": access_token}, 201


class LoginResource(Resource):
    """Authenticate an existing user and issue a JWT token."""

    def post(self):
        request_data = request.get_json() or {}
        username = request_data.get("username")
        password = request_data.get("password")

        if not username or not password:
            abort(400, message="Username and password are required")

        user = User.query.filter_by(username=username).first()
        if not user or not user.check_password(password):
            abort(401, message="Invalid username or password")

        return {
            "user": user.to_dict(),
            "access_token": create_access_token(identity=str(user.id)),
        }, 200


class MeResource(Resource):
    """Return the authenticated user's profile."""

    @jwt_required()
    def get(self):
        user = get_current_user()
        return {"user": user.to_dict()}, 200


class NoteListResource(Resource):
    """List and create notes for the authenticated user."""

    @jwt_required()
    def get(self):
        user = get_current_user()
        page = request.args.get("page", 1, type=int)
        per_page = request.args.get("per_page", 10, type=int)
        per_page = min(max(per_page, 1), 50)

        pagination = user.notes.order_by(Note.created_at.desc()).paginate(
            page=page,
            per_page=per_page,
            error_out=False,
        )

        notes = [note.to_dict() for note in pagination.items]
        return {
            "notes": notes,
            "meta": {
                "page": page,
                "per_page": per_page,
                "total": pagination.total,
                "pages": pagination.pages,
            },
        }, 200

    @jwt_required()
    def post(self):
        user = get_current_user()
        request_data = request.get_json() or {}

        try:
            note_schema.load(request_data)
        except ValidationError as error:
            abort(400, message=error.messages)

        note = Note(
            title=request_data["title"],
            content=request_data["content"],
            mood=request_data.get("mood"),
            user_id=user.id,
        )
        db.session.add(note)
        db.session.commit()
        return {"note": note.to_dict()}, 201


class NoteResource(Resource):
    """Retrieve, update, or delete a single note owned by the authenticated user."""

    def get_note_for_user(self, note_id, user_id):
        note = Note.query.get(note_id)
        if note is None:
            abort(404, message="Note not found")
        if note.user_id != user_id:
            abort(403, message="Not authorized to access this note")
        return note

    @jwt_required()
    def patch(self, note_id):
        user = get_current_user()
        note = self.get_note_for_user(note_id, user.id)
        request_data = request.get_json() or {}

        if not request_data:
            abort(400, message="JSON body is required")

        if "title" in request_data:
            note.title = request_data["title"]
        if "content" in request_data:
            note.content = request_data["content"]
        if "mood" in request_data:
            note.mood = request_data.get("mood")

        try:
            note_schema.load({
                "title": note.title,
                "content": note.content,
                "mood": note.mood,
            })
        except ValidationError as error:
            abort(400, message=error.messages)

        db.session.commit()
        return {"note": note.to_dict()}, 200

    @jwt_required()
    def delete(self, note_id):
        user = get_current_user()
        note = self.get_note_for_user(note_id, user.id)

        db.session.delete(note)
        db.session.commit()
        return {"message": "Note deleted successfully"}, 200
