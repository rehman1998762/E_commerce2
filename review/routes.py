from flask import Blueprint, render_template, request, redirect, url_for
from .models import db, Review

review_bp = Blueprint('review', __name__, template_folder='templates')

# Create review form & POST handling
@review_bp.route('/create-review', methods=['GET', 'POST'])
def create_review():
    if request.method == 'POST':
        customer_name = request.form['customer_name']
        product = request.form['product']
        rating = request.form['rating']
        comment = request.form['comment']

        new_review = Review(
            customer_name=customer_name,
            product=product,
            rating=int(rating),
            comment=comment
        )
        db.session.add(new_review)
        db.session.commit()
        return redirect(url_for('review.view_reviews'))

    return render_template('create-review.html')


# View all reviews (Admin & general listing)
@review_bp.route('/reviews')
def view_reviews():
    reviews = Review.query.order_by(Review.date.desc()).all()
    return render_template('review.html', reviews=reviews)


# Product specific reviews (to show under product page)
@review_bp.route('/product/<product_name>/reviews')
def product_reviews(product_name):
    reviews = Review.query.filter_by(product=product_name).order_by(Review.date.desc()).all()
    return render_template('product_reviews.html', product_name=product_name, reviews=reviews)

from flask import render_template
from .models import Review

@review_bp.route('/product/<product_name>')
def product_detail(product_name):
    # product fetch karne ka code yahan
    # ...
    reviews = Review.query.filter_by(product=product_name).order_by(Review.date.desc()).all()
    return render_template('product_detail.html', product_name=product_name, reviews=reviews)

