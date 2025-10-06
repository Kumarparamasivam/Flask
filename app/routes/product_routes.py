from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Product

product_bp = Blueprint('product_bp', __name__, template_folder='../templates')

@product_bp.route('/')
def list_products():
    products = Product.query.all()
    return render_template('products/list.html', products=products)

@product_bp.route('/add', methods=['GET', 'POST'])
def add_product():
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        
        if not name:
            flash('Product name is required.', 'danger')
            return redirect(url_for('product_bp.add_product'))
        
        existing = Product.query.filter_by(name=name).first()
        if existing:
            flash('Product with this name already exists.', 'danger')
            return redirect(url_for('product_bp.add_product'))
        
        new_product = Product(name=name, description=description)
        db.session.add(new_product)
        db.session.commit()
        flash('Product added successfully.', 'success')
        return redirect(url_for('product_bp.list_products'))
    
    return render_template('products/add_edit.html', action='Add')

@product_bp.route('/edit/<int:product_id>', methods=['GET', 'POST'])
def edit_product(product_id):
    product = Product.query.get_or_404(product_id)
    
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        
        if not name:
            flash('Product name is required.', 'danger')
            return redirect(url_for('product_bp.edit_product', product_id=product_id))
        
        existing = Product.query.filter(Product.name == name, Product.product_id != product_id).first()
        if existing:
            flash('Another product with this name already exists.', 'danger')
            return redirect(url_for('product_bp.edit_product', product_id=product_id))
        
        product.name = name
        product.description = description
        db.session.commit()
        flash('Product updated successfully.', 'success')
        return redirect(url_for('product_bp.list_products'))
    
    return render_template('products/add_edit.html', action='Edit', product=product)

@product_bp.route('/view/<int:product_id>')
def view_product(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template('products/view.html', product=product)

@product_bp.route('/delete/<int:product_id>', methods=['POST'])
def delete_product(product_id):
    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()
    flash('Product deleted successfully.', 'success')
    return redirect(url_for('product_bp.list_products'))
