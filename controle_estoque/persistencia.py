import json
from pathlib import Path

ARQUIVO = Path(__file__).with_name('dados.json')

def salvar_dados(estoque, historico):
    with open(ARQUIVO, 'w', encoding = 'utf-8') as arquivo:
        json.dump(
            {'estoque': estoque, 'historico': historico},
            arquivo,
            ensure_ascii=False,
            indent = 4
        )
def carregar_dados(estoque_padrao, historico_padrao):
    if ARQUIVO.exists():
        with open(ARQUIVO, 'r', encoding = 'utf-8') as arquivo:
            dados = json.load(arquivo)  

        return dados['estoque'], dados['historico']
    return estoque_padrao, historico_padrao     