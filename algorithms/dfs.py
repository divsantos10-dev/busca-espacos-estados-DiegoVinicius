from puzzle.base_search import BaseSearch
from puzzle.state import State
from puzzle.result import SearchResult

DEFAULT_DEPTH_LIMIT = 50


class DFS(BaseSearch):

    def __init__(self, depth_limit: int = DEFAULT_DEPTH_LIMIT):
        self.depth_limit = depth_limit

    def search(self, initial: State) -> SearchResult:
        fronteira = [initial]
        explorados = {initial.tiles: 0}
        
        nos_expandidos = 0
        nos_gerados = 1
        tamanho_max_fronteira = 1
        
        while fronteira:
            tamanho_max_fronteira = max(tamanho_max_fronteira, len(fronteira))
            estado = fronteira.pop()
            
            if estado.is_goal:
                return SearchResult(
                    solution=estado,
                    nodes_expanded=nos_expandidos,
                    nodes_generated=nos_gerados,
                    max_frontier_size=tamanho_max_fronteira,
                    depth=estado.cost
                )
            
            if estado.cost >= self.depth_limit:
                continue
                
            nos_expandidos += 1
            
            for vizinho in estado.neighbors():
                nos_gerados += 1
                if vizinho.tiles not in explorados or explorados[vizinho.tiles] > vizinho.cost:
                    explorados[vizinho.tiles] = vizinho.cost
                    fronteira.append(vizinho)
                    
        return SearchResult(
            solution=None,
            nodes_expanded=nos_expandidos,
            nodes_generated=nos_gerados,
            max_frontier_size=tamanho_max_fronteira,
            depth=0
        )
