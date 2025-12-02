import click
import pandas as pd
import os
from flask.cli import with_appcontext
from .extensions import db
from .models.user import User
from .models.mining import MiningData
from werkzeug.security import generate_password_hash
from datetime import datetime

@click.command('seed-db')
@with_appcontext
def seed_db_command():
    """Seed the database with initial data."""
    
    # 1. Seed Users
    if not User.query.filter_by(username='admin').first():
        admin = User(
            username='admin',
            password_hash=generate_password_hash('admin'),
            role='admin'
        )
        db.session.add(admin)
        click.echo('Created admin user.')

    if not User.query.filter_by(username='user').first():
        user = User(
            username='user',
            password_hash=generate_password_hash('user'),
            role='user'
        )
        db.session.add(user)
        click.echo('Created standard user.')
    
    db.session.commit()

    # 2. Seed Mining Data (Mock or from CSV)
    csv_path = '/app/data/raw_data.csv'
    if os.path.exists(csv_path):
        click.echo(f'Loading data from {csv_path}...')
        # TODO: Implement actual CSV loading logic matching the schema
        # For now, we will create some dummy data if table is empty
    else:
        click.echo('No CSV found. Creating dummy mining data...')
        if MiningData.query.count() == 0:
            dummy_data = [
                MiningData(
                    timestamp=datetime(2023, 1, 1, 10, 0),
                    recovery_rate=85.5,
                    tph=2400.0,
                    availability=98.5,
                    energy_consumption=1500.0
                ),
                MiningData(
                    timestamp=datetime(2023, 1, 1, 11, 0),
                    recovery_rate=86.2,
                    tph=2350.0,
                    availability=99.0,
                    energy_consumption=1480.0
                )
            ]
            db.session.add_all(dummy_data)
            db.session.commit()
            click.echo('Added dummy mining data.')
        else:
            click.echo('Mining data already exists.')

    click.echo('Database seeded successfully.')
