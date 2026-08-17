# Exercício 43

maior = 0        # pense: este valor inicial funciona para números negativos?

for i in range(5):
    n = int(input(f"Número {i + 1}: "))

    if i == 0:         # complete aqui
        maior = n
    elif n > maior: # complete aqui: atualize maior
        maior = n

print(f"O maior número foi {maior}")