# Lista de números inteiros
numeros = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]

# Função para verificar se um número é primo
def eh_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Percorre a lista e imprime apenas os primos
print("Números primos na lista:")
for numero in numeros:
    if not eh_primo(numero):
        continue
    print(numero)