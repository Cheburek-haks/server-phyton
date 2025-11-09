from flask import Blueprint, request, jsonify
from models import db, User, CartItem, Product
from schemas.user_schema import UserInput, UserOutput

user_bp = Blueprint("user", __name__)

# Создать пользователя
@user_bp.route("/users", methods=["POST"])
def create_user():
    try:
        data = UserInput.model_validate(request.get_json())
    except Exception as e:
        return jsonify({"error": str(e)}), 400

    user = User(username=data.username, email=data.email)
    db.session.add(user)
    db.session.commit()

    return jsonify({"data": UserOutput.model_validate(user).model_dump()}), 201


@user_bp.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id: int):
    user = User.query.get_or_404(user_id)  

    user_data = UserOutput.model_validate(user).model_dump()
    
    return jsonify({"data": user_data}), 200

@user_bp.route("/users", methods=["GET"])
def get_users():

    users= User.query.all()  
    users_out = [UserOutput.model_validate(p).model_dump() for p in users]

    return jsonify({"data": users_out}), 200

# Добавить продукт в корзину
@user_bp.route("/users/<int:user_id>/cart", methods=["POST"])
def add_to_cart(user_id):
    user = User.query.get_or_404(user_id)
    req = request.get_json()
    product_id = req.get("product_id")
    quantity = req.get("quantity", 1)

    product = Product.query.get_or_404(product_id)

    # Проверяем, есть ли уже этот товар в корзине
    cart_item = CartItem.query.filter_by(user_id=user.id, product_id=product.id).first()
    if cart_item:
        cart_item.quantity += quantity
    else:
        cart_item = CartItem(user=user, product=product, quantity=quantity)
        db.session.add(cart_item)

    db.session.commit()
    return jsonify({"message": f"{quantity} x {product.name} добавлено в корзину"}), 201
