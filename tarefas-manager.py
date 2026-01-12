import mysql.connector

conexao = mysql.connector.connect (
    host = "localhost",
    user = "root",
    database = "gestortarefas",
    port = "3310"
)

cursor = conexao.cursor(buffered=True)
cursor.execute("SELECT indice, nome, responsavel, prazo, urgente FROM tarefas limit 1")
resultado = cursor.fetchone()

if resultado is None:
    indice = 0
    nome = ""
    responsavel = ""
    prazo = 0
    urgente = ""

while True:
    print("[1] - Criar tarefa")
    print("[2] - Excluir tarefa")
    print("[3] - Ver tarefas")
    print("[4] - Sair")
    escolha = int(input("Digite aqui sua opção: "))
    print("")

    if escolha == 4:
        break

    elif escolha == 3:
        cursor.execute("SELECT indice, nome, responsavel, prazo, urgente FROM tarefas")
        tarefas = cursor.fetchall()

        if len(tarefas) == 0:
            print("Ainda não há tarefas.")
            print("")

        else:
            for tarefa in tarefas:
                print(f'Tarefa "{tarefa[1]}" de {tarefa[2]}.')

                if tarefa[3] > 1:
                    print(f"Prazo: {tarefa[3]} dias.")

                else:
                    print(f"Prazo: {tarefa[3]} dia.")

                print(f"Indíce = {tarefa[0]}.")
                
                if tarefa[4] == "s":
                    print("Tarefa urgente.")
                print("")

    elif escolha == 2:
        tarefa_excluir = int(input(("Digite o indice da tarefa que deseja excluir: ")))

        sql = f"SELECT nome FROM tarefas WHERE indice = {tarefa_excluir}"
        cursor.execute(sql)
        resultado = cursor.fetchone()

        if resultado is None:
            print(f"Nenhuma tarefa encontrada com o indice {tarefa_excluir}")
            
        else:
            nome_tarefa = resultado[0]
            print(f"Tarefa {nome_tarefa} excluída com sucesso!")
            print("")
            cursor.execute(f"DELETE FROM tarefas WHERE indice = {tarefa_excluir}")
            conexao.commit()

    elif escolha == 1:
        cursor.execute("SELECT MAX(indice) FROM tarefas")
        resultadoIndice = cursor.fetchone()
        ultimo_indice = resultadoIndice[0]

        if ultimo_indice is None:
            indice = 1

        else:
            indice = ultimo_indice + 1
    
        nome = input("Digite o nome da tarefa: ")
        responsavel = input("Digite o responsável pela tarefa: ")
        prazo = int(input("Digite o prazo (EM DIAS) da tarefa: "))
        urgente = input("Tarefa urgente? Digite S/N: ")

        sql = f"""
        INSERT INTO tarefas (indice, nome, responsavel, prazo, urgente)
        VALUES ({indice}, '{nome}', '{responsavel}', {prazo}, "{urgente}")
        """

        cursor.execute(sql)
        conexao.commit()

    else:
        print("Escolha inválida.")
        print("")

cursor.close()
conexao.close()
