#entrada
n1 = float(input("Digite o primeiro numero: "))
n2 = float(input("Digite o segundo numero: "))
n3 = float(input("Digite o terceiro numero: "))

#processamento
if n1 <= n2 and n2 <= n3:
    ordem = "crescente"
elif n1 >= n2 and n2 >= n3:
    ordem = "decrescente"
else:
    ordem = "nao estao em ordem"

#saída
print("Os numeros estao em ordem", ordem)
