from datetime import datetime
from app import db
import string
import random

def generate_code(prefix='UNK'):
    """Generates a random code like ABC1234"""
    chars = string.ascii_uppercase
    nums = string.digits
    return prefix + ''.join(random.choices(chars + nums, k=4))

class Customer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False, default=lambda: generate_code('CUS'))
    name = db.Column(db.String(100), nullable=False)
    responsible_person = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    address = db.Column(db.String(200))
    tax_card = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    account_created_at = db.Column(db.DateTime, default=datetime.utcnow)
    notes = db.Column(db.Text)

    price_requests = db.relationship('PriceRequest', backref='customer', lazy=True)
    orders = db.relationship('Order', backref='customer', lazy=True)
    claims = db.relationship('FinancialClaim', backref='customer', lazy=True)
    payments = db.relationship('CustomerPayment', backref='customer', lazy=True)

class FinishedProduct(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False, default=lambda: generate_code('PRD'))
    name = db.Column(db.String(100), nullable=False)
    quantity = db.Column(db.Integer, default=0)
    price = db.Column(db.Float, default=0.0)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class PriceRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False, default=lambda: generate_code('REQ'))
    customer_id = db.Column(db.Integer, db.ForeignKey('customer.id'), nullable=False)
    product_name = db.Column(db.String(100))
    quantity = db.Column(db.Integer)
    price = db.Column(db.Float)
    details = db.Column(db.Text)
    vat_included = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False, default=lambda: generate_code('ORD'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    customer_id = db.Column(db.Integer, db.ForeignKey('customer.id'), nullable=False)
    price_request_id = db.Column(db.Integer, db.ForeignKey('price_request.id'))
    product_name = db.Column(db.String(100))
    quantity = db.Column(db.Integer)
    price = db.Column(db.Float)
    details = db.Column(db.Text)
    vat_included = db.Column(db.Boolean, default=False)

class FinancialClaim(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False, default=lambda: generate_code('CLM'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    customer_id = db.Column(db.Integer, db.ForeignKey('customer.id'), nullable=False)
    order_id = db.Column(db.Integer, db.ForeignKey('order.id'))
    price_request_id = db.Column(db.Integer, db.ForeignKey('price_request.id'))
    product_name = db.Column(db.String(100))
    quantity = db.Column(db.Integer)
    price = db.Column(db.Float)
    details = db.Column(db.Text)
    vat_included = db.Column(db.Boolean, default=False)

class CustomerPayment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False, default=lambda: generate_code('PAY'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    customer_id = db.Column(db.Integer, db.ForeignKey('customer.id'), nullable=False)
    claim_id = db.Column(db.Integer, db.ForeignKey('financial_claim.id'))
    amount = db.Column(db.Float)
    payment_type = db.Column(db.String(50))
    payment_type_number = db.Column(db.String(50))
    notes = db.Column(db.Text)

class ProductDelivery(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False, default=lambda: generate_code('DEL'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    product_name = db.Column(db.String(100))
    quantity = db.Column(db.Integer)
    notes = db.Column(db.Text)

class PurchaseRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False, default=lambda: generate_code('PRQ'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    product_name = db.Column(db.String(100))
    quantity = db.Column(db.Integer)
    notes = db.Column(db.Text)

class Supplier(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False, default=lambda: generate_code('SUP'))
    name = db.Column(db.String(100), nullable=False)  # Missing in prompt but essential
    responsible_person = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    address = db.Column(db.String(200))
    tax_card = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    account_created_at = db.Column(db.DateTime, default=datetime.utcnow)
    notes = db.Column(db.Text)

    payments = db.relationship('SupplierPayment', backref='supplier', lazy=True)

class SupplierPayment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False, default=lambda: generate_code('SPA'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    supplier_id = db.Column(db.Integer, db.ForeignKey('supplier.id'), nullable=False)
    invoice_number = db.Column(db.String(50))
    amount = db.Column(db.Float)
    payment_type = db.Column(db.String(50))
    payment_type_number = db.Column(db.String(50))
    notes = db.Column(db.Text)

class PurchaseOrder(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False, default=lambda: generate_code('POR'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    product_name = db.Column(db.String(100))
    quantity = db.Column(db.Integer)
    price = db.Column(db.Float)
    notes = db.Column(db.Text)
    vat_included = db.Column(db.Boolean, default=False)

class MaterialReceipt(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False, default=lambda: generate_code('MRC'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    product_name = db.Column(db.String(100))
    quantity = db.Column(db.Integer)
    notes = db.Column(db.Text)

class Inventory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False, default=lambda: generate_code('INV'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    product_name = db.Column(db.String(100))
    quantity = db.Column(db.Integer)
    price = db.Column(db.Float)
    transaction_type = db.Column(db.String(50)) # Add, Withdraw, Scrap
    notes = db.Column(db.Text)

class WorkOrder(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False, default=lambda: generate_code('WKO'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    customer_id = db.Column(db.Integer, db.ForeignKey('customer.id'))
    material_name = db.Column(db.String(100))
    quantity = db.Column(db.Integer)
    notes = db.Column(db.Text)

class BOM(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False, default=lambda: generate_code('BOM'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    product_name = db.Column(db.String(100))
    material_name = db.Column(db.String(100))
    quantity = db.Column(db.Integer)
    price = db.Column(db.Float)
    notes = db.Column(db.Text)
