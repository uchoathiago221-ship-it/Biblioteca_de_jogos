import mysql.connector
from getpass import getpass

def conectar():
    senha = getpass("Senha do MySQL: ")
    return mysql.connector.connect(host = "localhost", user = "root", database = "Banco_de_jogos",password = senha)
    




