import psycopg2
from psycopg2 import sql,OperationalError
from psycopg2 import OperationalError

import os
from dotenv import load_dotenv
load_dotenv()
conn=None
# function to connect to the database
def get_db_connection():
    try:
        conn=psycopg2.connect(
            host=os.getenv('HOST'),
            database=os.getenv('DATABASE'),
            user=os.getenv('USER'),
            password=os.getenv('PASSWORD'),
            port=os.getenv('PORT')
        )
        print("Connection to postgressSQL DB succesful")
        return conn
    except OperationalError as e:
        print(f"Error '{e}' occured")
        return None
    # finally:
        # if connection is not None:
        #     connection.close()

get_db_connection()
