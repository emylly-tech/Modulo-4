# Exercício 38

palavra = input("Digite uma palavra: ")

for letra in palavra:
    print(f"{letra}")          # complete aqui: imprima a letra

# Agora com contador, como se faz em C — compare as duas formas:
for i in range(len(palavra)):
    print(f"{palavra[i]}")          # complete aqui: imprima palavra[i]