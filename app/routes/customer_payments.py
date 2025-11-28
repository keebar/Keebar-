from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import CustomerPayment, Customer, FinancialClaim

bp = Blueprint('customer_payments', __name__, url_prefix='/customer_payments')

@bp.route('/')
def index():
    payments = CustomerPayment.query.all()
    return render_template('customer_payments/index.html', payments=payments)

@bp.route('/add', methods=('GET', 'POST'))
def add():
    if request.method == 'POST':
        customer_id = request.form['customer_id']
        claim_id = request.form.get('claim_id')
        amount = request.form['amount']
        payment_type = request.form['payment_type']
        payment_type_number = request.form['payment_type_number']
        notes = request.form['notes']

        payment = CustomerPayment(customer_id=customer_id, claim_id=claim_id or None,
                                  amount=amount, payment_type=payment_type,
                                  payment_type_number=payment_type_number, notes=notes)
        db.session.add(payment)
        db.session.commit()
        flash('تم إضافة الدفعة بنجاح')
        return redirect(url_for('customer_payments.index'))

    customers = Customer.query.all()
    claims = FinancialClaim.query.all()
    return render_template('customer_payments/form.html', action='add', customers=customers, claims=claims)

@bp.route('/<int:id>/edit', methods=('GET', 'POST'))
def edit(id):
    payment = CustomerPayment.query.get_or_404(id)
    if request.method == 'POST':
        payment.customer_id = request.form['customer_id']
        payment.claim_id = request.form.get('claim_id') or None
        payment.amount = request.form['amount']
        payment.payment_type = request.form['payment_type']
        payment.payment_type_number = request.form['payment_type_number']
        payment.notes = request.form['notes']

        db.session.commit()
        flash('تم تعديل الدفعة بنجاح')
        return redirect(url_for('customer_payments.index'))

    customers = Customer.query.all()
    claims = FinancialClaim.query.all()
    return render_template('customer_payments/form.html', payment=payment, action='edit', customers=customers, claims=claims)

@bp.route('/<int:id>/delete', methods=('POST',))
def delete(id):
    payment = CustomerPayment.query.get_or_404(id)
    db.session.delete(payment)
    db.session.commit()
    flash('تم حذف الدفعة بنجاح')
    return redirect(url_for('customer_payments.index'))

@bp.route('/<int:id>/print')
def print_receipt(id):
    payment = CustomerPayment.query.get_or_404(id)
    return render_template('customer_payments/receipt.html', payment=payment)
