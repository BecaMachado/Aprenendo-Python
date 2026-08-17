#Fazer um programa que leia um input inserido e mostre o seu tipo e todas as informações possíveis sobre ele

variavel = input('Digite uma variavel: ')
print(variavel)
print('O tipo da variavel é', type(variavel))
print('É número?', variavel.isnumeric())
print('É texto?', variavel.isalpha())
print('É alfanumerico?', variavel.isalnum())
print('É apenas em letra maiúscula?', variavel.isupper())
print('É apenas em letra minuscula?', variavel.islower())
print('Está captalizada?', variavel.istitle()) #letras iniciadas em maiúsculas