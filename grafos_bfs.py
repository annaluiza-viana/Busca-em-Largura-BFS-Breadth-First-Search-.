from collections import deque


class Grafo:
    """Grafo não direcionado representado por lista de adjacência."""

    def __init__(self):
        self.adjacencias = {}

    def adicionar_vertice(self, vertice):
        if vertice not in self.adjacencias:
            self.adjacencias[vertice] = []

    def adicionar_aresta(self, origem, destino):
        self.adicionar_vertice(origem)
        self.adicionar_vertice(destino)

        if destino not in self.adjacencias[origem]:
            self.adjacencias[origem].append(destino)
        if origem not in self.adjacencias[destino]:
            self.adjacencias[destino].append(origem)

    def mostrar_grafo(self):
        print("\nLISTA DE ADJACÊNCIA")
        for vertice, vizinhos in self.adjacencias.items():
            print(f"{vertice}: {', '.join(vizinhos)}")

    def busca_em_largura(self, inicio, destino=None):
        if inicio not in self.adjacencias:
            print(f"Erro: o vértice '{inicio}' não existe no grafo.")
            return [], None

        fila = deque([inicio])
        visitados = {inicio}
        predecessores = {inicio: None}
        ordem_visita = []

        while fila:
            atual = fila.popleft()
            ordem_visita.append(atual)

            if atual == destino:
                break

            for vizinho in self.adjacencias[atual]:
                if vizinho not in visitados:
                    visitados.add(vizinho)
                    predecessores[vizinho] = atual
                    fila.append(vizinho)

        caminho = None
        if destino is not None and destino in predecessores:
            caminho = []
            atual = destino
            while atual is not None:
                caminho.append(atual)
                atual = predecessores[atual]
            caminho.reverse()

        return ordem_visita, caminho


def criar_grafo_exemplo():
    grafo = Grafo()
    conexoes = [
        ("Entrada", "Biblioteca"),
        ("Entrada", "Jardim"),
        ("Biblioteca", "Laboratorio"),
        ("Biblioteca", "Auditorio"),
        ("Jardim", "Auditorio"),
        ("Laboratorio", "Arquivo"),
        ("Auditorio", "Arquivo"),
    ]

    for origem, destino in conexoes:
        grafo.adicionar_aresta(origem, destino)

    return grafo


def main():
    print("=" * 55)
    print("       GRAFOS E ALGORITMOS CLÁSSICOS - BFS")
    print("=" * 55)

    grafo = criar_grafo_exemplo()
    grafo.mostrar_grafo()

    print("\nVÉRTICES DISPONÍVEIS:")
    print(", ".join(grafo.adjacencias.keys()))

    inicio = input("\nDigite o vértice de início: ").strip()
    destino = input("Digite o vértice de destino: ").strip()

    ordem, caminho = grafo.busca_em_largura(inicio, destino)

    if ordem:
        print("\nORDEM DE VISITA DA BUSCA EM LARGURA:")
        print(" -> ".join(ordem))

        if caminho:
            print("\nMENOR CAMINHO ENCONTRADO:")
            print(" -> ".join(caminho))
            print(f"Quantidade de arestas no caminho: {len(caminho) - 1}")
        else:
            print(f"\nNão existe caminho de '{inicio}' até '{destino}'.")

    print("\nComplexidade de tempo: O(V + E)")
    print("Complexidade de espaço auxiliar: O(V)")
    print("=" * 55)


if __name__ == "__main__":
    main()
