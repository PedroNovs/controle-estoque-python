estoque = {'parafuso': 70 , 'manta': 160 , 'pneu': 80, 'forro': 95 , 'teto': 150}
historico = []

#FUNÇÕES ======

def consultar_estoque(estoque):
    print(f'Consultando estoque ...\n{estoque}')

def consultar_item(estoque,nomepecas):
    print(f'Tem:{estoque[(nomepecas)]} unidades')

def retirar_pecas(estoque,nomepecas, qntpecas):
    estoque[(nomepecas)] -= qntpecas

def repor_pecas(estoque,nomepecas,qntpecas):
    estoque[(nomepecas)] += qntpecas

def relatorio(estoque):
    print(f'-------------------RELATORIO FINAL-------------------\n')
    for nome, quantidade in estoque.items():
        print(f'{nome}: {quantidade} unidades')
        if estoque[nome] < 10:
            print(f'ATENÇÃO: Pouco {nome} no estoque')

def verificar_disponibilidade(estoque,nomepecas,qntpecas):
    if qntpecas > estoque[nomepecas]:
        return False
    else:
        return True

def estoque_baixo(estoque):
    lista_baixo = [nomepecas for nomepecas,qntpecas in estoque.items() if qntpecas <= 50]
    if lista_baixo == []:
        print('Nenhuma peça com estoque baixo')
    else:
        print(f'Pecas com estoque baixo : {lista_baixo}')

def peca_nova(estoque,nomepecas):
    if nomepecas not in estoque:
        print('Não temos esse item em estoque')
        while True:   
            adicionar_peca = input(str('Deseja adicionar essa peça ao estoque? [ sim / não ]')).lower().strip()
            if adicionar_peca == 'sim':
                    estoque[nomepecas] = 0
                    print('Peça adicionada ao estoque')
                    break
            elif adicionar_peca in ['nao', 'não']:
                return True
            else:
                print('Digite apenas sim ou não')
                continue
    else:
        consultar_item(estoque,nomepecas)
        return False
        
while True:
    nomepecas = str(input('Nome da peça:')).lower().strip()
    if nomepecas == 'stop':
        break
    if nomepecas == '':
        print('Digite o nome de uma peça')
        continue
    if peca_nova(estoque,nomepecas):
        continue
    while True: 
        operacao = str(input('Deseja retirar ou repor peças?')).lower().strip()
        if operacao in ['retirar','repor']:
            break
        else:
            print('Digite apenas: (retirar / repor)')
    while True:
        try:
            qntpecas = int(input('Quantidade de peças:'))
            if qntpecas > 0:
                break
            print('Quantidade inválida! Digite um número maior que zero.')
        except ValueError:
            print('Digite apenas números!')
    if operacao == 'retirar':
        if verificar_disponibilidade(estoque,nomepecas,qntpecas):
                retirar_pecas(estoque,nomepecas,qntpecas)
                print('Peças retiradas do estoque')
                historico.append(f'{nomepecas} - {operacao} - {qntpecas} unidades')
        else:
            print('Estoque insulficiente')
    elif operacao == 'repor':
        repor_pecas(estoque, nomepecas, qntpecas)
        print('Peças adicionas ao estoque')
        historico.append(f'{nomepecas} - {operacao} - {qntpecas} unidades')
    else:
        print('Operação inválida')

print('----------------------------PROGRAMA ENCERRADO----------------------------')
relatorio(estoque)
estoque_baixo(estoque)
print('--------------------------HISTÓRICO DE MOVIMENTAÇÃO-----------------------------')
for registros in historico:
    print(registros)

#APRENDENDO