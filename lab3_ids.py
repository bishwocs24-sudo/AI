graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

def dls(node, goal, limit, path):
    if node == goal:
        return path
    if limit == 0:
        return None
    for child in graph.get(node, []):
        result = dls(child, goal, limit - 1, path + [child])
        if result is not None:
            return result
    return None

def ids(start, goal, max_depth=10):
    for depth in range(max_depth + 1):
        print(f"Searching at depth limit: {depth}")
        result = dls(start, goal, depth, [start])
        if result is not None:
            return result
    return None

start = 'A'
goal = 'G'
path = ids(start, goal)
if path:
    print(f"Goal '{goal}' found!")
    print("Path:", " -> ".join(path))
else:
    print("Goal not found.")
