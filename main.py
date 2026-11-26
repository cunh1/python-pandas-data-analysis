# Ao iniciar o código é necessario importar a biblioteca pandas

import pandas as pd

# Base de dados com informações de funcionários em Matriz

dados ={
    "Nome": ["João", "Maria", "Pedro", "Ana"],
    "Idade": [25, 30, 22, 28],
    "setor": ["TI", "RH", "Financeiro", "Marketing"],
    "Salário": [5000, 6000, 4500, 7000]
}

# Criando um DataFrame a partir da base de dados

#Dataframe é uma estrutura de dados bidimensional, semelhante a uma tabela, que permite armazenar e manipular dados de forma eficiente. Ele é amplamente utilizado em análise de dados e ciência de dados.

# Para declarar um DataFrame, utilizamos a função pd.DataFrame() e passamos como argumento a base de dados que desejamos transformar em DataFrame.

funcionarios = pd.DataFrame(dados)

# Para exibir o DataFrame, utilizamos a função print() e passamos como argumento o DataFrame que desejamos exibir.

print(funcionarios)

# Para exibir as primeiras linhas do DataFrame, utilizamos a função head() e passamos como argumento o número de linhas que desejamos exibir. Caso não seja passado nenhum argumento, a função exibirá as 5 primeiras linhas do DataFrame.

print(funcionarios.head())

# info() é uma função que exibe informações sobre o DataFrame, como o número de linhas e colunas, o tipo de dados de cada coluna e a quantidade de valores nulos em cada coluna.

print(funcionarios.info())

# describe() é uma função que exibe estatísticas descritivas sobre as colunas numéricas do DataFrame, como a média, o desvio padrão, o valor mínimo e máximo, entre outros.

print(funcionarios.describe())

# shape é um atributo que retorna uma tupla com o número de linhas e colunas do DataFrame.

print(funcionarios.shape)