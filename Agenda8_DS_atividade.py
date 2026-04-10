funcionarios = int(input('Digite a quantidade de funcionários: '))
notas_excelentes = 0
notas_ruins = 0
notas_medias = 0


for i in range(funcionarios):
    nomes= input('Digite seu nome: ')
    idade = int(input('Digite sua idade: '))
    while True:
        notas = int(input('Digite sua nota do atendimento, sendo 1: EXCELENTE, 2: BOM, 3: RUIM. '))
        if notas == 1:
            notas_excelentes += 1
            break
        elif notas == 3:
            notas_ruins += 1
            break
        elif notas == 2:
            notas_medias += 1
            break
        else:
            print('Essa opção não existe, por favor, refaça a pesquisa.')
print(f'Quantidade de notas excelentes: {notas_excelentes}')
print(f'Quantidade de notas ruins: {notas_ruins}')
print(f'Quantidade de notas médias: {notas_medias}')
