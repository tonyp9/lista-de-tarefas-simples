escolha = 0
# Função adicionar tarefa e escolha como uma variável acima, iniciando em 0
# F031
def adicionar_tarefa(tarefas,nome_tarefa):
    tarefa = {"nome": nome_tarefa, "completada": False}
    tarefas.append(tarefa)
    print(f'Tarefa "{nome_tarefa}" adicionada com sucesso')
    return
def ver_tarefas(tarefas):
    print("\nLista de tarefas:")
    for i in tarefas:
        # Função para pegar tarefas que foram concluídas ou não
        if i['completada'] == False:
            completada = "Não"
        else:
            completada = "Sim"
        print(f"Nome da tarefa: {i['nome']}, Concluída? {completada}")
tarefa = {}
tarefas = []
while escolha != 6:
    print("\n Menu Gerenciador de tarefas:")
    print("1. Adicionar tarefa")
    print("2. Ver tarefas")
    print("3. Atualizar tarefas")
    print("4. Completar tarefas")
    print("5. Deletas tarefas completadas")
    print("6. Sair do aplicativo")

    escolha = int(input("Digite sua escolha: "))

    if escolha == 1:
        nome_tarefa = input("Digite o nome da tarefa: ")
        adicionar_tarefa(tarefas,nome_tarefa)
    elif escolha == 2:
        ver_tarefas(tarefas)
    elif escolha == 6:
        print("Encerrando aplicativo...")