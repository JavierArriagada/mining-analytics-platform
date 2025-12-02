from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, scoped_session
from .base import DatabaseAdapter
import os

class SQLiteAdapter(DatabaseAdapter):
    def __init__(self, db_url=None):
        self.db_url = db_url or os.environ.get('DATABASE_URL') or 'sqlite:///data/mining.db'
        self.engine = create_engine(self.db_url)
        self.Session = scoped_session(sessionmaker(bind=self.engine))

    def get_engine(self):
        return self.engine

    def get_session(self):
        return self.Session()

    def health_check(self) -> bool:
        try:
            with self.engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            return True
        except Exception:
            return False

    def get_connection_info(self) -> dict:
        return {"type": "sqlite", "url": self.db_url}
