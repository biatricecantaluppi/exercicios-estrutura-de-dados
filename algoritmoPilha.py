def eh_palindromo(palavra):
    palavra = palavra.replace(" ", "").lower()

    pilha = []

    for letra in palavra:
        pilha.append(letra)

    palavra_invertida = ""

    while len(pilha) > 0:
        palavra_invertida += pilha.pop()

    if palavra == palavra_invertida:
        return True
    else:
        return False

testes = ["Radar", "Python", "Arara", "A cara rajada da jararaca"]

for t in testes:
    resultado = "é um palíndromo" if eh_palindromo(t) else "Não é um palíndromo"
    print(f"'{t}' {resultado}")