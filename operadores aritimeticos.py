#calculando com operadores aritimeticos


n1 = int(input('Digite um numero: '))
n2 = int(input('Digite outro numero: '))
n3 = int(input('Digite outro numero: '))
soma = n1 + n2
subtracao = n1 - n2
expressao = n1 + n2 * n3
potencia = n1 ** n2
divint = n1 // n2
divisao = n1 / n2
resto = n1 % n2
multiplicacao = n1 * n3
expressaoprecedencia = (n1 + n2) * n3
raizquadrada = n1**(1/2)
raizcubica = n1**(1/3)

print('A soma de {} + {}, é igual a  {}'.format(n1, n2, soma))
print('A subtração de {} - {}, é igual a {}'.format(n1, n2, subtracao))
print('A expressão: {} + {} * {}, é igual a {}'.format(n1, n2, n3, expressao))
print('A potencia de: {} elevado a {}, é igual a {}'.format(n1, n2, potencia))
print('A divisão inteira de {} // {}, é igual a {}'.format(n1, n2, divint))
print('A divisão real de {} / {}, é igual a {}'.format(n1, n2, divisao))
print('A divisão real de {} / {}, é igual a {:.3}'.format(n1, n2, divisao)) #formatado para duas casas decimais
print('O resto de {} / {} é igual, a: {}'.format(n1, n2, resto))
print('A multiplicação de {} * {}, é igual a {}'.format(n1, n2, multiplicacao))
print('A expressão: ({} + {}) * {}, é igual a {}'.format(n1, n2, n3, expressaoprecedencia))
print('A raiz quadrada de {}, é igual a {}'.format(n1, raizquadrada))
print('A raiz cúbica de {}, é igual a {}'.format(n1, raizcubica))
print('\nA soma é igual a {}.\n A subtração é igual a {} \n A potencia é igual a {} \n A raiz quadrada é igual a {}'.format(soma, subtracao, potencia, raizquadrada))
