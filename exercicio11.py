#entrada
salario = float(input("Digite o salario do funcionario: R$ "))

#processamento
if salario > 1500:
    aumento = salario * 0.05
else:
    aumento = salario * 0.10

novo_salario = salario + aumento

#saída
print("Valor do aumento: R$", aumento)
print("Novo salario: R$", novo_salario)
