from datetime import datetime
from app.database.db import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    email = db.Column(db.String(120), unique=True, nullable=False)

    withdrawable_balance = db.Column(
        db.Float,
        default=0
    )

    last_withdrawal = db.Column(
        db.DateTime,
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    sales = db.relationship(
        "Sale",
        back_populates="user",
        lazy=True
    )

    payouts = db.relationship(
        "Payout",
        back_populates="user",
        lazy=True
    )

    withdrawals = db.relationship(
        "Withdrawal",
        back_populates="user",
        lazy=True
    )

    def __repr__(self):
        return f"<User {self.name}>"