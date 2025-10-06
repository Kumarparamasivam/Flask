from flask import Blueprint, render_template
from sqlalchemy import func
from app import db
from app.models import ProductMovement, Product, Location

dashboard_bp = Blueprint('dashboard_bp', __name__, template_folder='../templates')

@dashboard_bp.route('/')
def dashboard():
    # Calculate balance for each product at each location
    # Positive qty for movements TO location, negative for FROM location
    
    # Get all movements grouped by product and location
    movements = db.session.query(
        ProductMovement.product_id,
        ProductMovement.to_location_id,
        ProductMovement.from_location_id,
        func.sum(ProductMovement.qty).label('total_qty')
    ).group_by(
        ProductMovement.product_id,
        ProductMovement.to_location_id,
        ProductMovement.from_location_id
    ).all()
    
    # Calculate net balance per product per location
    balance_dict = {}
    
    for movement in movements:
        product_id = movement.product_id
        
        # Add to location (positive)
        if movement.to_location_id:
            key = (product_id, movement.to_location_id)
            balance_dict[key] = balance_dict.get(key, 0) + movement.total_qty
        
        # Subtract from location (negative)
        if movement.from_location_id:
            key = (product_id, movement.from_location_id)
            balance_dict[key] = balance_dict.get(key, 0) - movement.total_qty
    
    # Prepare data for template
    products = Product.query.all()
    locations = Location.query.all()
    
    balance_data = []
    for product in products:
        for location in locations:
            qty = balance_dict.get((product.product_id, location.location_id), 0)
            if qty != 0:  # Only show non-zero balances
                balance_data.append({
                    'product': product,
                    'location': location,
                    'qty': qty
                })
    
    return render_template('dashboard/index.html', balance_data=balance_data)
