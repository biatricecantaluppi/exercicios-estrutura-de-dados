vetor = [12, 5, 8, 21, 40, 7, 10, 3, 2, 15]

def contar_pares(lista):
    contador = 0
    for num in lista:
        if num % 2 == 0:
            contador += 1
    return contador

total_pares = contar_pares(vetor)
print(f"Vetor: {vetor}")
print(f"Quantidade de números pares: {total_pares}")