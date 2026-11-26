
from werkzeug.security import generate_password_hash
from app.repositories.user_repository import UserRepository


class UserService:

    @staticmethod
    def create_user(data):

        email = data.get("email")
        password = data.get("password")

        # Validasi email
        if not email:
            raise ValueError("Email wajib diisi")

        # Validasi password
        if not password:
            raise ValueError("Password wajib diisi")

        if len(password) < 8:
            raise ValueError(
                "Password minimal 8 karakter"
            )

        # Cek email duplikat
        existing_user = UserRepository.find_by_email(email)

        if existing_user:
            raise ValueError("Email sudah terdaftar")

        # Hash password
        hashed_password = generate_password_hash(password)

        user_data = {
            "email": email,
            "password": hashed_password
        }

        # Simpan ke database
        return UserRepository.create(user_data)
