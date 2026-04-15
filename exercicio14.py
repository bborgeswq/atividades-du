#entrada
numero = int(input("Digite um numero inteiro: "))

#processamento
if numero % 3 == 0 and numero % 5 == 0:
    resultado = "E multiplo de 3 e de 5 ao mesmo tempo"
else:
    resultado = "Nao e multiplo de 3 e de 5 ao mesmo tempo"

#saída
print(resultado)
