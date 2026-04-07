# Configurar o alembic

# instalar a bblioteca
# pip install sqlalchemy 
# pip install alembic

# no terminal inicie o alembic
# python -m alembic init alembic 

# configurando a conexao com o db
# -----------------------------------


# abra o arquivo alembic.ini 
# e procure a linha com essa informação:
# sqlalchemy.url = driver://user:pass@localhost/dbname
# altere para:
# sqlalchemy.url = sqlite:///escola.db



# conectando o alembic ao sqlalchemy
# ------------------------------------------


# abre o arquivo:
# alembic/env.py
# importe a Base no arquivo env.py
# from models import Base
# encontre a linha com:
# target_metadata = None
# e altere para:
# target_metadata = Base.metadata


# criando as migrações - qualquer alteração do banco
# ------------------------------------

# no terminal rodar o comando:
# python -m alembic revision --autogerenate -m "criando as tabelas"
# depis rodar o comando 

# para executar as alterações no banco rode o comando:
# python -m alembic upgrade head







