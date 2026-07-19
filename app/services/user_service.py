from app.models.user import User
from app.repositories.user_repository import UserRepository


class UserService:

    @staticmethod
    def create_user(name, email):

        existing_user = UserRepository.get_by_email(email)

        if existing_user:
            raise Exception("Email already exists.")

        user = User(
            name=name,
            email=email
        )

        return UserRepository.create(user)

    @staticmethod
    def get_user(user_id):

        return UserRepository.get_by_id(user_id)

    @staticmethod
    def get_all_users():

        return UserRepository.get_all()