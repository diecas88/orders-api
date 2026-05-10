from app.extensions import db
from datetime import datetime, timezone

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer = db.Column(db.Integer, db.ForeignKey("customer.id"), nullable=False)
    sales_rep = db.Column(db.Integer, db.ForeignKey("sales_rep.id"), nullable=False)
    status = db.Column(db.Integer, nullable=False, default=1)
    order_date = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
    ship_date = db.Column(
        db.DateTime(timezone=True),
        nullable=True
    )
    delivery_date = db.Column(
        db.DateTime(timezone=True),
        nullable=True
    )