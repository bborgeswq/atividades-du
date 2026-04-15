#entrada
valor = float(input("Digite um valor: "))

#processamento
if valor < 10:
    mensagem = "Valor inferior a 10"
elif valor >= 11 and valor <= 15:
    mensagem = "Valor entre 11 e 15"
else:
    mensagem = "Valor maior que 15"

#saída
print(mensagem)
