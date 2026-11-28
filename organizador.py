# Lista para armazenar as tarefas
tarefas = []

opcao = ""

while opcao != "5":

  print("=====ORGANIZADOR DE TAREFAS=====")
  print("1- Cadastrar tarefa")
  print("2- Listar tarefas")
  print("3- Concluir tarefas")
  print("4- Ver progresso")
  print("5- Sair")

  opcao = input("Escolha uma opção: ")

  if opcao == "1":
    nome_tarefa = input("Digite a tarefa: ")
    materia = input("Digite a matéria: ")

    tarefa = {
        "nome": nome_tarefa,
        "materia": materia,
        "concluida": False
    }

    tarefas.append(tarefa)

    print("Tarefa cadastrada com sucesso!")


  elif opcao == "2":
        # Listagem de tarefas
    print("===== MINHAS TAREFAS =====")

    contador = 1

    for tarefa in tarefas:
        print(contador, "-", tarefa["nome"])
        print("Matéria:", tarefa["materia"])

        if tarefa["concluida"] == False:
            print("Status: Pendente")
        else:
            print("Status: Concluída")

        contador += 1
        print()
          
  elif opcao == "3":
        # Concluir tarefa
      
    print("===== CONCLUIR TAREFA =====")

    contador = 1

    for tarefa in tarefas:
        print(contador, "-", tarefa["nome"])
        contador += 1

    numero_tarefa = int(input("Digite o número da tarefa que deseja concluir: "))

    contador = 1
    encontrou = False

    for tarefa in tarefas:
        if contador == numero_tarefa:
            tarefa["concluida"] = True
            encontrou = True
            print("Tarefa concluída com sucesso!")

        contador += 1

    if encontrou == False:
        print("Número de tarefa inválido!")

  elif opcao == "4":
        # Ver progresso
      total = len(tarefas)
      concluidas = 0

      for tarefa in tarefas:
         if tarefa["concluida"] == True:
            concluidas += 1

      pendentes = total - concluidas

      print("===== PROGRESSO DOS ESTUDOS =====")
      print("Total de tarefas:", total)
      print("Tarefas concluídas:", concluidas)
      print("Tarefas pendentes:", pendentes)

      if total > 0:
        porcentagem = (concluidas / total) * 100
        print("Progresso:", porcentagem, "%")
      else:
        print("Você ainda não cadastrou tarefas.")

  elif opcao == "5":
        print("Encerrando o programa...")

  else:
        print("Opção inválida!")
