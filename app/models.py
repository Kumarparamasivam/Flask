from datetime import datetime
from app import db

class Product(db.Model):
    __tablename__ = 'products'
    product_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.String(255))
    
    movements = db.relationship('ProductMovement', back_populates='product', lazy=True)
    
    def __repr__(self):
        return f"<Product {self.name}>"

class Location(db.Model):
    __tablename__ = 'locations'
    location_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    
    movements_from = db.relationship('ProductMovement', foreign_keys='ProductMovement.from_location_id', back_populates='from_location', lazy=True)
    movements_to = db.relationship('ProductMovement', foreign_keys='ProductMovement.to_location_id', back_populates='to_location', lazy=True)
    
    def __repr__(self):
        return f"<Location {self.name}>"

class ProductMovement(db.Model):
    __tablename__ = 'product_movements'
    movement_id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    from_location_id = db.Column(db.Integer, db.ForeignKey('locations.location_id'), nullable=True)
    to_location_id = db.Column(db.Integer, db.ForeignKey('locations.location_id'), nullable=True)
    product_id = db.Column(db.Integer, db.ForeignKey('products.product_id'), nullable=False)
    qty = db.Column(db.Integer, nullable=False)
    
    from_location = db.relationship('Location', foreign_keys=[from_location_id], back_populates='movements_from')
    to_location = db.relationship('Location', foreign_keys=[to_location_id], back_populates='movements_to')
    product = db.relationship('Product', back_populates='movements')
    
    def __repr__(self):
        return f"<Movement {self.movement_id} Product {self.product_id} Qty {self.qty}>"
