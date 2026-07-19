from datetime import datetime
from enum import Enum

from app.database.db import db


class WithdrawalStatus(Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"


class Withdrawal(db.Model):
    __tablename__ = "withdrawals"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id")
    )

    amount = db.Column(
        db.Float,
        nullable=False
    )

    status = db.Column(
        db.Enum(WithdrawalStatus),
        default=WithdrawalStatus.PENDING
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    user = db.relationship(
        "User",
        back_populates="withdrawals"
    )

    def __repr__(self):
        return f"<Withdrawal {self.id}>"