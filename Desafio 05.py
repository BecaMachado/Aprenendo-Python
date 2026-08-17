#Faça um programa que leia um numero inteiro e mostre na tela o seu sucessor e o seu antecessor

n = int(input('Digite um número inteiro: '))
a = n - 1
s = n + 1
print('O antecessor do número {} é igual a {} e o seu sucessor é igual a {} '.format(n,a,s))

#ou

#Faça um programa que leia um numero inteiro e mostre na tela o seu sucessor e o seu antecessor

n = int(input('Digite um número inteiro: '))
print('O antecessor do número {} é igual a {} e o seu sucessor é igual a {} '.format(n,n-1,n+1))