#Crie um DataFrame com os seguintes dados sobre empregados...
import pandas as pd

dados = {
    "Nome": ["Carlos", "Pedro", "Ana", "Fernanda"],
    "Idade": [25, 35, 28, 45],
    "Salário": [2500, 3500, 2800, 4200]
}

df = pd.DataFrame(dados)
print("Exibindo todo o DataFrame:")
print(df)
print("="*30)

maior_que_30 = df[df['Idade'] > 30]
nome = maior_que_30['Nome']

salario_maior_3000 = df[df['Salário'] > 3000]
nomes = salario_maior_3000['Nome']


print("Esses são os empregados com idade acima de 30 anos")
print(maior_que_30)
print("="*30)
print(nome)
print("="*30)
print("Esses são os empregados com salário acima de 3000k")
print(nomes)