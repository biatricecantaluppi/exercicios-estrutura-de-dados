numeros = [] # lista vazia para armazenar os números

for i in range(10): # loop para ler os 10 números
    valor = int(input(f"Digite o {i+1}° número:")) # leitura do valor e conversão para inteiro
    numeros.append(valor) # adiciona o número ao final da lista

# inicializa o maior e menor com o primeiro elemento da lista
maior = max(numeros)
menor = min(numeros)

#percorre a lista para comparar cada elemento
for n in numeros:
    if n > maior:
        maior = n
    if n < menor:
        menor = n

print("Maior:", maior)
print("Menor:", menor)
