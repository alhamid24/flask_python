
from app.extensions import db
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func


class User(db.Model):
    __tablename__ = "users"
    __table_args__ = {"schema": "user_flask"}

    id = db.Column(
        UUID(as_uuid=True),
        primary_key=True,
        server_default=func.gen_random_uuid()
    )

    email = db.Column(
        db.String(255),
        nullable=False,
        unique=True
    )

    password = db.Column(
        db.String(255),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )

    created_by = db.Column(UUID(as_uuid=True), nullable=True)

    updated_at = db.Column(
        db.DateTime(timezone=True),
        nullable=True
    )

    updated_by = db.Column(UUID(as_uuid=True), nullable=True)

    deleted_at = db.Column(
        db.DateTime(timezone=True),
        nullable=True
    )

    deleted_by = db.Column(UUID(as_uuid=True), nullable=True)
