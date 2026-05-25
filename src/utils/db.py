from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from .settings import settings  
from src.utils.settings import settings    

Base = declarative_base()
engine = create_engine(settings.DB_CONNECTION)  # ✅ updated
LocalSession = sessionmaker(bind=engine)

def get_db():
      session = LocalSession()
      try:
            yield session
      finally:
            session.close()