<<<<<<< HEAD

# Configuração dos BDs

#Conectando ao BD SQL
#SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root@127.0.0.1:3306/bdpos"

# Conenctando com o Mongo
##MONGO_DB_NAME = "vendas"
#MONGO_COLLECTION_NAME = "clientes"


import os

class Config:
    # PostgreSQL
    SQLALCHEMY_DATABASE_URI = os.getenv(

        'DATABASE_URL',
        'postgresql://postgres:admind@localhost:5432/bdpos'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # MongoDB
    MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
    MONGO_DB = os.getenv('MONGO_DB', 'vendas')
    MONGO_COLLECTION=('clientes')

=======

# Configuração dos BDs

#Conectando ao BD SQL
#SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root@127.0.0.1:3306/bdpos"

# Conenctando com o Mongo
##MONGO_DB_NAME = "vendas"
#MONGO_COLLECTION_NAME = "clientes"


import os

class Config:
    # PostgreSQL
    SQLALCHEMY_DATABASE_URI = os.getenv(

        'DATABASE_URL',
        'postgresql://postgres:admind@localhost:5432/bdpos'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # MongoDB
    MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
    MONGO_DB = os.getenv('MONGO_DB', 'vendas')
    MONGO_COLLECTION=('clientes')

>>>>>>> 943f817dda6d18a1369189a4ba8886c3621d4599
   