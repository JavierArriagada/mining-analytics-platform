import click
from flask.cli import with_appcontext
from .extensions import db
from .models.user import User
from .models.mining import MiningData

@click.command('init-db')
@with_appcontext
def init_db_command():
    """Clear the existing data and create new tables."""
    db.create_all()
    click.echo('Initialized the database.')

@click.command('reset-db')
@with_appcontext
def reset_db_command():
    """Drop all tables and recreate them."""
    db.drop_all()
    db.create_all()
    click.echo('Reset the database.')

from .seeds import seed_db_command

def register_commands(app):
    app.cli.add_command(init_db_command)
    app.cli.add_command(reset_db_command)
    app.cli.add_command(seed_db_command)
