from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Order, Customer, PriceRequest

bp = Blueprint('orders', __name__, url_prefix='/orders')

@bp.route('/')
def index():
    orders = Order.query.all()
    return render_template('orders/index.html', orders=orders)

@bp.route('/add', methods=('GET', 'POST'))
def add():
    if request.method == 'POST':
        customer_id = request.form['customer_id']
        price_request_id = request.form.get('price_request_id')
        product_name = request.form['product_name']
        quantity = request.form['quantity']
        price = request.form['price']
        details = request.form['details']
        vat_included = 'vat_included' in request.form

        # Handle empty price_request_id
        if not price_request_id:
            price_request_id = None

        order = Order(customer_id=customer_id, price_request_id=price_request_id,
                      product_name=product_name, quantity=quantity, price=price,
                      details=details, vat_included=vat_included)
        db.session.add(order)
        db.session.commit()
        flash('تم إضافة الطلب بنجاح')
        return redirect(url_for('orders.index'))

    customers = Customer.query.all()
    price_requests = PriceRequest.query.all()
    return render_template('orders/form.html', action='add', customers=customers, price_requests=price_requests)

@bp.route('/<int:id>/edit', methods=('GET', 'POST'))
def edit(id):
    order = Order.query.get_or_404(id)
    if request.method == 'POST':
        order.customer_id = request.form['customer_id']

        price_request_id = request.form.get('price_request_id')
        if not price_request_id:
            order.price_request_id = None
        else:
            order.price_request_id = price_request_id

        order.product_name = request.form['product_name']
        order.quantity = request.form['quantity']
        order.price = request.form['price']
        order.details = request.form['details']
        order.vat_included = 'vat_included' in request.form

        db.session.commit()
        flash('تم تعديل الطلب بنجاح')
        return redirect(url_for('orders.index'))

    customers = Customer.query.all()
    price_requests = PriceRequest.query.all()
    return render_template('orders/form.html', order=order, action='edit', customers=customers, price_requests=price_requests)

@bp.route('/<int:id>/delete', methods=('POST',))
def delete(id):
    order = Order.query.get_or_404(id)
    db.session.delete(order)
    db.session.commit()
    flash('تم حذف الطلب بنجاح')
    return redirect(url_for('orders.index'))

@bp.route('/<int:id>/print')
def print_invoice(id):
    order = Order.query.get_or_404(id)
    return render_template('orders/invoice.html', order=order)
