# Faça um algoritimo que leia o preço de um produto e mostre o seu novo preço com 5% de desconto

n = float(input('Digite o valor do produto: '))
desconto = n - (n * 0.05)

print('O valor do produto com 5% de desconto é R$ {:.2f}'.format(desconto))
