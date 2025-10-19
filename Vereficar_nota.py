# Solicita a nota do usuário
nota = float(input("Digite a nota do aluno (de 0 a 10): "))

# Verifica a situação do aluno
if nota < 0 or nota > 10:
    print("Nota inválida. Digite um valor entre 0 e 10.")
elif nota < 5:
    print("Aluno reprovado.")
elif nota < 7:
    print("Aluno em recuperação.")
else:
    print("Aluno aprovado.")