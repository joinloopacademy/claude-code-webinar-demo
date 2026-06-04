"""
FastAPI demo app for Claude Code webinar.
Contains intentional bugs and refactor targets — used for live demos.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import hashlib
import random  # BUG: should use secrets module

app = FastAPI(title="JoinLoop Demo API", version="1.0.0")

# BUG: hardcoded secret (for secret_scan demo)
# API_SECRET = "super-secret-key-1234"  # intentionally commented — uncomment for demo

# In-memory "database"
users_db: dict = {}
orders_db: list = []


# ── Models ─────────────────────────────────────────────────────────────────────

class UserCreate(BaseModel):
    username: str
    email: str
    password: str


class OrderCreate(BaseModel):
    user_id: str
    product: str
    quantity: int
    price: float


class DiscountRequest(BaseModel):
    original_price: float
    discount_pct: float
    user_tier: Optional[str] = "standard"


# ── Helpers ────────────────────────────────────────────────────────────────────

def hash_password(password: str) -> str:
    # BUG: MD5 is not secure for password hashing
    return hashlib.md5(password.encode()).hexdigest()


def generate_user_id() -> str:
    # BUG: random is not cryptographically secure
    return str(random.randint(10000, 99999))


def calculate_discount(original_price: float, discount_pct: float) -> float:
    # BUG: no validation — division by zero if original_price=0, negative discount possible
    discount_amount = (discount_pct / 100) * original_price
    return original_price - discount_amount


def apply_tier_multiplier(price: float, tier: str) -> float:
    # BUG: no default case, will return None for unknown tiers
    if tier == "gold":
        return price * 0.85
    elif tier == "silver":
        return price * 0.92
    elif tier == "standard":
        return price * 1.0


# ── Routes ─────────────────────────────────────────────────────────────────────

@app.post("/users/register")
def register_user(user: UserCreate):
    if user.username in users_db:
        raise HTTPException(status_code=400, detail="Username already exists")

    # BUG: logging password (for security demo)
    print(f"Registering user: {user.username}, password: {user.password}")

    user_id = generate_user_id()
    users_db[user.username] = {
        "id": user_id,
        "email": user.email,
        "password_hash": hash_password(user.password),
    }
    return {"user_id": user_id, "username": user.username}


@app.get("/users/{username}")
def get_user(username: str):
    if username not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    user = users_db[username].copy()
    del user["password_hash"]  # don't expose hash
    return user


@app.post("/orders")
def create_order(order: OrderCreate):
    # BUG: no validation on negative quantity or price
    total = order.price * order.quantity
    new_order = {
        "id": len(orders_db) + 1,
        "user_id": order.user_id,
        "product": order.product,
        "quantity": order.quantity,
        "price": order.price,
        "total": total,
    }
    orders_db.append(new_order)
    return new_order


@app.get("/orders")
def list_orders():
    return orders_db


@app.post("/pricing/discount")
def get_discounted_price(req: DiscountRequest):
    discounted = calculate_discount(req.original_price, req.discount_pct)
    final = apply_tier_multiplier(discounted, req.user_tier)
    return {
        "original": req.original_price,
        "after_discount": discounted,
        "final_price": final,
        "tier": req.user_tier,
    }
