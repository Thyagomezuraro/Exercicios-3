# Solicita um número ao usuário
numero = int(input("Digite um número para iniciar a contagem regressiva: "))

# Faz a contagem regressiva
for i in range(numero, -1, -1):
    print(i)

# Mensagem final
print("FIM!")