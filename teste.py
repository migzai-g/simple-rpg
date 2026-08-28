tarefas = []


while True:
    print('1, 2, 3, 4')
    resposta = input('Digite "3" para parar: ')

    if resposta == '1':
        titulo = input('Digite o título da tarefa: ')
        nova_tarefa = {'titulo': titulo, 'concluida': False}
        tarefas.append(nova_tarefa)

    elif resposta == '2':
        for index, tarefa in enumerate(tarefas):
            print(index, tarefa)

    elif resposta == '3':   
        break

    elif resposta == '4':
        for index, tarefa in enumerate(tarefas):
                print(index, tarefa)
        indice = int(input('Qual tarefa foi concluída? '))
        tarefas[indice]['concluida'] = True


