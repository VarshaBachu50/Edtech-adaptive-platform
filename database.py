#configure with our mysql db

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base #used to create a session for our db
from sqlalchemy.orm import sessionmaker#orm --object relational manager
#relation between tables


DB_URL="mysql+pymysql://root:906050@localhost:3306/edtech_db"

engine=create_engine(
    DB_URL,
    pool_pre_ping=True,
    echo=True
)

SessionLocal=sessionmaker(autocommit=False,
                          autoflush=False,#it wont delete without any permission
                          bind=engine
                          )
Base=declarative_base()
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
