#entrada
caractere = input("Digite um caractere: ")

#processamento
letra = caractere.lower()

#saída
if letra == "a" or letra == "e" or letra == "i" or letra == "o" or letra == "u":
    print("E uma vogal")
elif letra.isalpha():
    print("E uma consoante")
else:
    print("E outro caractere")
