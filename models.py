from sqlalchemy import Column, Integer, String
from sqlalchemy.exc import IntegrityError
import db


class Keyword(db.Base):
    __tablename__ = 'keyword'

    id = Column(Integer, primary_key=True)
    keywords = Column(String, nullable=False, unique=True)
    posicion = Column(Integer, nullable=True)

    def __init__(self, keywords, posicion=None):
        self.keywords = keywords
        self.posicion = posicion

    def __repr__(self):
        return f'Ranking({self.keywords!r}, {self.posicion!r})'

    def save(self):
        try:
            db.session.add(self)
            db.session.commit()
            return True
        except IntegrityError:
            db.session.rollback()
            return False

    @staticmethod
    def get_all():
        return db.session.query(Keyword).order_by(Keyword.id).all()
