#Crie um algoritmo que mostre o seu dobro, triplo e raiz quadrada

n = int(input('Digite um número inteiro: '))
d = n * 2
t = n * 3
r = pow(n, (1/2)) #pow é a função para calcular raiz quadrada
print('O dobro do numero {}, é igual a {}, seu triplo equivale a {} e a sua raiz quadrada é igual a {:.0f}'.format(n, d, t, r))

#ou
n = int(input('Digite um número inteiro: '))
print('O dobro do numero {}, é igual a {}, seu triplo equivale a {} e a sua raiz quadrada é igual a {:.0f}'.format(n, (n*2), (n*3), (n ** (1/2))))