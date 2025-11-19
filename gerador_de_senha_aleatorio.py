import random
import string
def gera_senha():
    #definir os grupos de caracteres
    maiuculos=string.ascii_uppercase
    minusculo=string.ascii_lowercase
    numeros=string.digits
    especiais="!@#$%&"
    senha=[
        random.choice(maiuculos),
        random.choice(minusculo),
        random.choice(numeros),
        random.choice(especiais)
    ]
    todos_caracteres=maiuculos+minusculo+numeros+especiais
    for _ in range(8):
        senha.append(random.choice(todos_caracteres))
        random.shuffle(senha)
        senha_final="".join(senha)
        return senha_final

nova_senha=gera_senha()
print(f'Senha:{nova_senha}')    