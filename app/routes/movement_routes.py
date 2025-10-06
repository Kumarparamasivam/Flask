from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import ProductMovement, Product, Location

movement_bp = Blueprint('movement_bp', __name__, template_folder='../templates')

@movement_bp.route('/')
def list_movements():
    movements = ProductMovement.query.order_by(ProductMovement.timestamp.desc()).all()
    return render_template('movements/list.html', movements=movements)

@movement_bp.route('/add', methods=['GET', 'POST'])
def add_movement():
    products = Product.query.all()
    locations = Location.query.all()
    
    if request.method == 'POST':
        product_id = request.form.get('product_id')
        from_location_id = request.form.get('from_location_id')
        to_location_id = request.form.get('to_location_id')
        qty = request.form.get('qty')
        
        if not product_id or not qty:
            flash('Product and quantity are required.', 'danger')
            return redirect(url_for('movement_bp.add_movement'))
        
        try:
            qty = int(qty)
            if qty <= 0:
                raise ValueError
        except ValueError:
            flash('Quantity must be a positive integer.', 'danger')
            return redirect(url_for('movement_bp.add_movement'))
        
        # Allow null for from_location (inbound) or to_location (outbound)
        from_location_id = int(from_location_id) if from_location_id else None
        to_location_id = int(to_location_id) if to_location_id else None
        
        if from_location_id == to_location_id:
            flash('From and to locations cannot be the same.', 'danger')
            return redirect(url_for('movement_bp.add_movement'))
        
        new_movement = ProductMovement(
            product_id=int(product_id),
            from_location_id=from_location_id,
            to_location_id=to_location_id,
            qty=qty
        )
        db.session.add(new_movement)
        db.session.commit()
        flash('Product movement added successfully.', 'success')
        return redirect(url_for('movement_bp.list_movements'))
    
    return render_template('movements/add_edit.html', action='Add', products=products, locations=locations)

@movement_bp.route('/edit/<int:movement_id>', methods=['GET', 'POST'])
def edit_movement(movement_id):
    movement = ProductMovement.query.get_or_404(movement_id)
    products = Product.query.all()
    locations = Location.query.all()
    
    if request.method == 'POST':
        product_id = request.form.get('product_id')
        from_location_id = request.form.get('from_location_id')
        to_location_id = request.form.get('to_location_id')
        qty = request.form.get('qty')
        
        if not product_id or not qty:
            flash('Product and quantity are required.', 'danger')
            return redirect(url_for('movement_bp.edit_movement', movement_id=movement_id))
        
        try:
            qty = int(qty)
            if qty <= 0:
                raise ValueError
        except ValueError:
            flash('Quantity must be a positive integer.', 'danger')
            return redirect(url_for('movement_bp.edit_movement', movement_id=movement_id))
        
        from_location_id = int(from_location_id) if from_location_id else None
        to_location_id = int(to_location_id) if to_location_id else None
        
        if from_location_id == to_location_id:
            flash('From and to locations cannot be the same.', 'danger')
            return redirect(url_for('movement_bp.edit_movement', movement_id=movement_id))
        
        movement.product_id = int(product_id)
        movement.from_location_id = from_location_id
        movement.to_location_id = to_location_id
        movement.qty = qty
        db.session.commit()
        flash('Product movement updated successfully.', 'success')
        return redirect(url_for('movement_bp.list_movements'))
    
    return render_template('movements/add_edit.html', action='Edit', movement=movement, products=products, locations=locations)

@movement_bp.route('/view/<int:movement_id>')
def view_movement(movement_id):
    movement = ProductMovement.query.get_or_404(movement_id)
    return render_template('movements/view.html', movement=movement)

@movement_bp.route('/delete/<int:movement_id>', methods=['POST'])
def delete_movement(movement_id):
    movement = ProductMovement.query.get_or_404(movement_id)
    db.session.delete(movement)
    db.session.commit()
    flash('Product movement deleted successfully.', 'success')
    return redirect(url_for('movement_bp.list_movements'))
