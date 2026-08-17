# Exercício 39

palavra = input("Digite uma palavra: ").lower()

qtd_vogais = 0
qtd_consoante = 0

for letra in palavra:
    if letra in "aeiou":
        qtd_vogais += 1# complete aqui: incremente o contador
    else:
      qtd_consoante += 1

print(f"A palavra tem {qtd_vogais} vogais")
print(f"A palavra tem {qtd_consoante} consoantes")
# Extra: conte também as consoantes.
# complete aqui