from collections import deque

fila_atendimento = deque()

def mostrar_fila(f, acao):
    print(f"Ação: {acao:.<25} | Fila: {list(f)}")

fila_atendimento.append("Bia")
mostrar_fila(fila_atendimento, "Bia entrou na fila")

fila_atendimento.append("Victor")
mostrar_fila(fila_atendimento, "Victor entrou na fila")

fila_atendimento.append("Afonso")
mostrar_fila(fila_atendimento, "Afonso entrou na fila")

proximo = fila_atendimento.popleft()
mostrar_fila(fila_atendimento, f"Atendendo {proximo}")

print("-" * 40)
print(f"ESTADO FINAL DA FILA: {list(fila_atendimento)}")