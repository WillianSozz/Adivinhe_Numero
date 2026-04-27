
import random

vitorias = 0
derrotas = 0

while vitorias < 10 and derrotas < 10:
    print()
    print("ADIVINHE O NÚMERO")

    num = random.randint(1,10)
    try:
        numPlayer = int(input("Digite um número entre 1 e 10: "))
    except:
        print("Digite apenas números inteiros")
        continue

    if numPlayer >= 1 and numPlayer <= 10:
        print(f"Número do PC é {num} e seu número é {numPlayer}")
        if numPlayer == num:
            print("Você venceu!")
            vitorias += 1
        else:
            print("Você perdeu!")
            derrotas += 1
    else:
        print("Número inválido, digite entre 1 e 10")

    print("Vitórias: ", vitorias)
    print("Derrotas: ", derrotas)
    print()

print("Fim de jogo")
if vitorias == 10:
    print("Você é o campeão!")
elif derrotas == 10:
    print("Você perdeu, tente novamente!")
