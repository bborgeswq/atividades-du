#entrada
caractere = input("Digite um caractere: ")

#processamento

#saída
if caractere == "a" or caractere == "e" or caractere == "i" or caractere == "o" or caractere == "u" or caractere == "A" or caractere == "E" or caractere == "I" or caractere == "O" or caractere == "U":
    print("É uma vogal")
elif (caractere >= "a" and caractere <= "z") or (caractere >= "A" and caractere <= "Z"):
    print("É uma consoante")
else:
    print("É outro caractere")
