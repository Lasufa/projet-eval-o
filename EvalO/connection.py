from sqlalchemy import create_engine
from sqlalchemy import Column, Integer, Text, Date
from sqlalchemy.orm import sessionmaker , relationship
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy import func
from datetime import date
from sqlalchemy.orm import registry
# Base class used by my classes ( my entities )
from sqlalchemy import select
from sqlalchemy.orm import Session

mapper_registry = registry()
Base = mapper_registry.generate_base()
#engine=create_engine("mysql+pymysql://alex_travail:alex_travail@localhost/evalo")
engine=create_engine("mysql://guihard:guihard@localhost/DBguihard")
print(engine!=None)
print(engine)