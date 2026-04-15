#entrada
idade = int(input("Digite a idade: "))
gravida = input("Esta gravida? (s/n): ")
if gravida.lower() == "s":
    meses = int(input("Quantos meses de gravidez? "))
else:
    meses = 0

#processamento
if idade < 18 or idade > 69:
    pode_doar = False
elif gravida.lower() == "s" and meses > 0:
    pode_doar = False
else:
    pode_doar = True

#saída
if pode_doar:
    print("A pessoa pode doar sangue")
else:
    print("A pessoa nao pode doar sangue")
