from datetime import datetime
from enum import Enum

from app.database.db import db


class PayoutType(Enum):
    ADVANCE = "advance"
    FINAL = "final"


class PayoutStatus(Enum):
    PENDING = "pending"
    SUCCESS = "success"
    FAILED = "failed"


class Payout(db.Model):
    __tablename__ = "payouts"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id")
    )

    sale_id = db.Column(
        db.Integer,
        db.ForeignKey("sales.id")
    )

    amount = db.Column(
        db.Float,
        nullable=False
    )

    payout_type = db.Column(
        db.Enum(PayoutType)
    )

    status = db.Column(
        db.Enum(PayoutStatus),
        default=PayoutStatus.PENDING
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    user = db.relationship(
        "User",
        back_populates="payouts"
    )

    sale = db.relationship(
        "Sale",
        back_populates="payouts"
    )

    def __repr__(self):
        return f"<Payout {self.id}>"