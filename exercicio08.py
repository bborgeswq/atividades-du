#entrada
mes = int(input("Digite o numero do mes (1 a 12): "))

#processamento
if mes == 1 or mes == 3 or mes == 5 or mes == 7 or mes == 8 or mes == 10 or mes == 12:
    dias = 31
elif mes == 4 or mes == 6 or mes == 9 or mes == 11:
    dias = 30
elif mes == 2:
    dias = 28
else:
    dias = 0

#saída
if dias == 0:
    print("Mes invalido")
else:
    print("O mes possui", dias, "dias")
