
from flask import request, jsonify
from app.services.user_service import UserService


class UserController:

    @staticmethod
    def create_user():

        try:
            # Mengambil JSON dari request
            data = request.get_json()

            if not data:
                return jsonify({
                    "message": "Request body tidak boleh kosong"
                }), 400

            # Memanggil service
            user = UserService.create_user(data)

            # Mengembalikan response
            return jsonify({
                "message": "User berhasil dibuat",
                "data": {
                    "id": str(user.id),
                    "email": user.email,
                    "created_at": user.created_at.isoformat()
                }
            }), 201

        except ValueError as error:
            return jsonify({
                "message": str(error)
            }), 400

        except Exception:
            return jsonify({
                "message": "Terjadi kesalahan pada server"
            }), 500
