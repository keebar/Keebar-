from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import db, login

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), index=True, unique=True)
    password_hash = db.Column(db.String(128))
    role = db.Column(db.String(64), default='user') # admin, user, viewer
    is_active = db.Column(db.Boolean, default=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'

@login.user_loader
def load_user(id):
    return User.query.get(int(id))

class ActivityLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    action = db.Column(db.String(256))
    timestamp = db.Column(db.DateTime, index=True, default=datetime.utcnow)

    user = db.relationship('User', backref='activities')

class Customer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), index=True)
    contact_info = db.Column(db.Text)
    balance = db.Column(db.Float, default=0.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Customer {self.name}>'

class Supplier(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), index=True)
    contact_info = db.Column(db.Text)
    balance = db.Column(db.Float, default=0.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Supplier {self.name}>'

class InventoryItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), index=True)
    description = db.Column(db.Text)
    quantity = db.Column(db.Float, default=0.0)
    unit = db.Column(db.String(32), default='pcs')
    cost_price = db.Column(db.Float, default=0.0)
    selling_price = db.Column(db.Float, default=0.0)
    item_type = db.Column(db.String(64)) # Raw Material, Finished Product, Accessory

    def __repr__(self):
        return f'<InventoryItem {self.name}>'

# Sales Documents
class SalesOrder(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey('customer.id'))
    date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(32), default='Draft') # Draft, Confirmed, Paid, Cancelled
    total_amount = db.Column(db.Float, default=0.0)

    customer = db.relationship('Customer', backref='sales_orders')

class SalesOrderItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sales_order_id = db.Column(db.Integer, db.ForeignKey('sales_order.id'))
    item_id = db.Column(db.Integer, db.ForeignKey('inventory_item.id'))
    quantity = db.Column(db.Float)
    unit_price = db.Column(db.Float)

    order = db.relationship('SalesOrder', backref='items')
    item = db.relationship('InventoryItem')

class Quotation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey('customer.id'))
    date = db.Column(db.DateTime, default=datetime.utcnow)
    total_amount = db.Column(db.Float, default=0.0)

    customer = db.relationship('Customer', backref='quotations')

# Purchase Documents
class PurchaseOrder(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    supplier_id = db.Column(db.Integer, db.ForeignKey('supplier.id'))
    date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(32), default='Draft')
    total_amount = db.Column(db.Float, default=0.0)

    supplier = db.relationship('Supplier', backref='purchase_orders')

class PurchaseOrderItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    purchase_order_id = db.Column(db.Integer, db.ForeignKey('purchase_order.id'))
    item_id = db.Column(db.Integer, db.ForeignKey('inventory_item.id'))
    quantity = db.Column(db.Float)
    unit_price = db.Column(db.Float)

    order = db.relationship('PurchaseOrder', backref='items')
    item = db.relationship('InventoryItem')

# Production
class ProductionPlan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128))
    start_date = db.Column(db.DateTime)
    end_date = db.Column(db.DateTime)
    status = db.Column(db.String(32))

class WorkOrder(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    plan_id = db.Column(db.Integer, db.ForeignKey('production_plan.id'))
    product_id = db.Column(db.Integer, db.ForeignKey('inventory_item.id'))
    quantity = db.Column(db.Float)
    status = db.Column(db.String(32))

    plan = db.relationship('ProductionPlan', backref='work_orders')
    product = db.relationship('InventoryItem')

class BillOfMaterial(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('inventory_item.id'))
    component_id = db.Column(db.Integer, db.ForeignKey('inventory_item.id'))
    quantity = db.Column(db.Float) # Quantity of component needed for 1 unit of product

    product = db.relationship('InventoryItem', foreign_keys=[product_id], backref='bom_components')
    component = db.relationship('InventoryItem', foreign_keys=[component_id])

class OperatingExpense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(256))
    amount = db.Column(db.Float)
    date = db.Column(db.DateTime, default=datetime.utcnow)
    category = db.Column(db.String(64)) # e.g., Rent, Utilities, Salaries
