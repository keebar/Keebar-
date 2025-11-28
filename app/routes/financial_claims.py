from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import FinancialClaim, Customer, Order, PriceRequest

bp = Blueprint('financial_claims', __name__, url_prefix='/financial_claims')

@bp.route('/')
def index():
    claims = FinancialClaim.query.all()
    return render_template('financial_claims/index.html', claims=claims)

@bp.route('/add', methods=('GET', 'POST'))
def add():
    if request.method == 'POST':
        customer_id = request.form['customer_id']
        order_id = request.form.get('order_id')
        price_request_id = request.form.get('price_request_id')
        product_name = request.form['product_name']
        quantity = request.form['quantity']
        price = request.form['price']
        details = request.form['details']
        vat_included = 'vat_included' in request.form

        claim = FinancialClaim(customer_id=customer_id, order_id=order_id,
                               price_request_id=price_request_id, product_name=product_name,
                               quantity=quantity, price=price, details=details,
                               vat_included=vat_included)
        db.session.add(claim)
        db.session.commit()
        flash('تم إضافة المطالبة بنجاح')
        return redirect(url_for('financial_claims.index'))

    customers = Customer.query.all()
    orders = Order.query.all()
    price_requests = PriceRequest.query.all()
    return render_template('financial_claims/form.html', action='add', customers=customers, orders=orders, price_requests=price_requests)

@bp.route('/<int:id>/edit', methods=('GET', 'POST'))
def edit(id):
    claim = FinancialClaim.query.get_or_404(id)
    if request.method == 'POST':
        claim.customer_id = request.form['customer_id']
        claim.order_id = request.form.get('order_id') or None
        claim.price_request_id = request.form.get('price_request_id') or None
        claim.product_name = request.form['product_name']
        claim.quantity = request.form['quantity']
        claim.price = request.form['price']
        claim.details = request.form['details']
        claim.vat_included = 'vat_included' in request.form

        db.session.commit()
        flash('تم تعديل المطالبة بنجاح')
        return redirect(url_for('financial_claims.index'))

    customers = Customer.query.all()
    orders = Order.query.all()
    price_requests = PriceRequest.query.all()
    return render_template('financial_claims/form.html', claim=claim, action='edit', customers=customers, orders=orders, price_requests=price_requests)

@bp.route('/<int:id>/delete', methods=('POST',))
def delete(id):
    claim = FinancialClaim.query.get_or_404(id)
    db.session.delete(claim)
    db.session.commit()
    flash('تم حذف المطالبة بنجاح')
    return redirect(url_for('financial_claims.index'))

@bp.route('/<int:id>/print')
def print_invoice(id):
    claim = FinancialClaim.query.get_or_404(id)
    return render_template('financial_claims/invoice.html', claim=claim)
