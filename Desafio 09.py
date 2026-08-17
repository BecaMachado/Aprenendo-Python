#Faça um programa que leia um numero qualquer e mostre na tela a sua tabuada

n = int(input('Digite um numero inteiro: '))
n1 = n * 1
n2 = n * 2
n3 = n * 3
n4 = n * 4
n5 = n * 5
n6 = n * 6
n7 = n * 7
n8 = n * 8
n9 = n * 9
n10 = n * 10

print('A tabuada de {}, equivale a:\n'.format (n),
    '{} * 1 = {}\n'.format(n, n1),
    '{} * 2 = {}\n'.format(n, n2),
    '{} * 3 = {}\n'.format(n, n3),
    '{} * 4 = {}\n'.format(n, n4),
    '{} * 5 = {}\n'.format(n, n5),
    '{} * 6 = {}\n'.format(n, n6),
    '{} * 7 = {}\n'.format(n, n7),
    '{} * 8 = {}\n'.format(n, n8),
    '{} * 9 = {}\n'.format(n, n9),
    '{} * 10 = {}\n'.format(n, n10)
    )