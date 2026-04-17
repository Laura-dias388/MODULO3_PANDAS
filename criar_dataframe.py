#Crie um DataFrame com os seguintes dados...

import pandas as pd

dados = {
"Aluno": ["João", "Maria", "José", "Ana"],
"Nota 1": [7.5, 8.2, 6.9, 9.1],
"Nota 2": [8.0, 7.5, 6.5, 9.5]
}

df = pd.DataFrame(dados)

print("Exibindo todo o DataFrame:")
print(df)
print("="*30)

print("Exibindo apenas a coluna Aluno:")
print(df["Aluno"])
print("="*30)

print("Exibindo a primeira linha do dataframe:")
print(df.iloc[0])
print("="*30)

print("Exibindo a média do aluno José:")

aluno_jose = df[df['Aluno'] == 'José']

nota1_jose = aluno_jose['Nota 1']
nota2_jose = aluno_jose['Nota 2']
print(aluno_jose)
print((nota1_jose + nota2_jose) / 2)
print("="*30)