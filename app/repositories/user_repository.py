
from app.extensions import db
from app.models.user import User


class UserRepository:

    @staticmethod
    def create(user_data):
        user = User(
            email=user_data["email"],
            password=user_data["password"]
        )

        db.session.add(user)
        db.session.commit()

        return user

    @staticmethod
    def find_by_email(email):
        return User.query.filter_by(
            email=email
        ).first()
