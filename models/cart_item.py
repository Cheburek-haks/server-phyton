# models/cart_item.py
from . import db
from models.product import Product
from models.user import User

class CartItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    quantity = db.Column(db.Integer, default=1, nullable=False)

    # Связи
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey("product.id"), nullable=False)

    user = db.relationship("User", back_populates="cart_items")
    product = db.relationship("Product")
