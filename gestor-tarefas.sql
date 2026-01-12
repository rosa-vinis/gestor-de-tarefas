CREATE database IF NOT EXISTS GESTORTAREFAS;

USE gestortarefas;

create table tarefas (
	indice tinyint,
	nome varchar(30),
    responsavel varchar(30),
    prazo tinyint,
    urgente char(1)
);
