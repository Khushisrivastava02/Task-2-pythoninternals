# Q17: Detect cycles
def detect_cycle_undirected(graph):
    visited = set()
    def dfs(v, parent):
        visited.add(v)
        for u in graph[v]:
            if u not in visited:
                if dfs(u, v):
                    return True
            elif u != parent:
                return True
        return False
    for node in graph:
        if node not in visited:
            if dfs(node, None):
                return True
    return False

graph = {0:[1], 1:[0,2], 2:[1,0]}
print(detect_cycle_undirected(graph))  # True