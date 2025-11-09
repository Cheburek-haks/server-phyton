from flask import Flask
from models import db
from config import Config
from routes import echo_bp, home_bp, product_bp, user_bp


app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    db.create_all()

app.register_blueprint(home_bp)
app.register_blueprint(echo_bp)
app.register_blueprint(product_bp)
app.register_blueprint(user_bp)

HOST = "127.0.0.1" 
PORT = 8080

if __name__ == "__main__":
    app.run(host=HOST, port=PORT, debug=True)
