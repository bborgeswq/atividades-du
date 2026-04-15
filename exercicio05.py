#entrada
lado1 = float(input("Digite o primeiro lado: "))
lado2 = float(input("Digite o segundo lado: "))
lado3 = float(input("Digite o terceiro lado: "))

#processamento
forma_triangulo = (lado1 + lado2 > lado3) and (lado1 + lado3 > lado2) and (lado2 + lado3 > lado1)

#saída
if forma_triangulo:
    print("Os valores formam um triangulo")
else:
    print("Os valores nao formam um triangulo")
