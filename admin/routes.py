from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from .models import Product
from db import db
from werkzeug.utils import secure_filename
import os
from order.models import Order
from sqlalchemy import func
from auth.decorators import admin_required

# Change upload folder to root static/uploads
UPLOAD_FOLDER = os.path.join('static', 'uploads')

admin_bp = Blueprint('admin', __name__, template_folder='templates', static_folder='static', static_url_path='/admin/static')

@admin_bp.route('/')
@admin_required
def dashboard():
    return render_template('base.html')

@admin_bp.route('product/<int:product_id>')
def product_details(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template('product_details.html', product=product)


@admin_bp.route('/overview')
@admin_required
def overview():
    # Total products
    total_products = Product.query.count()

    # Out of stock products (assuming 'stock' field)
    out_of_stock = Product.query.filter_by(stock=0).count()

    # Most selling product (assuming Order has product_id)
    most_selling = db.session.query(
        Order.id,
        func.count(Order.id).label('total')
    ).group_by(Order.id).order_by(func.count(Order.id).desc()).first()

    most_selling_product = None
    if most_selling:
        most_selling_product = Product.query.get(most_selling.id)

    # Total orders
    total_orders = Order.query.count()

    # Pass data to template
    return render_template(
        'product-overview.html',
        total_products=total_products,
        out_of_stock=out_of_stock,
        most_selling_product=most_selling_product,
        total_orders=total_orders
    )


@admin_bp.route('/products')
@admin_required
def list_products():
    products = Product.query.all()
    return render_template('products.html', products=products)

@admin_bp.route('/products/add', methods=['GET', 'POST'])
@admin_required
def add_product():
    if request.method == 'POST':
        name = request.form['name']
        price = request.form['price']
        description = request.form['description']
        stock = request.form['stock']        # Handle image upload
        image_file = request.files.get('image')
        filename = None

        if image_file and image_file.filename != '':
            try:
                # Secure the filename
                filename = secure_filename(image_file.filename)
                
                # Get the upload folder path
                upload_folder = os.path.join(current_app.root_path, '..', 'static', 'uploads')
                
                # Create directory if it doesn't exist
                os.makedirs(upload_folder, exist_ok=True)
                
                # Save the file
                file_path = os.path.join(upload_folder, filename)
                image_file.save(file_path)
                
                print(f"Image saved successfully at: {file_path}")  # Debug print
                
            except Exception as e:
                print(f"Error saving image: {str(e)}")  # Debug print
                flash('Error uploading image', 'error')
                filename = None

        new_product = Product(
            name=name,
            price=float(price),
            description=description,
            stock=int(stock),
            image=filename  # Save filename in DB
        )

        db.session.add(new_product)
        db.session.commit()

        flash("Product added successfully!", "success")
        return redirect(url_for('user.user_home'))

    return render_template('add_product.html')
