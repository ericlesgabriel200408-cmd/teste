#Notas de Alunos
while True:
        Nota1 = int(input('Digite a nota do Aluno: '))
        Nota2 = int(input('Digite a nota do Aluno: '))
        Media = (Nota1 + Nota2 / 2)
        if Media >= 7:
                print('Aluno Aprovado')   
        elif Media > 5 and Media < 6:
                print(' Aluno de Recuperação')
        else:
                print('Aluno Reprovado')