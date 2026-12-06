from database import conectar

conectar()
print("Conectado!")

from database import receber_jogo

receber_jogo("elden ring", "jogando", "2022-02-25", "pc e Playstation 5", "8")
print("jogo cadastrado")