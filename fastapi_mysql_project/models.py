#Import column types and Base class from SQLAlchemy
from sqlalchemy import Column, Integer, String


# Import the Base class from database.py
from database import Base  

class User(Base):
    __tablename__ = "users"  # This is the name of the table in the database

    id = Column(Integer, primary_key=True, index=True)  # Primary key column
    name = Column(String(50))  # Name column with max length of 50 characters
    email = Column(String(100), unique=True, index=True)  # Email column, must be unique and indexed for fast lookup
    age = Column(Integer)  # Age column to store user's age
    city = Column(String(50))  # new column
    


