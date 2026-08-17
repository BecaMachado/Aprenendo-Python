#usando operadores artimeticos em strigns
variavel = input('Digite seu primeiro nome: ')

print(variavel * 5)
print(variavel + variavel)
print('Prazer em te conhecer, {}!'.format(variavel))
#aparacer em x caracteres
print('prazer em te conhecer, {:30}!'.format(variavel))
#aparecer em X caracteteres alinhados a esquerda
print('Prazer em te conhecer, {:<20}!'.format(variavel))
#aparecer em x caracteres alinhados a direita
print('Prazer em te conhecer, {:>20}!'.format(variavel))
#aparecer em x caracteres com alinhamento centralizado
print('Prazer em te conhecer, {:^20}!'.format(variavel))
#apareccer em x caracteres com alinhamento centralizado cercado de outro caracter definido
print('Prazer em te conhecer, {:*^20}!'.format(variavel))