class No: 
    def __init__(self, valor):
        self.valor = valor # armazena o número
        self.proximo = None # começa apontando para o vazio (fim da lista)

class ListaEncadeada:
    def __init__(self):
        self.cabeca = None # a lista começa vazia
    def inserir(self, valor):
        novo_no = No(valor)
        if self.cabeca is None:
            # se a lista esta vazia, o novo nó vira a cabeça
            self.cabeca = novo_no
        else:
            # se não, vai até o último nó atual para conectar o novo
            atual = self.cabeca
            while atual.proximo:
                atual = atual.proximo
            atual.proximo = novo_no

    def exibir(self):
        atual = self.cabeca
        if not atual:
            print("a lista está vazia.")
            return
        
        print("Elementos da lista:", end=" ")
        while atual: 
            print(f"{atual.proximo} ->", end=" ")
            while atual:
                print(f"{atual.valor} ->", end=" ")
                atual = atual.proximo
            print("None") # indica o fim da lista

minha_lista = ListaEncadeada() #criando lista

minha_lista.inserir(10) # inserindo elementos
minha_lista.inserir(20)
minha_lista.inserir(30)

minha_lista.exibir()