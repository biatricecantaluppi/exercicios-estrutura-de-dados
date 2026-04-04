from collections import deque

class FilaImpressao:
    def __init__(self):
        self.fila = deque()

    def adicionar_documento(self, nome_arquivo):
        print(f"Arquivo '{nome_arquivo}' enviado para a fila.")
        self.fila.append(nome_arquivo)

    def imprimir_proximo(self):
        if self.fila:
            documento = self.fila.popleft()
            print(f"🖨️ Imprimindo: {documento}... Concluído!")
        else:
            print("A fila de impressão está vazia.")

    def status(self):
        print(f"Documentos aguardando: {list(self.fila)}")

# Simulação
print("--- Simulador de Impressora ---")
minha_impressora = FilaImpressao()

minha_impressora.adicionar_documento("Relatorio_Final.pdf")
minha_impressora.adicionar_documento("Foto_Ferias.jpg")
minha_impressora.adicionar_documento("Trabalho_Faculdade.docx")

minha_impressora.status()

minha_impressora.imprimir_proximo() # Imprime o Relatório
minha_impressora.imprimir_proximo() # Imprime a Foto

minha_impressora.status()