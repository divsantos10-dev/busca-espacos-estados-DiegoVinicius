import heapq
from puzzle.base_search import BaseSearch
from puzzle.state import State
from puzzle.result import SearchResult


class AStar(BaseSearch):

    def heuristic(self, state: State) -> int:
        distancia = 0
        for indice, peca in enumerate(state.tiles):
            if peca == 0:
                continue
            linha_objetivo = (peca - 1) // 3
            coluna_objetivo = (peca - 1) % 3
            linha_atual = indice // 3
            coluna_atual = indice % 3
            distancia += abs(linha_objetivo - linha_atual) + abs(coluna_objetivo - coluna_atual)
        return distancia

    def search(self, initial: State) -> SearchResult:
        contador = 0
        fronteira = []
        heapq.heappush(fronteira, (self.heuristic(initial), initial.cost, contador, initial))
        
        explorados = {initial.tiles: initial.cost}
        
        nos_expandidos = 0
        nos_gerados = 1
        tamanho_max_fronteira = 1
        
        while fronteira:
            tamanho_max_fronteira = max(tamanho_max_fronteira, len(fronteira))
            custo_f, custo_g, _, estado = heapq.heappop(fronteira)
            
            if estado.is_goal:
                return SearchResult(
                    solution=estado,
                    nodes_expanded=nos_expandidos,
                    nodes_generated=nos_gerados,
                    max_frontier_size=tamanho_max_fronteira,
                    depth=estado.cost
                )
                
            nos_expandidos += 1
            
            for vizinho in estado.neighbors():
                nos_gerados += 1
                if vizinho.tiles not in explorados or explorados[vizinho.tiles] > vizinho.cost:
                    explorados[vizinho.tiles] = vizinho.cost
                    contador += 1
                    novo_custo_f = vizinho.cost + self.heuristic(vizinho)
                    heapq.heappush(fronteira, (novo_custo_f, vizinho.cost, contador, vizinho))
                    
        return SearchResult(
            solution=None,
            nodes_expanded=nos_expandidos,
            nodes_generated=nos_gerados,
            max_frontier_size=tamanho_max_fronteira,
            depth=0
        )
