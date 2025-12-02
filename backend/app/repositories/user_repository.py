from .base import BaseRepository
from app.models.user import User

class UserRepository(BaseRepository):
    def __init__(self):
        super().__init__(User)

    def get_by_username(self, username: str):
        return self.model.query.filter_by(username=username).first()

    def create_user(self, username, password, role='user'):
        from app.extensions import db
        user = self.model(username=username, role=role)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        return user
