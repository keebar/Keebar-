from app import create_app, db
from app.models import User
import os
from flask_migrate import upgrade

app = create_app()

@app.shell_context_processor
def make_shell_context():
    return {'db': db, 'User': User}

if __name__ == '__main__':
    # Check if database exists, if not, create it
    with app.app_context():
        # This checks if the db file exists at the configured path
        db_path = app.config['SQLALCHEMY_DATABASE_URI'].replace('sqlite:///', '')
        if not os.path.exists(db_path):
            print("Database not found. Initializing...")
            upgrade()
            print("Database initialized.")

            # Create default admin user if not exists
            if not User.query.filter_by(username='admin').first():
                admin = User(username='admin', role='admin')
                admin.set_password('admin')
                db.session.add(admin)
                db.session.commit()
                print("Default admin user created.")

    app.run(debug=True)
