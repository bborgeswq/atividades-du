#entrada
codigo = int(input("Digite o codigo do item: "))
quantidade = int(input("Digite a quantidade: "))

#processamento
if codigo == 100:
    preco = 15.20
    nome = "Baguete"
elif codigo == 101:
    preco = 55.90
    nome = "Pizza Media"
elif codigo == 102:
    preco = 25.50
    nome = "Batata frita"
elif codigo == 103:
    preco = 32.40
    nome = "Hamburguer"
elif codigo == 104:
    preco = 4.00
    nome = "Agua"
elif codigo == 105:
    preco = 5.00
    nome = "Refrigerante"
else:
    preco = 0
    nome = "Invalido"

total = preco * quantidade

#saída
if preco == 0:
    print("Codigo invalido")
else:
    print("Item:", nome)
    print("Total a pagar: R$", total)
