from flask import Blueprint, render_template, session, redirect, url_for, flash,request
from admin.models import Product
from db import db

cart_bp = Blueprint('cart', __name__, template_folder='templates')

# 🛒 Update Cart Quantity
@cart_bp.route('/edit_cart_item', methods=['POST'])
def edit_cart_item():
    product_name = request.form.get('product_name')
    quantity = request.form.get('quantity')

    if not product_name or not quantity:
        return redirect(url_for('cart.view_cart'))

    try:
        quantity = int(quantity)
    except ValueError:
        return redirect(url_for('cart.view_cart'))

    if 'cart' in session:
        for item in session['cart']:
            if item['product_name'] == product_name:
                item['quantity'] = quantity
                session.modified = True
                break

    return redirect(url_for('cart.view_cart'))


# 🗑️ Delete Item from Cart
@cart_bp.route('/delete_cart_item', methods=['POST'])
def delete_cart_item():
    product_name = request.form.get('product_name')

    if not product_name:
        return redirect(url_for('cart.view_cart'))

    if 'cart' in session:
        session['cart'] = [item for item in session['cart'] if item['product_name'] != product_name]
        session.modified = True

    return redirect(url_for('cart.view_cart'))

@cart_bp.route('/cart')
def view_cart():
    # Yahan aap session ya database se cart items fetch kar sakte ho
    cart_items = session.get('cart', [])  # Session se cart data lena
    return render_template('cart.html', cart_items=cart_items)

@cart_bp.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    product = Product.query.get(product_id)
    if not product:
        flash("Product not found.", "danger")
        return redirect(url_for('user.user_home'))

    if 'cart' not in session:
        session['cart'] = []

    # Create cart item
    cart_item = {
        'product_id': product_id,
        'product_name': product.name,
        'price': float(product.price),
        'quantity': 1,
        'image': product.image
    }

    session['cart'].append(cart_item)
    session.modified = True
    
    flash("Item added to cart!", "success")
    return redirect(url_for('cart.view_cart'))

