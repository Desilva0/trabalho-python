print('Bem vindo a fábrica de roupas do Denílson Alves da Silva')
# menu inicial
print('escolha o seu modelo de roupa desejado:')
print('Camiseta Manga Curta Simples (MCS): R$ 1,80')
print('Camiseta Manga Longa Simples (MLS): R$ 2,10')
print('Camiseta Manga Curta Com Estampa (MCE): R$ 2,90')
print('Camiseta Manga Longa Com Estampa (MLE): R$ 3,20')

# função onde o modelo é  escolhido com base nas sugestões, caso contrário retorna ao ínicio
def escolha_modelo():
    while True:
        mod = input('Qual modelo você deseja comprar(MCS/MLS/MCE/MLE)? ').upper()
        if mod not in('MCS','MLS','MCE','MLE'):
            print('modelo inexistente, tente novamente...')
            continue
        elif  mod == 'MCS':
            return 1.80
        elif mod == 'MLS':
            return 2.10
        elif mod == 'MCE':
            return 2.90
        elif mod == 'MLE':
            return 3.20

# função onde o número de camisetas é  escolhido com base nas sugestões, caso contrário retorna ao ínicio
def num_camisetas():
    while True:
         try:
             num = int(input('quantas unidades você deseja comprar? '))
         except:
             print('O valor informado não é númerico')
             continue

# verifica se a quantidade está entre o  intervalo e aplica os descontos
         if num < 20:
             return num

         elif num >= 20 and num < 200:
             qtd = num - (num * (5 / 100))
             return qtd

         elif num >= 200 and num < 2000:
             qtd = num - (num * (7 / 100))
             return qtd

         elif num >= 2000 and num <= 20000:
             qtd = num - (num * (12 / 100))
             return qtd

# caso o número seja  maior que 20000 volta ao ínicio
         else:
             print('Infelizmente não aceitamos pedidos nessa quantidade')
             continue

# verifica se o frete está entre "1,2,3" e retorna o valor correspondente
def frete():
    while True:
        fret = input('Você deseja um adicional de frete ? \n1 - transportadora -R$ 100,00 \n2 - sedex -R$ 200,00 \n0 - retirar na fábrica -R$ 0,00 \n>> ')
        if fret == '1':
            return 100

        elif fret == '2':
            return 200

        elif fret == '0':
            return 0

# caso "1,2,3" não forem selecionados dá erro e retorna ao inicio
        else:
            print('não existe essa opção de frete')
            continue

    #PROGRAMA PRINCIPAL

# pega à funcão definida e atribui a uma váriavel
modelo = escolha_modelo()
num = num_camisetas()
frete1 = frete()

# calcula os valores e entrega os resultados
total = (modelo * num) + frete1

# imprime o valor total, o modelo, a quantidade e o frete
print(f'O valor total é de: {total} (modelo: {modelo} * quantidade(com desconto)):{num} + frete:{frete1}')


