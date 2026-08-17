# Exercício 42

for i in range(1, 21):
    if i == 15:
        break  # sair do laço

    if i % 3 == 0:
        continue  # pular esta volta
    print(i)

print("Fim do laço")