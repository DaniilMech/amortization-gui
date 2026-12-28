import os, sys
from sqlalchemy import create_engine, Column, Integer, String, Float, Date
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

ASSET_LIFE = {'комбайн': 25, 'трактор': 20, 'плуг': 15}


class Record(Base):
    __tablename__ = 'records'
    id         = Column(Integer, primary_key=True)
    asset_type = Column(String)
    year       = Column(Integer)
    cost       = Column(Float)
    life       = Column(Integer)
    start_date = Column(Date)
    amort      = Column(Float)


def db_path():
    base = os.path.dirname(sys.executable if getattr(sys, 'frozen', False)
                           else os.path.abspath(__file__))
    return os.path.join(base, 'harvest.db')


engine = create_engine(f'sqlite:///{db_path()}')
Base.metadata.create_all(engine)
session = sessionmaker(bind=engine)()
