# Desafio: Criando uma tabela chamada Produtos com os seguintes dados ficticios: produto, preco, estoque. Imprima a tabela completa na tela.
import pandas as pd
dados = {
    "produto": ["Notebook", "Mouse", "Teclado", "Monitor"],
    "preco": [2500, 100, 200, 1500],
    "estoque": [10, 50, 30, 20]
}

produtos = pd.DataFrame(dados)
print(produtos)