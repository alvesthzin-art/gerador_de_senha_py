import random
import string

def gerar_senha(tamanho):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    senha = ''.join(random.choice(caracteres) for i in range(tamanho))
    return senha

print("--- GERADOR DE SENHAS ---")
qtd = int(input("Quantos caracteres você quer na senha? "))
print(f"Sua nova senha é: {gerar_senha(qtd)}")
