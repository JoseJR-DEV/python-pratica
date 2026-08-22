nome = 'José'
altura = 1.83
peso = 105
imc = peso / altura ** 2

#f significa f-string ele deixa o codigo mais limpo

linha_1 = f'{nome} Tem {altura:.2f} de altura'
linha_2 = f' Seu peso é: {peso} seu imc é'
linha_3 = f' {imc:.2f}'

print(linha_1)
print(linha_2)
print(linha_3)