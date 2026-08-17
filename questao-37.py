# Exercício 37

quantidade = int(input("Quantas notas? "))
soma = 0

for i in range(quantidade):
    nota = float(input("Nota: "))                # complete aqui: leia a nota como float
    soma += nota# complete aqui: acumule

media = soma / quantidade                   # complete aqui
print(f"Média: {media:.2f}")