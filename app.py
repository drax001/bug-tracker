import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# Global extensions
db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')

    # Init extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'  # redirect here when not logged in

    # ✅ Register the user loader *after* init_app
    @login_manager.user_loader
    def load_user(user_id):
        # Local import to avoid circular imports
        from models.models import User
        try:
            return User.query.get(int(user_id))
        except Exception:
            return None

    # Blueprints
    from routes.auth_routes import auth_bp
    from routes.bug_routes import bug_bp
    from routes.dashboard_routes import dashboard_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(bug_bp)
    app.register_blueprint(dashboard_bp)

    # Ensure DB exists and tables are created
    with app.app_context():
        # Import models so SQLAlchemy sees them
        from models.models import User, Bug  # noqa: F401
        db.create_all()

    return app

if __name__ == "__main__":
    # Make sure the SQLite folder exists
    os.makedirs('instance', exist_ok=True)
    app = create_app()
    app.run(debug=True)
