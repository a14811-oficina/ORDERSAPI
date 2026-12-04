from models import db
from sqlalchemy.orm import sessionmaker

def get_session():
    #abrir uma sessao
    session = None
    try:
        Session = sessionmaker(bind=db)
        session = Session()
        yield session # generator
    finally:
        if session is not  None: 
            session.close()