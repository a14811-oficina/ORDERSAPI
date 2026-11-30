from models import db
from sqlalchemy.orm import sessionmaker

def get_session():
    #abrir uma sessao
    session = sessionmaker(bind=db)
    session = Session()
    return session