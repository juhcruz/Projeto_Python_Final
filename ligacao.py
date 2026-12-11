import mysql.connector
from mysql.connector import Error


def conectar():
    try:
        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="turma35",
        )
        return con
    except Error:
        return None