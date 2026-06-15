import os

import pyodbc
from dotenv import load_dotenv

load_dotenv()

server = os.getenv("DB_HOST", r".\SQLEXPRESS")
driver = os.getenv("DB_DRIVER", "ODBC Driver 18 for SQL Server")
database = os.getenv("DB_NAME", "SustainableBridge")
connection_string = (
    f"DRIVER={{{driver}}};SERVER={server};DATABASE=master;"
    "Trusted_Connection=yes;Encrypt=no;TrustServerCertificate=yes"
)

with pyodbc.connect(connection_string, autocommit=True) as connection:
    cursor = connection.cursor()
    if cursor.execute("SELECT DB_ID(?)", database).fetchone()[0] is None:
        safe_name = database.replace("]", "]]" )
        cursor.execute(f"CREATE DATABASE [{safe_name}]")
        print(f"Created SQL Server database: {database}")
    else:
        print(f"SQL Server database already exists: {database}")
