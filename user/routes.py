from flask import Blueprint, render_template
from admin.models import Product
from db import db
from Update_Menus.models import SiteSettings, MainMenu,SubMenu
 

user_bp = Blueprint('user', __name__, template_folder='templates',static_folder='static',static_url_path='/')




@user_bp.route('/')
def user_home():
    Products = Product.query.all()
    settings = SiteSettings.query.first()
    menus = MainMenu.query.all()
    submenu= SubMenu.query.all()
    submenu= SubMenu.query.all()
    return render_template('user.html',products=Products,settings=settings,menus=menus,submenu=submenu,)

# @user_bp.route('/')
# def user_update():
#     return render_template('user.html', )




