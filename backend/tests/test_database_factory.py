from app.database.factory import DatabaseFactory
from app.database.sqlite_adapter import SQLiteAdapter
from app.database.postgresql_adapter import PostgresAdapter
from app.database.mssql_adapter import MSSQLAdapter
import pytest

def test_create_sqlite_adapter():
    adapter = DatabaseFactory.create_adapter('sqlite')
    assert isinstance(adapter, SQLiteAdapter)
    assert adapter.get_connection_info()['type'] == 'sqlite'

def test_create_postgres_adapter():
    # We don't need real connection for this unit test, just class instantiation
    adapter = DatabaseFactory.create_adapter('postgresql')
    assert isinstance(adapter, PostgresAdapter)
    assert adapter.get_connection_info()['type'] == 'postgresql'

def test_create_mssql_adapter():
    adapter = DatabaseFactory.create_adapter('mssql')
    assert isinstance(adapter, MSSQLAdapter)
    assert adapter.get_connection_info()['type'] == 'mssql'

def test_invalid_adapter_type():
    with pytest.raises(ValueError):
        DatabaseFactory.create_adapter('invalid_type')
