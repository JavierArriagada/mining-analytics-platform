from app.models.user import User
# We can't easily test the full seed script because it relies on external files and paths,
# but we can test the logic if we had refactored it into a service.
# For now, we will just test that the User model works as expected since the seed script relies on it.

def test_user_creation_logic(app):
    # This mimics what seed_db does
    admin = User(username='admin_seed_test', role='admin')
    admin.set_password('admin')
    
    from app.extensions import db
    db.session.add(admin)
    db.session.commit()
    
    saved_user = User.query.filter_by(username='admin_seed_test').first()
    assert saved_user is not None
    assert saved_user.role == 'admin'
