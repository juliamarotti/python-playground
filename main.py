nome = "Julia"
idade = 16
altura = 1.50
estudante = True

# Listas (mutavel)
notas = [8, 7, 9]
notas.append(10)

# Tupla (imutavel)
coordenada = (10, 20)

# Dicionario (Chave Valor)
aluno = {
    "nome" : "Julia",
    "turma" : "AMS"
    }

# Conjunto (elementos unicos)
numeros = {1, 1, 1, 2, 2}
print(numeros)

# Type hints (opcional)
nome2: str = "Julia"
idade2: int= 16
altura2: float = 1.50
estudante2: bool = True


def somar(a: int, b:int ):
    return a + b