from flask import Blueprint, request, jsonify
from schemas.product_schema import ProductInput, ProductOutput
from models.product import db, Product


product_bp = Blueprint("product", __name__)


@product_bp.route("/product/create", methods=["POST"])
def create_product():
    try: 
        data = ProductInput(**request.get_json())
    except Exception as e:
        return jsonify({"error": e.errors()}), 400
    
    product = Product(
        name=data.name,
        price=data.price,
        description=data.description
    )

    db.session.add(product)
    db.session.commit()

    return jsonify({"data": ProductOutput.model_validate(product).model_dump()}), 201


@product_bp.route("/products", methods=["GET"])
def get_products():
    products = Product.query.all()
    products_out = [ProductOutput.model_validate(p).model_dump() for p in products]
    return jsonify({"data": products_out})