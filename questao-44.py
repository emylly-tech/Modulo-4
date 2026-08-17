# Exercício 44 · fechamento do Módulo 4

import random

secreto = random.randint(1, 100)
tentativas = 0
acertou = False

while tentativas < 6:
    palpite = int(input("Seu palpite (1 a 100): "))
    tentativas += 1

    if palpite == secreto:
        acertou = True
        print("Parabens!") # complete aqui
        break# complete aqui: sair do laço
    elif palpite < secreto:
        print("O número secreto é maior!")                # complete aqui: dica "é maior"
    else:
        print("O número secreto é menor!")                # complete aqui: dica "é menor"


if acertou:
    print(f"Acertou em {tentativas} tentativas!")
else:
    print(f"Você perdeu ! O número era: {secreto}")                    # complete aqui: revele o número secreto