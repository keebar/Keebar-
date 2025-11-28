from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Customer
from datetime import datetime

bp = Blueprint('customers', __name__, url_prefix='/customers')

@bp.route('/')
def index():
    customers = Customer.query.all()
    return render_template('customers/index.html', customers=customers)

@bp.route('/add', methods=('GET', 'POST'))
def add():
    if request.method == 'POST':
        name = request.form['name']
        responsible_person = request.form['responsible_person']
        phone = request.form['phone']
        address = request.form['address']
        tax_card = request.form['tax_card']
        notes = request.form['notes']

        customer = Customer(name=name, responsible_person=responsible_person,
                            phone=phone, address=address, tax_card=tax_card, notes=notes)
        db.session.add(customer)
        db.session.commit()
        flash('تم إضافة العميل بنجاح')
        return redirect(url_for('customers.index'))

    return render_template('customers/form.html', action='add')

@bp.route('/<int:id>/edit', methods=('GET', 'POST'))
def edit(id):
    customer = Customer.query.get_or_404(id)
    if request.method == 'POST':
        customer.name = request.form['name']
        customer.responsible_person = request.form['responsible_person']
        customer.phone = request.form['phone']
        customer.address = request.form['address']
        customer.tax_card = request.form['tax_card']
        customer.notes = request.form['notes']

        db.session.commit()
        flash('تم تعديل العميل بنجاح')
        return redirect(url_for('customers.index'))

    return render_template('customers/form.html', customer=customer, action='edit')

@bp.route('/<int:id>/delete', methods=('POST',))
def delete(id):
    customer = Customer.query.get_or_404(id)
    db.session.delete(customer)
    db.session.commit()
    flash('تم حذف العميل بنجاح')
    return redirect(url_for('customers.index'))

@bp.route('/<int:id>')
def view(id):
    customer = Customer.query.get_or_404(id)
    return render_template('customers/view.html', customer=customer)
