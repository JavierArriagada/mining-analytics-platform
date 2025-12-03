from app.extensions import db
from typing import Type, TypeVar, List, Optional

T = TypeVar('T', bound=db.Model)

class BaseRepository:
    def __init__(self, model: Type[T]):
        self.model = model
        self.session = db.session

    def get_all(self) -> List[T]:
        return self.model.query.all()

    def get_by_id(self, id: int) -> Optional[T]:
        return self.session.get(self.model, id)

    def create(self, **kwargs) -> T:
        instance = self.model(**kwargs)
        db.session.add(instance)
        db.session.commit()
        return instance

    def update(self, instance: T, **kwargs) -> T:
        for key, value in kwargs.items():
            setattr(instance, key, value)
        db.session.commit()
        return instance

    def delete(self, instance: T) -> None:
        db.session.delete(instance)
        db.session.commit()
