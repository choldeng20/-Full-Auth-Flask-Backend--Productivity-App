from faker import Faker

from app import create_app
from models import db, Note, User


def seed_database():
    """Clear existing data and seed sample users with notes."""
    app = create_app()
    fake = Faker()

    with app.app_context():
        db.drop_all()
        db.create_all()

        users = []
        demo_users = [
            {"username": "demo", "email": "demo@example.com", "password": "password"},
            {"username": "joy", "email": "joy@example.com", "password": "password"},
            {"username": "zane", "email": "zane@example.com", "password": "password"},
        ]

        for user_data in demo_users:
            user = User(
                username=user_data["username"],
                email=user_data["email"],
            )
            user.password = user_data["password"]
            users.append(user)
            db.session.add(user)

        db.session.commit()

        for user in users:
            for _ in range(6):
                note = Note(
                    title=fake.sentence(nb_words=6),
                    content=fake.paragraph(nb_sentences=3),
                    mood=fake.word(),
                    user_id=user.id,
                )
                db.session.add(note)

        db.session.commit()
        print("Database seeded with demo users and notes.")


if __name__ == "__main__":
    seed_database()
