from app.extensions import db
from datetime import datetime, timezone

class Customer(db.Model):
    __tablename__ = "customer"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    lastname = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    gender = db.Column(db.String(1), nullable=False)
    city = db.Column(db.String(40), nullable=True)
    country = db.Column(db.String(40), default="Colombia")
    address = db.Column(db.String(150), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    creation_date = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
    updated_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc)
    )

    orders = db.relationship("Order", backref="user", lazy=True)