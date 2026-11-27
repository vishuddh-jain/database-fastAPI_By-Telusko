from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
db_url = "mysql+pymysql://root:Vishubad*310705@localhost:3306/telusko"
engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)