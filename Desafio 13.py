# Faça um lagoritmo que leia o salário de um funcionário e mostre o seu novo salário, com 15% de aumento

salario = float(input('Digite o salário do funcionário: '))
aumento = salario * 15 / 100
novosalario = salario + aumento

print('O aumento de 15% sobre o salário de R${}, equivale a R${:.2f}. Portanto, o novo salário será de R${:.2f}'.format(salario, aumento, novosalario))