from flask import Flask, redirect, url_for
from config import Config
from models import db
from models.user import User
from routes.auth import auth_bp
from routes.banking import banking_bp
from routes.admin import admin_bp
import os

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    db.init_app(app)
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(banking_bp)
    app.register_blueprint(admin_bp)

    with app.app_context():
        db.create_all()
        # Create default admin if not exists
        admin_user = User.query.filter_by(username=app.config['ADMIN_USERNAME']).first()
        if not admin_user:
            admin = User(
                username=app.config['ADMIN_USERNAME'], 
                is_admin=True
            )
            admin.set_pin(app.config['ADMIN_PIN'])
            db.session.add(admin)
            db.session.commit()
            print("Admin user created.")

    @app.route('/')
    def index():
        return redirect(url_for('auth_bp.login'))

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)