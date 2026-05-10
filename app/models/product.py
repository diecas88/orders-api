from app.extensions import db
from datetime import datetime, timezone

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product = db.Column(db.String(120), nullable=False)
    price = db.Column(db.Numeric(12,2), default=0, nullable=False)
    category = db.Column(db.String(120), unique=True, nullable=False)
    subcategory = db.Column(db.String(120), nullable=False)
    producer = db.Column(db.String(120), nullable=True)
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