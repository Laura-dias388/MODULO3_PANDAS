#Crie um DataFrame com alguns dados fictícios...
import pandas as pd

dados = {
    "Nome": ["Joao", "Maria", "Jose"],
    "Idade": [28, 34, 29],
    "Cidade": ["Sao Paulo", "Rio de Janeiro", "Curitiba"]
}
df = pd.DataFrame(dados)
df.to_csv('dados.csv')