from flask import Flask, render_template, send_from_directory
from flask_migrate import Migrate
from db import db
import os

# Create the application
app = Flask(__name__)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SECRET_KEY'] = 'secretkey'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = os.path.join('static', 'uploads')  # Relative to project root

# Initialize extensions
db.init_app(app)
migrate = Migrate(app, db)

# Create upload directory if it doesn't exist
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

# Import models (after db initialization)
from Update_Menus.models import SiteSettings, MainMenu, SubMenu
from review.models import Review

# Route to serve uploaded files
@app.route('/static/uploads/<path:filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.context_processor
def inject_settings():
    return {'settings': SiteSettings.query.first()}

# Import and register blueprints
from admin.routes import admin_bp
from user.routes import user_bp
from order.routes import order_bp
from cart.routes import cart_bp
from auth.routes import auth_bp
from review.routes import review_bp
from Update_Menus.routes import update_bp
from stock_management.routes import stock_bp

# Register blueprints
app.register_blueprint(admin_bp, url_prefix='/admin')
app.register_blueprint(user_bp, url_prefix='/user')
app.register_blueprint(cart_bp, url_prefix='/cart')
app.register_blueprint(order_bp, url_prefix='/order')
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(review_bp, url_prefix='/review')
app.register_blueprint(update_bp, url_prefix='/Update_Menus')
app.register_blueprint(stock_bp, url_prefix='/stock')

if __name__ == '__main__':
    with app.app_context():
        db.create_all() 
    app.run(debug=True)



