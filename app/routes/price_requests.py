from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import PriceRequest, Customer

bp = Blueprint('price_requests', __name__, url_prefix='/price_requests')

@bp.route('/')
def index():
    price_requests = PriceRequest.query.all()
    return render_template('price_requests/index.html', price_requests=price_requests)

@bp.route('/add', methods=('GET', 'POST'))
def add():
    if request.method == 'POST':
        customer_id = request.form['customer_id']
        product_name = request.form['product_name']
        quantity = request.form['quantity']
        price = request.form['price']
        details = request.form['details']
        vat_included = 'vat_included' in request.form

        pr = PriceRequest(customer_id=customer_id, product_name=product_name,
                          quantity=quantity, price=price, details=details,
                          vat_included=vat_included)
        db.session.add(pr)
        db.session.commit()
        flash('تم إضافة طلب السعر بنجاح')
        return redirect(url_for('price_requests.index'))

    customers = Customer.query.all()
    return render_template('price_requests/form.html', action='add', customers=customers)

@bp.route('/<int:id>/edit', methods=('GET', 'POST'))
def edit(id):
    pr = PriceRequest.query.get_or_404(id)
    if request.method == 'POST':
        pr.customer_id = request.form['customer_id']
        pr.product_name = request.form['product_name']
        pr.quantity = request.form['quantity']
        pr.price = request.form['price']
        pr.details = request.form['details']
        pr.vat_included = 'vat_included' in request.form

        db.session.commit()
        flash('تم تعديل طلب السعر بنجاح')
        return redirect(url_for('price_requests.index'))

    customers = Customer.query.all()
    return render_template('price_requests/form.html', pr=pr, action='edit', customers=customers)

@bp.route('/<int:id>/delete', methods=('POST',))
def delete(id):
    pr = PriceRequest.query.get_or_404(id)
    db.session.delete(pr)
    db.session.commit()
    flash('تم حذف طلب السعر بنجاح')
    return redirect(url_for('price_requests.index'))

@bp.route('/<int:id>/print')
def print_invoice(id):
    pr = PriceRequest.query.get_or_404(id)
    return render_template('price_requests/invoice.html', pr=pr)
