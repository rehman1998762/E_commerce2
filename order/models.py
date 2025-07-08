from db import db
from datetime import datetime

class Order(db.Model):
    __tablename__ = 'orders'
    
    id = db.Column(db.Integer, primary_key=True)
    product_name = db.Column(db.String(100), nullable=False, 
                           name='product_name_constraint')
    price = db.Column(db.Float, nullable=False, 
                     name='price_constraint')
    quantity = db.Column(db.Integer, nullable=False, default=1,
                        name='quantity_constraint')
    customer_name = db.Column(db.String(100), nullable=False,
                            name='customer_name_constraint')
    created_at = db.Column(db.DateTime, default=datetime.utcnow,
                          nullable=False, name='created_at_constraint')
    image = db.Column(db.String(150), nullable=True,
                     name='image_constraint')

    def __repr__(self):
        return f'<Order {self.id}: {self.product_name}>'
