# bibliotecas da aplicaçao 
pip install fastapi uvicorn sqlalchemy passlib[crypt] python-jose[cryptography] python-dotenv python-multipart

# Executar a aplicaçao 
uvicorn main:app --reload

# module para migrarclasses para base de dados
pip install alembic
alembic init alembic

# configuraçoes alembic
no ficheiro alembic.init, alterar o caminho da base de dados(sqlalchemy.url)
no ficheiro env.py, importar a variavel base
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..")))

ainda no ficheiro env.py, antes da linha target_metadata:
from models import base
target_metadata = base.metadata


# Criar o ficheiro de migração
alembic revision --autogenerate -m "nome_migração"

# Executar a migraçao
alembic upgrade head