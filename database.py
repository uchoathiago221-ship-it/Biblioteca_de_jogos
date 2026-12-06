import mysql.connector
from getpass import getpass

def conectar():
    senha = getpass("Senha do MySQL: ")
    return mysql.connector.connect(host = "localhost", user = "root", database = "Banco_de_jogos",password = senha)

def receber_jogo(nome,status,data_lancamento,plataforma,nota):
    conexao = conectar()
    cursor = conexao.cursor()

    j1 = "INSERT INTO jogos(nome_jogo,status,data_lancamento,plataforma,nota) VALUES(%s,%s,%s,%s,%s)"
    cursor.execute(j1, (nome,status,data_lancamento,plataforma,nota))
    conexao.commit()
    cursor.close()
    conexao.close()

def listar_jogos():
    conexao = conectar()
    cursor = conexao.cursor()

    sql = "SELECT * FROM jogos"
    cursor.execute(sql)
    jogos = cursor.fetchall()   # pega todos os resultados

    cursor.close()
    conexao.close()
    return jogos

def remover_jogo(id_jogo):
    conexao = conectar()
    cursor = conexao.cursor()
    j1 = "DELETE FROM jogos WHERE id_jogo = %s"
    cursor.execute(j1, (id_jogo,))
    conexao.commit()
    cursor.close()
    conexao.close()