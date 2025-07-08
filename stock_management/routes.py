from flask import Blueprint, render_template, request, redirect, url_for, flash
from admin.models import Product
from db import db


stock_bp = Blueprint('stock', __name__, template_folder='templates', static_folder='static', static_url_path='/')
@stock_bp.route('/admin/update-stock', methods=['GET', 'POST'])
def update_stock():
    products = Product.query.all()
    if request.method == 'POST':
        for product in products:
            new_stock = request.form.get(f'stock_{product.id}')
            if new_stock:
                product.stock = int(new_stock)
        db.session.commit()
        return redirect(url_for('stock.update_stock'))
    return render_template('update_stock.html', products=products)