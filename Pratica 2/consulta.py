import pandas as pd

jogadores = pd.read_csv('Pratica 2/Jogadores.csv', delimiter=';')

print("===== ANÁLISE INICIAL DOS DADOS =====\n")

print("1️⃣ Jogadores com salário acima de R$ 20.000,00:")
print(jogadores.loc[jogadores['salario_do_jogador'] > 20000, ['nome_do_jogador', 'nome_time_jogador']])
print("\n--------------------------------------\n")

print("2️⃣ Jogadores de times de Minas Gerais:")
print(jogadores.loc[jogadores['nome_estado_jogador'] == 'MG', ['nome_do_jogador', 'salario_do_jogador']])
print("\n--------------------------------------\n")

print("3️⃣ Jogadores cujo nome contém a letra 'u':")
print(jogadores.loc[jogadores['nome_do_jogador'].str.contains('u', case=False, na=False), ['nome_do_jogador', 'nome_time_jogador']])
print("\n--------------------------------------\n")

print("4️⃣ Jogadores ordenados pelo salário (decrescente):")
print(jogadores[['nome_do_jogador', 'salario_do_jogador', 'nome_time_jogador']].sort_values(by='salario_do_jogador', ascending=False))
print("\n--------------------------------------\n")

print("5️⃣ Jogadores ordenados por Time (A-Z) e Salário (decrescente):")
print(jogadores[['nome_do_jogador', 'salario_do_jogador', 'nome_time_jogador']].sort_values(by=['nome_time_jogador', 'salario_do_jogador'], ascending=[True, False]))
print("\n--------------------------------------\n")

print("6️⃣ Quantidade de jogadores por time:")
print(jogadores.groupby('nome_time_jogador').size().reset_index(name='Quantidade'))
print("\n--------------------------------------\n")

print("7️⃣ Média salarial por time:")
jogadores['salario_do_jogador'] = pd.to_numeric(jogadores['salario_do_jogador'], errors='coerce')
print(jogadores.groupby('nome_time_jogador')['salario_do_jogador'].mean().reset_index(name='Media_Salarial'))

print("\n===== FIM DA ANÁLISE =====")