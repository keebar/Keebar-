from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, TextAreaField, FloatField, SelectField
from wtforms.validators import DataRequired, Email, Optional

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Sign In')

class CustomerForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired()])
    contact_info = TextAreaField('Contact Info')
    submit = SubmitField('Save Customer')

class SupplierForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired()])
    contact_info = TextAreaField('Contact Info')
    submit = SubmitField('Save Supplier')

class InventoryItemForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired()])
    description = TextAreaField('Description')
    quantity = FloatField('Quantity', default=0.0)
    unit = StringField('Unit', default='pcs')
    cost_price = FloatField('Cost Price', default=0.0)
    selling_price = FloatField('Selling Price', default=0.0)
    item_type = SelectField('Type', choices=[
        ('Raw Material', 'Raw Material'),
        ('Finished Product', 'Finished Product'),
        ('Accessory', 'Accessory')
    ])
    submit = SubmitField('Save Item')
