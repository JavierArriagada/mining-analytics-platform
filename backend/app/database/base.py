from abc import ABC, abstractmethod
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session

class DatabaseAdapter(ABC):
    @abstractmethod
    def get_engine(self) -> Engine:
        pass
    
    @abstractmethod
    def get_session(self) -> Session:
        pass
    
    @abstractmethod
    def health_check(self) -> bool:
        pass
    
    @abstractmethod
    def get_connection_info(self) -> dict:
        pass
