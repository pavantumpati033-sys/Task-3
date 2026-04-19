import mysql.connector


def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="9177664856@25035",
        database="feedback_db1"
    )















