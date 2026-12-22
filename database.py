from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url="mysql+mysqlconnector://root:Vedha%402005@localhost:3306/fastapi_project"
engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush=False,bind=engine)
