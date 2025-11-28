from app import create_app, db
from app.models import User
import os
import sqlalchemy
from flask_migrate import upgrade, migrate

app = create_app()

@app.shell_context_processor
def make_shell_context():
    return {'db': db, 'User': User}

def initialize_database():
    with app.app_context():
        # Inspect database to see if tables exist
        inspector = sqlalchemy.inspect(db.engine)
        tables = inspector.get_table_names()

        if 'user' not in tables:
            print("Database tables not found. Initializing...")
            # Ensure the migrations directory exists, if not 'flask db init' would be needed but we assume migrations/ exists
            try:
                upgrade()
                print("Database initialized.")
            except Exception as e:
                print(f"Error applying migrations: {e}")
                # Fallback if upgrade fails (e.g., mismatch), maybe just create_all?
                # But we should stick to migrations if possible.
                # If the DB is totally fresh, upgrade should work.

        # Check for admin user
        try:
            # We need to make sure the table exists now before querying
            inspector = sqlalchemy.inspect(db.engine)
            if 'user' in inspector.get_table_names():
                if not User.query.filter_by(username='admin').first():
                    print("Creating default admin user...")
                    admin = User(username='admin', role='admin')
                    admin.set_password('admin')
                    db.session.add(admin)
                    db.session.commit()
                    print("Default admin user created.")
        except Exception as e:
            print(f"Error creating admin user: {e}")

# Run initialization on import (so 'flask run' picks it up)
initialize_database()

if __name__ == '__main__':
    app.run(debug=True)
