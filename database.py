from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

#database_url
DATABASE_URL ="postgresql://postgres:123@localhost:5432/chatbot_db"  

#create engine
engine =create_engine(DATABASE_URL) 

#create session 
SessionLocal = sessionmaker(
    autoflush=False,
    autocommit = False,
    bind=engine
)

#create Base
Base = declarative_base

#Database dependency connection
def get_db():
    db = SessionLocal()
    try:
       yield db
    finally:
       db.close()