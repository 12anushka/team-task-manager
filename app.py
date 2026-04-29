from flask import Flask
from flask_cors import CORS
from extensions import db
import os

def create_app():
    app = Flask(__name__)

    # ✅ Use environment variable (Railway compatible)
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
        "DATABASE_URL", "sqlite:///database.db"
    )
    app.config['SECRET_KEY'] = os.getenv("SECRET_KEY", "secret")

    db.init_app(app)
    CORS(app)

    from auth import auth_bp
    from routes import main_bp

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(main_bp, url_prefix="/api")

    with app.app_context():
        from models import User, Project, Task
        db.create_all()

    return app

app = create_app()
@app.route("/")
def home():
    return "<h2>Team Task Manager API is Running 🚀</h2>"
# ✅ For Railway / production
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
