# Escreva um programa que leia um valor em metros e exiba convertido em cetímetro e milímetros

n = int(input('Digite um numero inteiro: '))
c = n * 100 #centimetros
m = n * 1000 #militmetros

print('Os centimetros de {} equivale a {} e os milímetros equivalem a {}'.format(n, c, m))