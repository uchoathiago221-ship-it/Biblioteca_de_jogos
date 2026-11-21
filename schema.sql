CREATE database IF NOT EXISTS Banco_de_jogos;
use Banco_de_jogos;

CREATE TABLE jogos(
    ID_jogo int primary key AUTO_INCREMENT,
    nome_jogo varchar(100) NOT NULL,
    plataforma varchar(100) NOT NULL,
    status varchar(100) NOT NULL CHECK(status in ('zerado','jogando','quero jogar')),
    nota int check (nota between 0 and 10),
    data_lancamento DATE
);