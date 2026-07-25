texto = input("Digite uma frase: ")

vogais = 0

for letra in texto.lower():
    if letra in "aeiou":
        vogais += 1

print("Quantidade de vogais:", vogais)
print("Quantidade total de caracteres:", len(texto))
