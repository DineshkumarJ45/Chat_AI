from sqlalchemy import Column,String
from database import Base

from pydantic import BaseModel,EmailStr,Field


# SQLAlchemy Database Model
class User(Base):
    __tablename__ ="users" 

    user_id = Column(String,primary_key=True,index=True)

    username = Column(String,index = True,nullable=False)

    email = Column(String,unique=True,nullable=False)

    password = Column(String,nullable=False)


#pydantic register &login model
class Register(BaseModel):
    username : str

    email:EmailStr

    password:str =Field(min_length=8)

class Login(BaseModel):
    email:EmailStr

    password:str 