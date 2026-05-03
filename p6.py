class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v):
        if u not in self.graph:
            self.graph[u] = []
        self.graph[u].append(v)

    # Depth-Limited Search
    def dls(self, node, target, depth, visited):
        if node == target:
            return True
        if depth <= 0:
            return False

        visited.add(node)

        for neighbor in self.graph.get(node, []):
            if neighbor not in visited:
                if self.dls(neighbor, target, depth - 1, visited):
                    return True
        return False

    # Iterative Deepening DFS
    def iddfs(self, start, target, max_depth):
        for depth in range(max_depth + 1):
            visited = set()  # reset for each iteration
            if self.dls(start, target, depth, visited):
                print(f"Found at depth: {depth}")
                return True
        return False


# ----------- Testing ------------

g = Graph()

# Example graph (includes cycle)
g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(1, 3)
g.add_edge(2, 4)
g.add_edge(4, 5)
g.add_edge(5, 2)  # cycle

start = 0
target = 5
max_depth = 5

if g.iddfs(start, target, max_depth):
    print("Target found!")
else:
    print("Target not found!")