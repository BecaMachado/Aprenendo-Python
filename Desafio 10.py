# Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quatos dólares ela pode comprar (considerando o dolar a 3.27)

n = float(input('Digite o valor que você tem na carteira: '))
d = n / 3.27

print('O valor de R$ {} equivale à UU$ {:.2f} dólares'.format(n, d))