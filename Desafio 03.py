#Desafio: Pedir ao usuário e tentar realizar a soma dos mesmos.
#Obs: Não havia sido ensinado a conversão, o desafio seria pesquisar na internet e realizar o cálculo através da pesquisa realziada

n1 = int(input('Digite qualquer número:'))
n2 = int(input('Digite outro número: '))
resultado = (n1+n2)

#print('A soma entre', n1, 'e', n2, 'vale', resultado)

#Realizando o mesmo processo mas com {} para utilização de métodos
print('A soma entre {} e {}, vale {}'.format(n1, n2, resultado))