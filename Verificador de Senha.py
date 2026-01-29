senha = input("Digite uma senha com minimo de 8 caracteres, e com numero: ")

tem_numero = False

for caractere in senha:
    if caractere.isdigit():
        tem_numero = True

if len(senha) >= 8 and tem_numero:
    print("Senha válida.")
else:
    print("Senha inválida. Deve ter pelo menos 8 caracteres e um número")
