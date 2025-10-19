# Define a senha correta
senha_correta = "1234"
tentativas = 0
max_tentativas = 3

# Loop de validação
while True:
    senha = input("Digite a senha: ")
    tentativas += 1

    if senha == senha_correta:
        print("✅ Senha correta! Acesso permitido.")
        break
    else:
        print(f"❌ Senha incorreta. Tentativa {tentativas} de {max_tentativas}.")

    if tentativas >= max_tentativas:
        print("🚫 Número máximo de tentativas atingido. Acesso negado.")
        break