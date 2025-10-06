from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Location

location_bp = Blueprint('location_bp', __name__, template_folder='../templates')

@location_bp.route('/')
def list_locations():
    locations = Location.query.all()
    return render_template('locations/list.html', locations=locations)

@location_bp.route('/add', methods=['GET', 'POST'])
def add_location():
    if request.method == 'POST':
        name = request.form['name']
        
        if not name:
            flash('Location name is required.', 'danger')
            return redirect(url_for('location_bp.add_location'))
        
        existing = Location.query.filter_by(name=name).first()
        if existing:
            flash('Location with this name already exists.', 'danger')
            return redirect(url_for('location_bp.add_location'))
        
        new_location = Location(name=name)
        db.session.add(new_location)
        db.session.commit()
        flash('Location added successfully.', 'success')
        return redirect(url_for('location_bp.list_locations'))
    
    return render_template('locations/add_edit.html', action='Add')

@location_bp.route('/edit/<int:location_id>', methods=['GET', 'POST'])
def edit_location(location_id):
    location = Location.query.get_or_404(location_id)
    
    if request.method == 'POST':
        name = request.form['name']
        
        if not name:
            flash('Location name is required.', 'danger')
            return redirect(url_for('location_bp.edit_location', location_id=location_id))
        
        existing = Location.query.filter(Location.name == name, Location.location_id != location_id).first()
        if existing:
            flash('Another location with this name already exists.', 'danger')
            return redirect(url_for('location_bp.edit_location', location_id=location_id))
        
        location.name = name
        db.session.commit()
        flash('Location updated successfully.', 'success')
        return redirect(url_for('location_bp.list_locations'))
    
    return render_template('locations/add_edit.html', action='Edit', location=location)

@location_bp.route('/view/<int:location_id>')
def view_location(location_id):
    location = Location.query.get_or_404(location_id)
    return render_template('locations/view.html', location=location)

@location_bp.route('/delete/<int:location_id>', methods=['POST'])
def delete_location(location_id):
    location = Location.query.get_or_404(location_id)
    db.session.delete(location)
    db.session.commit()
    flash('Location deleted successfully.', 'success')
    return redirect(url_for('location_bp.list_locations'))
