import unittest
from app import create_app, db
from app.models import Order, Customer
from config import Config

class TestConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite://'

class OrderModelCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app(TestConfig)
        self.app_context = self.app.app_context()
        self.app_context.push()
        db.create_all()

        # Create a dummy customer for foreign key constraint
        self.customer = Customer(name='Test Customer', code='CUS001')
        db.session.add(self.customer)
        db.session.commit()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_order_creation(self):
        o = Order(customer_id=self.customer.id, product_name='Widget', quantity=10, price=100)
        db.session.add(o)
        db.session.commit()
        self.assertEqual(Order.query.count(), 1)
        self.assertEqual(Order.query.first().product_name, 'Widget')
        self.assertEqual(Order.query.first().customer.name, 'Test Customer')
