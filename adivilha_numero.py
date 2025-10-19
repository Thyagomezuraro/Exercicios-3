import random

# Computador escolhe um número aleatório entre 1 e 10
numero_secreto = random.randint(1, 10)

# Loop de tentativas
while True:
    tentativa = int(input("Adivinhe o número entre 1 e 10: "))
    
    if tentativa == numero_secreto:
        print("🎉 Parabéns! Você acertou o número.")
        break
    else:
        print("❌ Não foi dessa vez. Tente novamente.")