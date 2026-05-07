# Aqui fizemos um visor para facilitar a interpretação

print(' 1 - Escriturário ')
print(' 2 - Secretária ')
print(' 3 - Caixa ')
print(' 4 - Gerente ')
print(' 5 - Diretor ')
# Abaixo colocamos um loop para facilitar o uso sequêncial após escolha
while True:
    cargo = int(input(' Digite um número para escolher o cargo: '))
    
    if cargo == 1:
        print('Escriturário')
        
    elif cargo == 2:
        print('Secretária')
    elif cargo == 3:
        print('Caixa')
    elif cargo == 4:
        print('Gerente')
    elif cargo == 5:
        print('Diretor')
    else:
        print('opção inexitente.')

