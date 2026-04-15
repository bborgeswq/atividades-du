#entrada
numero = float(input("Digite um numero: "))

#processamento
if numero > 0:
    resultado = "O numero e positivo"
elif numero < 0:
    resultado = "O numero e negativo"
else:
    resultado = "O numero e zero"

#saída
print(resultado)
