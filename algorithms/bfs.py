from collections import deque
from puzzle.base_search import BaseSearch
from puzzle.state import State
from puzzle.result import SearchResult


class BFS(BaseSearch):

    def search(self, initial: State) -> SearchResult:
        fronteira = deque([initial])
        explorados = set()
        explorados.add(initial.tiles)
        
        nos_expandidos = 0
        nos_gerados = 1
        tamanho_max_fronteira = 1
        
        while fronteira:
            tamanho_max_fronteira = max(tamanho_max_fronteira, len(fronteira))
            estado = fronteira.popleft()
            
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
                if vizinho.tiles not in explorados:
                    explorados.add(vizinho.tiles)
                    fronteira.append(vizinho)
                    
        return SearchResult(
            solution=None,
            nodes_expanded=nos_expandidos,
            nodes_generated=nos_gerados,
            max_frontier_size=tamanho_max_fronteira,
            depth=0
        )
