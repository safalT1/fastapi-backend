from database import SessionLocal

# Dependency function to get a database session
def get_db():
    db = SessionLocal()  # Create a new database session
    try:
        yield db  # Yield the session to be used in the route handlers
    finally:
        db.close()  # Ensure the session is closed after use to free up resources