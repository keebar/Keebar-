import unittest
from app import create_app, db
from app.models import Customer
from config import Config

class TestConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite://'

class CustomerModelCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app(TestConfig)
        self.app_context = self.app.app_context()
        self.app_context.push()
        db.create_all()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_customer_creation(self):
        c = Customer(name='Test Company', code='TST123')
        db.session.add(c)
        db.session.commit()
        self.assertEqual(Customer.query.count(), 1)
        self.assertEqual(Customer.query.first().name, 'Test Company')
