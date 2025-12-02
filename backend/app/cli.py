import click
from flask.cli import with_appcontext
from app.extensions import db
from app.models.user import User
from app.models.mining import MiningData
from app.models.kpi import KPISnapshot

def register_commands(app):
    @app.cli.command('init-db')
    @with_appcontext
    def init_db_command():
        """Clear existing data and create new tables."""
        db.create_all()
        click.echo('Initialized the database.')

    @app.cli.command('seed-db')
    @with_appcontext
    def seed_db_command():
        """Seed the database with initial data."""
        # Create default users
        if not User.query.filter_by(username='admin').first():
            admin = User(username='admin', role='admin')
            admin.set_password('admin')
            db.session.add(admin)
        
        if not User.query.filter_by(username='user').first():
            user = User(username='user', role='user')
            user.set_password('user')
            db.session.add(user)
            
        db.session.commit()
        click.echo('Seeded users.')
        
        # Load mining data (Placeholder for now, real implementation in scripts/seed_database.py)
        # But we can call the logic here if we move it to a service.
        # For now, just echo.
        click.echo('To seed mining data, run: python scripts/seed_database.py')

    @app.cli.command('reset-db')
    @with_appcontext
    def reset_db_command():
        """Drop all tables and recreate them."""
        db.drop_all()
        db.create_all()
        click.echo('Reset the database.')
