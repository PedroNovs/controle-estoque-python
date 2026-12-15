def consultar_estoque(estoque):
    return estoque

def consultar_item(estoque,nomepecas):
    return estoque[nomepecas]

def retirar_pecas(estoque,nomepecas, qntpecas):
    estoque[nomepecas] -= qntpecas

def repor_pecas(estoque,nomepecas,qntpecas):
    estoque[nomepecas] += qntpecas

def relatorio(estoque):
    print(f'-------------------RELATORIO FINAL-------------------\n')
    for nome, quantidade in estoque.items():
        print(f'{nome}: {quantidade} unidades')


def verificar_disponibilidade(estoque,nomepecas,qntpecas):
    return qntpecas <= estoque[nomepecas]

def estoque_baixo(estoque):
    return [nomepecas for nomepecas,qntpecas in estoque.items() if qntpecas <= 50]
    
def peca_nova(estoque,nomepecas):
    if nomepecas not in estoque:
        print('Não temos esse item em estoque')
        while True:   
            adicionar_peca = input(str('Deseja adicionar essa peça ao estoque? [ sim / não ]')).lower().strip()
            if adicionar_peca == 'sim':
                    estoque[nomepecas] = 0
                    print('Peça adicionada ao estoque')
                    return False
            elif adicionar_peca in ['nao', 'não']:
                return True
            else:
                print('Digite apenas sim ou não')
    else:
        quantidade = consultar_item(estoque,nomepecas)
        print(f'Tem: {quantidade} unidades')
        return False