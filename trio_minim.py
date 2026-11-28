class GrafMatriu:
    def __init__(self, n: int):
        self.n = n
        self.adj = [[False] * (n + 1) for _ in range(n + 1)]
        self.deg = [0] * (n + 1)

    def add_edge(self, u: int, v: int) -> None:
        if 1 <= u <= self.n and 1 <= v <= self.n and u != v:
            if not self.adj[u][v]:
                self.adj[u][v] = True
                self.adj[v][u] = True
                self.deg[u] += 1
                self.deg[v] += 1

    def are_adjacent(self, u: int, v: int) -> bool:
        return self.adj[u][v]


def minTrioDegree(n: int, edges: list[list[int]]) -> int:
    if n < 3 or not edges:
        return -1

    grafo = GrafMatriu(n)
    for u, v in edges:
        grafo.add_edge(u, v)

    adj = grafo.adj
    deg = grafo.deg
    min_degree = float("inf")

    for u in range(1, n + 1):
        # Si el nodo u tiene menos de 2 vecinos, no puede formar un trío
        if deg[u] < 2:
            continue
        row_u = adj[u]
        for v in range(u + 1, n + 1):
            if not row_u[v] or deg[v] < 2:
                continue
            row_v = adj[v]
            for w in range(v + 1, n + 1):
                if row_u[w] and row_v[w]:
                    trio_deg = deg[u] + deg[v] + deg[w] - 6
                    if trio_deg < min_degree:
                        min_degree = trio_deg
                        if min_degree == 0:
                            return 0

    return -1 if min_degree == float("inf") else int(min_degree)


if __name__ == "__main__":
    print(minTrioDegree(6, [[1, 2], [1, 3], [2, 3], [
          1, 4], [2, 5], [3, 6], [4, 5], [5, 6]]))  # 3
    print(minTrioDegree(7, [[1, 2], [2, 3], [3, 1], [
          3, 4], [4, 5], [5, 6], [6, 4], [6, 7]]))  # 1
    print(minTrioDegree(4, [[1, 2], [2, 3], [3, 4]]))  # -1
