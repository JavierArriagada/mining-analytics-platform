from .base import DatabaseAdapter
from .sqlite_adapter import SQLiteAdapter
from .postgresql_adapter import PostgresAdapter
from .mssql_adapter import MSSQLAdapter
import os

class DatabaseFactory:
    @staticmethod
    def create_adapter(db_type: str = None) -> DatabaseAdapter:
        if db_type is None:
            db_type = os.environ.get('DATABASE_TYPE', 'sqlite').lower()
            
        if db_type == 'sqlite':
            return SQLiteAdapter()
        elif db_type == 'postgresql':
            return PostgresAdapter()
        elif db_type == 'mssql':
            return MSSQLAdapter()
        else:
            raise ValueError(f"Unsupported database type: {db_type}")
