from flask import Blueprint, request, jsonify
from models.message import db, Message
from pydantic import ValidationError
from schemas.message_schema import MessageInput

echo_bp = Blueprint("echo", __name__)


@echo_bp.route("/echo", methods = ["POST"])
def echo():

    try: 
        data = MessageInput(**request.json)
    except ValidationError as e:
        return jsonify({"error": e.errors()}), 400
    
    msg_text = data.message
    msg = Message(text=msg_text)
    db.session.add(msg)
    db.session.commit()

    return jsonify({"result": "success"})


@echo_bp.route("/history", methods=["GET"])
def history():
    msgs = Message.query.order_by(Message.id.desc()).limit(10).all()
    messages = [{"id": m.id, "text": m.text} for m in reversed(msgs)]
    return jsonify({"data": messages})

