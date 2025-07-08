from flask import (
    Flask, render_template, Blueprint, redirect, 
    url_for, request, flash, current_app, session, jsonify
)
from werkzeug.utils import secure_filename
from admin.models import Product
from db import db
from order.models import Order
import os


order_bp = Blueprint('order', __name__, template_folder='templates', static_folder='static')

@order_bp.route('/')
def order_table():
    orders = Order.query.all()
    return render_template('order-menu.html', orders=orders)


@order_bp.route('/place_order/<int:product_id>', methods=['GET', 'POST'])
def place_order(product_id):
    product = Product.query.get(product_id)
    if not product:
        return "Product not found", 404

    if request.method == 'GET':
        return render_template('order_form.html', product=product)

    elif request.method == 'POST':
        customer_name = request.form.get('customer_name')
        quantity = request.form.get('quantity')

        if not customer_name or not quantity:
            flash("Please fill all required fields.", "danger")
            return render_template('order_form.html', product=product)

        new_order = Order(
            product_name=product.name,
            price=product.price,
            quantity=quantity,
            customer_name=customer_name,
            image=product.image  # Copy image from product
        )

        try:
            db.session.add(new_order)
            db.session.commit()
            flash("Order placed successfully!", "success")
            return redirect(url_for('cart.add_to_cart', product_id=product_id))
        except Exception as e:
            db.session.rollback()
            flash(f"Error placing order: {str(e)}", "danger")
            return render_template('order_form.html', product=product)


@order_bp.route('/checkout', methods=['GET', 'POST'])
def checkout():
    cart_items = session.get('cart', [])
    if not cart_items:
        flash('Your cart is empty', 'warning')
        return redirect(url_for('cart.view_cart'))

    if request.method == 'POST':
        try:
            customer_name = request.form.get('customer_name')
            
            if not customer_name:
                flash('Please provide your name', 'error')
                return render_template('order_form.html', cart_items=cart_items)

            # Create orders from cart items
            for item in cart_items:
                new_order = Order(
                    product_name=item['product_name'],
                    price=item['price'],
                    quantity=item['quantity'],
                    customer_name=customer_name,
                    image=item.get('image')
                )
                db.session.add(new_order)
            
            # Clear the cart
            session['cart'] = []
            session.modified = True
            db.session.commit()
            
            flash('Order placed successfully!', 'success')
            return redirect(url_for('user.user_home'))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error placing order: {str(e)}', 'error')
            return render_template('order_form.html', cart_items=cart_items)

    # GET request - show the order form
    total_price = sum(item['price'] * item['quantity'] for item in cart_items)
    return render_template('order_form.html', cart_items=cart_items, total_price=total_price)

@order_bp.route('/delete/<int:id>')
def delete_order(id):
    order = Order.query.get_or_404(id)
    try:
        db.session.delete(order)
        db.session.commit()
        flash("Order deleted successfully!", "success")
    except Exception as e:
        db.session.rollback()
        flash(f"Error deleting order: {str(e)}", "danger")
    return redirect(url_for('order.order_table'))


