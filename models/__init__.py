from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .message import Message
from .product import Product
from .user import User
from .cart_item import CartItem
