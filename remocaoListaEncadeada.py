class No:
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None

class ListaEncadeada:
    def __init__(self):
        self.cabeca = None

    def inserir(self, valor):
        novo_no = No(valor)
        if not self.cabeca:
            self.cabeca = novo_no
        else:
            atual = self.cabeca
            while atual.proximo:
                atual = atual.proximo
            atual.proximo = novo_no

    def remover(self, valor_alvo):
        atual = self.cabeca
        anterior = None

        while atual:
            if atual.valor == valor_alvo:
                if anterior: # Se não for o primeiro nó
                    anterior.proximo = atual.proximo
                else: # Se for a cabeça da lista
                    self.cabeca = atual.proximo
                return True # Removido com sucesso
            anterior = atual
            atual = atual.proximo
        return False # Valor não encontrado

    def exibir(self):
        atual = self.cabeca
        elementos = []
        while atual:
            elementos.append(str(atual.valor))
            atual = atual.proximo
        print(" -> ".join(elementos) + " -> None")

# Testando
lista = ListaEncadeada()
for i in [10, 20, 30, 40]: lista.inserir(i)
print("Antes da remoção:")
lista.exibir()

lista.remover(20)
print("Após remover o 20:")
lista.exibir()