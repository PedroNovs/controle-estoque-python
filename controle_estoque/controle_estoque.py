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
    lista_baixo = [nomepecas for nomepecas,qntpecas in estoque.items() if qntpecas < 50]
    if lista_baixo == []:
        print('Nenhuma peça com estoque baixo')
    else:
        print(f'Pecas com estoque baixo : {lista_baixo}')

while True:
    nomepecas = str(input('Nome da peça:')).lower().strip()
    if nomepecas == 'stop':
        break
    if nomepecas not in estoque:
        print('Não temos esse item em estoque')
    else:
        consultar_item(estoque,nomepecas)
        operacao = str(input('Deseja retirar ou repor peças?')).lower().strip()
        if operacao not in ['retirar','repor']:
            print('Digite apenas: (retirar / repor)')
            continue
        try:
            qntpecas = int(input('Quantidade de peças:'))
        except ValueError:
            print ('Digite apenas números!')
            continue
        if qntpecas <= 0:
            print('Quantidade inválida')
        elif operacao == 'retirar':
            if verificar_disponibilidade(estoque,nomepecas,qntpecas):
                    retirar_pecas(estoque,nomepecas,qntpecas)
                    print('Peças retirada do estoque')
                    historico.append(f'{nomepecas} - {operacao} - {qntpecas} unidades')
            else:
                print('Estoque Insulficiente')
        elif operacao == 'repor':
            repor_pecas(estoque, nomepecas, qntpecas)
            print('Peças adicionas ao estoque')
            historico.append(f'{nomepecas} - {operacao} - {qntpecas} unidades')
        else:
            print('Operação inválida')

print('----------------------------PROGRAMA ENCERRADO----------------------------')
consultar_estoque(estoque)
estoque_baixo(estoque)
print('--------------------------HISTÓRICO DE MOVIMENTAÇÃO-----------------------------')
for registros in historico:
    print(registros)

#APRENDENDO