# Simule um sistema que solicita uma senha e, em seguida, um código de verificação.
# O login só deve ser autorizado se ambos estiverem corretos. Caso contrário, exiba uma mensagem de erro.

import os

senha_correta = 4321
codigo = 213

senha = int(input("Digite sua Senha : "))

if senha == senha_correta:
    print("Senha Correta!")

else:
    print("Senha Incorreta!")
    os._exit(0)

verificar_codigo = int(input("Digite o Código de Verificação : "))

if verificar_codigo == codigo:
    print("Login Realiza com Sucesso!")

else:
    print("Código Incorreto!")