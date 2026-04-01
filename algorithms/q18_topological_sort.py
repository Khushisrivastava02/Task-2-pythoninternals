# Q18: Topological Sorting
def top_sort(graph):
    visited, stack = set(), []
    def dfs(v):
        visited.add(v)
        for u in graph.get(v, []):
            if u not in visited:
                dfs(u)
        stack.append(v)
    for node in graph:
        if node not in visited:
            dfs(node)
    return stack[::-1]

graph = {'A':['C'], 'B':['C','D'], 'C':['E'], 'D':['F'], 'E':[], 'F':[]}
print(top_sort(graph))