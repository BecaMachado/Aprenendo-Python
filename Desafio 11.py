# Faça um programa que leia a altura e a largura de uma parede em metros, calcule a sua area e a quantidade necessária de tinta para pintá-la, sabendo que cada litro de tinta printa uma area de 2m².

a = float(input('Digite a altura da parede em metros: '))
l = float(input('Digite a largura da parede em metros: '))
area = a * l
litro = area / 2

print('Para pintar a parede que mede {} de altura por {} de largura, contendo uma área total de {} m², serão necessários {} litros de tinta.'.format(area, l, area, litro))