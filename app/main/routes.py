from flask import render_template, flash, redirect, url_for, request
from flask_login import current_user, login_user, logout_user, login_required
from app import db
from app.main import bp
from app.models import User, Customer, Supplier, InventoryItem
from app.main.forms import LoginForm, CustomerForm, SupplierForm, InventoryItemForm

@bp.route('/')
@bp.route('/index')
@login_required
def index():
    return render_template('index.html', title='Dashboard')

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user is None or not user.check_password(form.password.data):
            flash('Invalid username or password')
            return redirect(url_for('main.login'))
        login_user(user, remember=form.remember_me.data)
        next_page = request.args.get('next')
        if not next_page or not next_page.startswith('/'):
            next_page = url_for('main.index')
        return redirect(next_page)
    return render_template('login.html', title='Sign In', form=form)

@bp.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('main.login'))

# --- Customers ---
@bp.route('/customers')
@login_required
def customers():
    customers = Customer.query.all()
    return render_template('customers/list.html', title='Customers', customers=customers)

@bp.route('/customers/add', methods=['GET', 'POST'])
@login_required
def add_customer():
    form = CustomerForm()
    if form.validate_on_submit():
        customer = Customer(name=form.name.data, contact_info=form.contact_info.data)
        db.session.add(customer)
        db.session.commit()
        flash('Customer added successfully!')
        return redirect(url_for('main.customers'))
    return render_template('customers/form.html', title='Add Customer', form=form)

@bp.route('/customers/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_customer(id):
    customer = Customer.query.get_or_404(id)
    form = CustomerForm(obj=customer)
    if form.validate_on_submit():
        customer.name = form.name.data
        customer.contact_info = form.contact_info.data
        db.session.commit()
        flash('Customer updated successfully!')
        return redirect(url_for('main.customers'))
    return render_template('customers/form.html', title='Edit Customer', form=form)

@bp.route('/customers/delete/<int:id>')
@login_required
def delete_customer(id):
    customer = Customer.query.get_or_404(id)
    db.session.delete(customer)
    db.session.commit()
    flash('Customer deleted.')
    return redirect(url_for('main.customers'))

# --- Suppliers ---
@bp.route('/suppliers')
@login_required
def suppliers():
    suppliers = Supplier.query.all()
    return render_template('suppliers/list.html', title='Suppliers', suppliers=suppliers)

@bp.route('/suppliers/add', methods=['GET', 'POST'])
@login_required
def add_supplier():
    form = SupplierForm()
    if form.validate_on_submit():
        supplier = Supplier(name=form.name.data, contact_info=form.contact_info.data)
        db.session.add(supplier)
        db.session.commit()
        flash('Supplier added successfully!')
        return redirect(url_for('main.suppliers'))
    return render_template('suppliers/form.html', title='Add Supplier', form=form)

@bp.route('/suppliers/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_supplier(id):
    supplier = Supplier.query.get_or_404(id)
    form = SupplierForm(obj=supplier)
    if form.validate_on_submit():
        supplier.name = form.name.data
        supplier.contact_info = form.contact_info.data
        db.session.commit()
        flash('Supplier updated successfully!')
        return redirect(url_for('main.suppliers'))
    return render_template('suppliers/form.html', title='Edit Supplier', form=form)

@bp.route('/suppliers/delete/<int:id>')
@login_required
def delete_supplier(id):
    supplier = Supplier.query.get_or_404(id)
    db.session.delete(supplier)
    db.session.commit()
    flash('Supplier deleted.')
    return redirect(url_for('main.suppliers'))

# --- Inventory ---
@bp.route('/inventory')
@login_required
def inventory():
    items = InventoryItem.query.all()
    return render_template('inventory/list.html', title='Inventory', items=items)

@bp.route('/inventory/add', methods=['GET', 'POST'])
@login_required
def add_inventory_item():
    form = InventoryItemForm()
    if form.validate_on_submit():
        item = InventoryItem(
            name=form.name.data,
            description=form.description.data,
            quantity=form.quantity.data,
            unit=form.unit.data,
            cost_price=form.cost_price.data,
            selling_price=form.selling_price.data,
            item_type=form.item_type.data
        )
        db.session.add(item)
        db.session.commit()
        flash('Item added to inventory!')
        return redirect(url_for('main.inventory'))
    return render_template('inventory/form.html', title='Add Inventory Item', form=form)
