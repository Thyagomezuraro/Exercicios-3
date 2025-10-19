# Define a senha correta
senha_correta = "1234"

# Loop para solicitar a senha
while True:
    senha = input("Digite a senha: ")
    
    if senha == senha_correta:
        print("✅ Senha correta! Acesso permitido.")
        break
    else:
        print("❌ Senha incorreta. Tente novamente.")