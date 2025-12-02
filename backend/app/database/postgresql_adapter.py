from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, scoped_session
from .base import DatabaseAdapter
import os

class PostgresAdapter(DatabaseAdapter):
    def __init__(self, db_url=None):
        self.db_url = db_url or os.environ.get('DATABASE_URL')
        if not self.db_url:
            # Construct from individual vars if URL not provided
            user = os.environ.get('POSTGRES_USER', 'postgres')
            password = os.environ.get('POSTGRES_PASSWORD', 'postgres')
            host = os.environ.get('POSTGRES_HOST', 'localhost')
            port = os.environ.get('POSTGRES_PORT', '5432')
            db = os.environ.get('POSTGRES_DB', 'mining_analytics')
            self.db_url = f"postgresql://{user}:{password}@{host}:{port}/{db}"
            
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
        return {"type": "postgresql", "url": self.db_url}
