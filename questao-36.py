# Exercício 36

soma = 0        # a variável nasce ANTES do laço

for i in range(1, 101):
    soma += 1 # complete aqui: acumule i em soma (soma += i)

    print(f"Soma de 1 a 100: {soma} + {i} = {soma + i}")

# Experimento: mova a linha soma = 0 para dentro do for e rode de novo.
# Qual resultado aparece? Por que não dá erro?