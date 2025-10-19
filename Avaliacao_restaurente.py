# Solicita a nota de avaliação
nota = int(input("Avalie o restaurante (de 0 a 5): "))

# Verifica se a nota está no intervalo válido
if nota < 0 or nota > 5:
    print("❌ Nota inválida. Digite um valor entre 0 e 5.")
elif nota == 0:
    print("★☆☆☆☆ - Péssimo! Esperamos melhorar muito.")
elif nota == 1:
    print("★☆☆☆☆ - Muito ruim. Sentimos muito pela experiência.")
elif nota == 2:
    print("★★☆☆☆ - Abaixo do esperado. Vamos tentar melhorar.")
elif nota == 3:
    print("★★★☆☆ - Regular. Obrigado pelo feedback!")
elif nota == 4:
    print("★★★★☆ - Muito bom! Ficamos felizes que gostou.")
else:
    print("★★★★★ - Excelente! Agradecemos pela avaliação perfeita!")