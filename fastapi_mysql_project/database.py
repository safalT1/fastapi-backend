# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker , declarative_base

# DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/fastapi_db"

# engine = create_engine(DATABASE_URL)

# SessionLocal = sessionmaker(autocommit=False,
#                              autoflush=False,
#                              bind=engine)

# Base = declarative_base()



# Import required tools from SQLAlchemy
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# This is your database connection URL
# Format: mysql+pymysql://<username>:<password>@<host>:<port>/<database_name>
DATABASE_URL = "mysql+pymysql://root:@localhost:3306/fastapi_db"

# create_engine is used to connect your Python app to the MySQL database
# It manages the connection pool and communication with DB
engine = create_engine(DATABASE_URL)

# sessionmaker creates a "Session" class
# A session is like a temporary workspace to talk to the database
# autocommit=False → you must manually commit changes
# autoflush=False → changes are not automatically sent to DB until commit
# bind=engine → connects session to the database engine
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for all your database models (tables)
# You will inherit from this class when creating tables in models.py
# Example: class User(Base):
Base = declarative_base()
