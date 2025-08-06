# db.py
import databases
import sqlalchemy

DATABASE_URL = "sqlite+aiosqlite:///./books.db"

database = databases.Database(DATABASE_URL)
metadata = sqlalchemy.MetaData()

# Only needed once to initialize DB schema
engine = sqlalchemy.create_engine("sqlite:///./books.db", connect_args={"check_same_thread": False})
