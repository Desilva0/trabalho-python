print(' Bem vindo a loja do Denílson Alves da Silva')

#menu que contem o pedido e a parcela
valorDoPedido = float(input('Digite a quantidade de pedidos que deseja fazer: '))
quantidadeParcelas = int(input('Digite a quantidade de parcelas que deseja efetuar: '))
juros = 0

# verifica se a quantidade de parcela está entre os intervalos e atribui os juros correspondentes
if quantidadeParcelas < 4:
    juros = 0 / 100

elif quantidadeParcelas >= 4 and quantidadeParcelas < 6:
    juros = 4 / 100

elif quantidadeParcelas >= 6 and quantidadeParcelas < 13:
    juros = 16 / 100

else:
    juros = 32 / 100

# pegam os valores obtidos e fazem as respectivas operações
valorDaParcela = (valorDoPedido * (1 + juros)) / quantidadeParcelas
valorTotalParcelado= valorDaParcela * quantidadeParcelas

# imprimem o valor total parcelado e o valor das parcelas
print(f'O valor das parcelas é de: {valorDaParcela:.2f}')
print(f'O valor total parcelado é de: {valorTotalParcelado}')