print('Bem-vindo a loja de marmitas do Denílson Alves da Silva')

# menu de cardapio
print('Cardápio')
print('Tamanho: P, M, G')
print('Bife acebolado (BA)\n R$ 16,00\n R$ 18,00\n R$ 22,00')
print('Filé de frango (FF)\n R$ 15,00\n R$ 17,00\n R$ 21,00')

# valor base
valorTotal = 0
# perguntam o sabor e tamanho e repetem se não forem os sugeridos
while True:
    sabor = input('Digite o sabor desejado (BA/FF): ').upper()
    if sabor != 'BA' and sabor != 'FF':
        print('Sabor inexistente, tente novamente')
        continue

    tamanho = input('Digite o tamanho desejado (P/M/G): ').upper()
    if tamanho != 'P' and tamanho != 'M' and tamanho != 'G':
        print('Tamanho inexistente, tente novamente')
        continue

# verifica se o sabor  é "BA" e atribui o valor conforme o tamanho desejado
    if sabor == 'BA':
        if tamanho == 'P':
            valor = 16.00

        elif tamanho =='M':
            valor = 18.00

        elif tamanho == 'G':
            valor = 22.00


# verifica se o sabor  é "FF" e atribui o valor conforme o tamanho desejado
    elif sabor == 'FF':
        if tamanho == 'P':
            valor = 15.00

        elif tamanho == 'M':
            valor = 17.00

        elif tamanho == 'G':
            valor = 21.00

# soma o valor base com o novo valor e acumula
    valorTotal += valor

# verifica se o  usuário deseja algo a mais se não finaliza o código e mostra o valor acumulado
    pergunta = input('Deseja algo a mais? S/N: ').upper()
    if pergunta == 'S':
        continue
    else:
        print(f'O valor total do pedido é de R$ {valorTotal:.2f}')
        break
