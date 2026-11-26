
from app import create_app
from app.extensions import db
from app.models.user import User
from sqlalchemy import text

app = create_app()

if __name__ == "__main__":
    with app.app_context():
        db.session.execute(text("SELECT 1"))
        print("Koneksi PostgreSQL berhasil!")

        total_user = db.session.query(User).count()
        print(f"Jumlah user saat ini: {total_user}")

    app.run(debug=True)
