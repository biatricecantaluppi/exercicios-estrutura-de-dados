pilha = []

def exibir_pilha(p, operacao):
    print(f"Operação: {operacao} | Pilha atual: {p}")

pilha.append(10)
exibir_pilha(pilha, "Push(10)")

pilha.append(20)
exibir_pilha(pilha, "Push(20)")

pilha.append(30)
exibir_pilha(pilha, "Push(30)")

removido = pilha.pop()
exibir_pilha(pilha, f"Pop() -> removeu {removido}")

pilha.append(40)
exibir_pilha(pilha, "Push(40)")

removido = pilha.pop()
exibir_pilha(pilha, f"Pop() -> removeu {removido}")

print("-" * 30)
print(f"ESTADO FINAL DA PILHA: {pilha}")