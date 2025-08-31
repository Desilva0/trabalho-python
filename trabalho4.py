print('Seja bem-vindo ao software de gerenciamento de Denílson Alves da Silva')

# lista vazia e à baixo define a variável id_global
lista_funcionarios = []
id_global = 5205769

# função onde o funcionário é cadastrado
def cadastrar_funcionario(id):
    print(id_global)
    nome = input('digite o seu nome: ')
    setor = input('digite qual o seu setor: ')
    salario = float(input('digite quanto você ganha: '))

# dicionário e uma copia da lista  vazia
    funcionario = {'id':id, 'nome':nome, 'setor':setor, 'salario':salario}
    lista_funcionarios.append(funcionario.copy())

# função onde o funcionário é consultado com base nas opções caso contrário volta ao ínicio
def consultar_funcionarios():
    while True:
        print('Digite a opção desejada \n1-Consultar Todos \n2-Consultar por Id \n3-Consultar por Setor \n4-Retornar ao menu): ')
        consulta = input('>>  ')

        # opção 1 busca por todos os funcionários
        if consulta == '1':
            for funcionario in lista_funcionarios:
                for chave in funcionario:
                    print(f'{chave}: {funcionario[chave]}')

# opção 2 que busca pelo id
        elif  consulta == '2':
            id_consulta = int(input('Digite o id a ser buscado: '))
            for funcionario in lista_funcionarios:
                if funcionario['id'] == id_consulta:
                    for chave in funcionario:
                        print(f'{chave}: {funcionario[chave]}')
                        # talves break

# opção 3 que busca pelo setor
        elif consulta == '3':
            setor_consulta = input('Diga o setor a ser buscado: ')
            for funcionario in lista_funcionarios:
                if funcionario['setor'] == setor_consulta:
                    for chave in funcionario:
                        print(f'{chave}: {funcionario[chave]}')

# opção 4 que volta ao menu principal
        elif consulta == '4':
            return

# erro e volta ao ínicio
        else:
            print('Opção inválida!')

# função onde o funcionário é removido pelo id
def remover_funcionario():
    while True:
        id_consulta = int(input('Digite o id a ser removido: '))
        for funcionario in lista_funcionarios:
            if funcionario['id'] == id_consulta:
               lista_funcionarios.remove(funcionario)

# caso o id não exista retorna ao ínicio
               return
        print('ID inválido')

    # CÓDIGO PRINCIPAL :

# menu no código principal onde as funções são atribuidas a "opc" "1,2,3" e "4" encerra o programa
while True:
    print('MENU PRINCIPAL\n')
    print('1. Cadastrar Funcionário \n2. Consultar Funcionário \n3. Remover Funcionário \n4. Encerrar Programa')
    opc = input('>> ')
    if opc == '1':
        print('MENU DE CADASTRO')
        cadastrar_funcionario(id_global)
        id_global += 1

    elif opc == '2':
        print('MENU DE CONSULTA DE FUNCIONÁRIO')
        consultar_funcionarios()

    elif opc =='3':
        print('MENU DE REMOÇÃO DE FUNCIONÁRIO')
        remover_funcionario()

    elif opc == '4':
        print('saindo...')
        break

# caso "1,2,3,4" não forem selecionadas volta ao ínicio do menu principal
    else:
        print('opção inválida')