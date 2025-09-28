from zlib import DEF_BUF_SIZE

import mysql.connector
from dotenv import load_dotenv
import os
load_dotenv()
def create_connection():
    try:
        connection = mysql.connector.connect(
        host = os.getnev("DB_HOST"),
        user = os.getnev("DB_HOST"),
        password = os.getnev("DB_PASSWORD"),
        database = os.getnev ("DB_NAME")
        )
        if connection.is_connected():
            print("Connected to MySQL server")
            return connection
    except:
        print("Error while connecting to MySQL")
        return None

def save_weather():
    try:
        conn = create_connection()
        cursor = conn.cursor()
        query = """
            INSERT INTO odczyty (temperatura, odczuwalna, opis, wiatr, wilgotnosc, miejsce, czas )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        values = (data["temperature"],
                  data["feels_like"],
                  data["description"],
                  data["wind_speed"],
                  data["humidity"],
                  data["place"],
                  data["timestamp"]

                  )
        cursor.execute(query, values)
        conn.commit()
        conn.close()
        print("Zapisano odczyt do bazy")

    except Exception as e:
        print(e)
def read_all(conn):
    cursor = conn.cursor(dictionary=True)
    query = "SELECT * FROM odczyty"
    cursor.execute(query)
    results = cursor.fetchall()
    for result in results:
        print(result)