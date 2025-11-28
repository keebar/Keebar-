from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import ProductDelivery

bp = Blueprint('product_deliveries', __name__, url_prefix='/product_deliveries')

@bp.route('/')
def index():
    deliveries = ProductDelivery.query.all()
    return render_template('product_deliveries/index.html', deliveries=deliveries)

@bp.route('/add', methods=('GET', 'POST'))
def add():
    if request.method == 'POST':
        product_name = request.form['product_name']
        quantity = request.form['quantity']
        notes = request.form['notes']

        delivery = ProductDelivery(product_name=product_name, quantity=quantity, notes=notes)
        db.session.add(delivery)
        db.session.commit()
        flash('تم إضافة إذن التسليم بنجاح')
        return redirect(url_for('product_deliveries.index'))

    return render_template('product_deliveries/form.html', action='add')

@bp.route('/<int:id>/edit', methods=('GET', 'POST'))
def edit(id):
    delivery = ProductDelivery.query.get_or_404(id)
    if request.method == 'POST':
        delivery.product_name = request.form['product_name']
        delivery.quantity = request.form['quantity']
        delivery.notes = request.form['notes']

        db.session.commit()
        flash('تم تعديل إذن التسليم بنجاح')
        return redirect(url_for('product_deliveries.index'))

    return render_template('product_deliveries/form.html', delivery=delivery, action='edit')

@bp.route('/<int:id>/delete', methods=('POST',))
def delete(id):
    delivery = ProductDelivery.query.get_or_404(id)
    db.session.delete(delivery)
    db.session.commit()
    flash('تم حذف إذن التسليم بنجاح')
    return redirect(url_for('product_deliveries.index'))

@bp.route('/<int:id>/print')
def print_note(id):
    delivery = ProductDelivery.query.get_or_404(id)
    return render_template('product_deliveries/note.html', delivery=delivery)
