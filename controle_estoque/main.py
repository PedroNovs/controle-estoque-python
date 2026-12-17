from dados import estoque, historico
from funcoes import retirar_pecas, repor_pecas, relatorio, verificar_disponibilidade,  estoque_baixo, peca_nova
from persistencia import salvar_dados, carregar_dados

estoque, historico = carregar_dados(estoque, historico)

while True:
    print(estoque)
    nomepecas = (input('Nome da peça:')).lower().strip()
    if nomepecas == 'stop':
        break
    if nomepecas == '':
        print('Digite o nome de uma peça')
        continue
    if peca_nova(estoque,nomepecas):
        continue
    while True: 
        operacao = (input('Deseja retirar ou repor peças?')).lower().strip()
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
                historico.append({
                    'Peça': nomepecas,
                    'Quantidade': qntpecas,
                    'Operação': operacao
                })
                salvar_dados(estoque, historico)
        else:
            print('Estoque insulficiente')
    elif operacao == 'repor':
        repor_pecas(estoque, nomepecas, qntpecas)
        print('Peças adicionas ao estoque')
        historico.append({
                            'Peça': nomepecas,
                            'Quantidade': qntpecas,
                            'Operação': operacao
                        })
        salvar_dados(estoque, historico)
    else:
        print('Operação inválida')
salvar_dados(estoque, historico)

print('----------------------------PROGRAMA ENCERRADO----------------------------')
relatorio(estoque)
resultado = estoque_baixo(estoque)
if not resultado:
    print('Nenhuma peça com estoque baixo')
else:
    print(f'Pecas com estoque baixo : {resultado}')
print('--------------------------HISTÓRICO DE MOVIMENTAÇÃO-----------------------------')
for registros in historico:
    print(registros)