#Desafio: solicitar separadamente os dados da data de nascimneto do usuário e exibir formatado como data.
#EXTRA: Realizei o calculo para informar a possível data de nascimento também.
dia = int(input('Que dia você nasceu?'))
mes = int(input('Qual o seu mês de nascimento?'))
ano = int(input('Em que ano você nasceu?'))
print('Você nasceu em', dia, 'de', mes, 'de', ano, 'e você tem', 2026 - ano, 'anos de idade')
