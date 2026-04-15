#entrada
idade = int(input("Digite a idade: "))

#processamento
if idade <= 12:
    categoria = "crianca"
elif idade >= 13 and idade <= 17:
    categoria = "adolescente"
elif idade >= 18 and idade <= 59:
    categoria = "adulta"
else:
    categoria = "idosa"

#saída
print("A pessoa e", categoria)
