import math

continuar = 's'

while continuar == 's':

    # Entrada do nome do aluno
    while True:
        nome = input('Qual o nome do aluno?: ').strip()

        if nome.replace(' ', '').isalpha():
            nome = nome.title()
            break

        else:
            print('\033[31mNome inválido. Não utilize números.\033[m')

    # Entrada da quantidade de notas
    while True:
        quantidade_notas = input('Quantas notas possui a prova?: ')

        if quantidade_notas.isdigit():
            quantidade_notas = int(quantidade_notas)

            if quantidade_notas > 0:
                break

            else:
                print('\033[31mDigite um número maior que zero.\033[m')

        else:
            print('\033[31mDigite apenas números inteiros.\033[m')

    # Entrada das notas
    soma = 0
    notas = []

    for contador in range(quantidade_notas):

        while True:
            nota = input(f'Digite a {contador + 1}ª nota: ').replace(',', '.')

            if nota.replace('.', '').isdigit():

                nota = float(nota)

                if 0 <= nota <= 10:
                    soma += nota
                    notas.append(nota)
                    break

                else:
                    print('\033[31mA nota deve estar entre 0 e 10.\033[m')

            else:
                print('\033[31mDigite apenas números válidos.\033[m')

    # Cálculo da média
    media = math.ceil((soma / quantidade_notas) * 2) / 2

    # Resultado final
    print('\n' + '=' * 40)

    print(f'''
Aluno: {nome}
Notas: {notas}
Média Final: {media}
''')

    continuar = input('Deseja continuar? (s/n): ').lower()

print('\nPrograma encerrado.')
