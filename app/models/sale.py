from datetime import datetime
from enum import Enum

from app.database.db import db


class SaleStatus(Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


class Sale(db.Model):
    __tablename__ = "sales"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    brand = db.Column(
        db.String(100),
        nullable=False
    )

    earning = db.Column(
        db.Float,
        nullable=False
    )

    status = db.Column(
        db.Enum(SaleStatus),
        default=SaleStatus.PENDING
    )

    advance_paid = db.Column(
        db.Boolean,
        default=False
    )

    advance_amount = db.Column(
        db.Float,
        default=0
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    user = db.relationship(
        "User",
        back_populates="sales"
    )

    payouts = db.relationship(
        "Payout",
        back_populates="sale",
        lazy=True
    )

    def __repr__(self):
        return f"<Sale {self.id}>"