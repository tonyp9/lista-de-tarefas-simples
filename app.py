escolha = 0
# Função adicionar tarefa e escolha como uma variável acima, iniciando em 0
# Faltando função 5 para fazer
def adicionar_tarefa(tarefas,nome_tarefa):
    tarefa = {"nome": nome_tarefa, "completada": False}
    tarefas.append(tarefa)
    print(f'Tarefa "{nome_tarefa}" adicionada com sucesso')
    return
def ver_tarefas(tarefas):
    print("\nLista de tarefas:")
    for i, tarefa in enumerate(tarefas,start=1):
        if tarefa['completada'] == False:
            tarefa['completada'] = "Não"
        elif tarefa['completada'] == True:
            tarefa['completada'] = "Sim"
        print(f'{i}. Nome da tarefa: {tarefa['nome']}. Completada? {tarefa['completada']}')
# Função para atualizar o nome das tarefas se necessário
def atualizar_tarefa(tarefas,i,tarefa_atualizada):
        if i >= 1:
            ajuste_indice = i - 1
            tarefas[ajuste_indice]["nome"] = tarefa_atualizada
            print(f"Tarefa {i} atualizada para {tarefa_atualizada}")
            return
        else:
            print("Índice inválido!")
# Função para verificar se está vazio
def verifica_tarefas(tarefas):
    if tarefas == []:
        print("Nenhuma tarefa foi adicionada!")
        return True
    else:
        return False
def completar_tarefa(tarefas,indice):
    ajuste_indice = indice - 1
    tarefas[ajuste_indice]['completado'] = True
    print(f"Tarefa {ajuste_indice} marcado como concluído!")


     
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
    elif escolha == 3:
        if verifica_tarefas(tarefas):
            print("Por favor, adicione alguma tarefa primeiro")
        else:
            ver_tarefas(tarefas)
            indice_tarefa = int(input("Digite o número da tarefa que deseja atualizar: "))
            novo_nome = input("Digite o novo nome da tarefa: ")
            atualizar_tarefa(tarefas,indice_tarefa,novo_nome)
    elif escolha == 4:
        ver_tarefas(tarefas)
        indice_tarefa = int(input("Digite o número da tarefa que deseja completar: "))
        completar_tarefa(tarefas, indice_tarefa) 
    elif escolha == 6:
        print("Encerrando aplicativo...")