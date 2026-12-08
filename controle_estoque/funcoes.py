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