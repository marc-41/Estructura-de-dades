class GrafHash:

    def __init__(self, ln=None, lv=None, lp=None):
        self._adj = {}
        self._num_edges = 0

        if ln is not None:
            for v in ln:
                self.insert_vertex(v)

        if lv is not None:
            for i, (u, v) in enumerate(lv):
                pes = lp[i] if lp is not None else 1
                self.insert_edge(u, v, pes)

    def insert_vertex(self, x) -> None:
        if x not in self._adj:
            self._adj[x] = {}

    def insert_edge(self, n1, n2, p=1) -> None:
        if n2 not in self._adj[n1]:
            self._num_edges += 1
        self._adj[n1][n2] = p
        self._adj[n2][n1] = p

    def remove_edge(self, n1, n2) -> None:
        if n1 in self._adj and n2 in self._adj[n1]:
            del self._adj[n1][n2]
            del self._adj[n2][n1]
            self._num_edges -= 1

    def remove_vertex(self, x) -> None:
        if x not in self._adj:
            return
        for vei in self._adj[x]:
            del self._adj[vei][x]
            self._num_edges -= 1
        del self._adj[x]

    def has_edge(self, n1, n2) -> bool:
        return n1 in self._adj and n2 in self._adj[n1]

    def weight(self, n1, n2):
        if n1 in self._adj and n2 in self._adj[n1]:
            return self._adj[n1][n2]
        return None

    def degree(self, x) -> int:
        return len(self._adj[x])

    def num_vertices(self) -> int:
        return len(self._adj)

    def num_edges(self) -> int:
        return self._num_edges

    def vertices(self):
        return iter(self._adj)

    def edges(self, x):
        return iter(self._adj[x])


if __name__ == "__main__":
    g = GrafHash(
        ["Sants Est.", "Pl. Sants", "Hostafr."],
        [["Sants Est.", "Pl. Sants"], ["Pl. Sants", "Hostafr."]],
        [1585, 511],
    )
    assert g.has_edge("Pl. Sants", "Sants Est.") is True
    assert g.weight("Sants Est.", "Pl. Sants") == 1585
    assert g.degree("Pl. Sants") == 2

    g.insert_vertex("Esp.")
    g.insert_edge("Hostafr.", "Esp.")
    assert g.weight("Esp.", "Hostafr.") == 1
    assert g.num_edges() == 3
    assert sorted(g.edges("Hostafr.")) == ["Esp.", "Pl. Sants"]

    g.remove_vertex("Pl. Sants")
    assert g.has_edge("Sants Est.", "Pl. Sants") is False
    assert g.num_edges() == 1
    assert g.degree("Sants Est.") == 0
    assert sorted(g.vertices()) == ["Esp.", "Hostafr.", "Sants Est."]

    # Prova amb vèrtex 0 i aresta de pes 0
    g0 = GrafHash([0, 1], [[0, 1]], [0])
    assert g0.has_edge(0, 1) is True
    assert g0.weight(0, 1) == 0
    assert g0.num_vertices() == 2
    assert g0.num_edges() == 1
