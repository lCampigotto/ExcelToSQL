import dotenv as denv
import os
import sqlalchemy as sqla

denv.load_dotenv()

usuario = os.getenv("DB_USER")
senha = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST")
porta = int(os.getenv("DB_PORT"))
banco = os.getenv("DB_NAME")

url = sqla.URL.create(
    drivername="postgresql+psycopg2",
    username=usuario,
    password=senha,
    host=host,
    port=porta,
    database=banco
)

engine = sqla.create_engine(url)

with engine.connect() as connection:
    result = connection.execute(sqla.text("SELECT 1"))
    for row in result:
        print(row[0])