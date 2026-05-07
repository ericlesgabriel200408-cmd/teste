peso = float(input('Digite o seu Peso: '))
altura = float(input(' Digite a sua Altura: '))

# Aqui os valores refente a (abaixo do peso até obesidade morbida), dei uma olhada na tabela de clasificação de IMC,
# para verificar valores para facilitar visualmente.

op = (peso / (altura ** 2))
if op < 18.5:
    print('Abaixo do peso')
elif op >= 18.5 and op < 25:
    print('Peso ideal')
elif op >= 25 and op < 30:
    print('Sobrepeso')
elif op >= 30 and op < 40:
    print('Obesidade')     
else:    print('Obesidade mórbida')
