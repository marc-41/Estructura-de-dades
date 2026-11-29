LLIURE = "L"
OCUPAT = "O"
ESBORRAT = "B"


class MyHashMap:
    """Taula de hash amb hash tancat i sondeig lineal."""

    def __init__(self, cap=13):
        self._table = [[None, None, LLIURE] for _ in range(cap)]
        self._n = 0

    def _hash_function(self, key):
        return key % len(self._table)

    def _find(self, key):
        m = len(self._table)
        start = self._hash_function(key)
        for i in range(m):
            idx = (start + i) % m
            entry = self._table[idx]
            state = entry[2]
            if state == LLIURE:
                return None
            if state == OCUPAT and entry[0] == key:
                return idx
        return None

    def _resize(self, c):
        old_table = self._table
        self._table = [[None, None, LLIURE] for _ in range(c)]
        self._n = 0
        for entry in old_table:
            if entry[2] == OCUPAT:
                self.put(entry[0], entry[1])

    def put(self, key: int, value: int) -> None:
        m = len(self._table)
        start = self._hash_function(key)
        first_deleted = None

        for i in range(m):
            idx = (start + i) % m
            entry = self._table[idx]
            state = entry[2]

            if state == OCUPAT and entry[0] == key:
                entry[1] = value
                return

            if state == ESBORRAT and first_deleted is None:
                first_deleted = idx

            if state == LLIURE:
                target = first_deleted if first_deleted is not None else idx
                self._table[target] = [key, value, OCUPAT]
                self._n += 1
                if self._n > len(self._table) // 2:
                    self._resize(2 * len(self._table) - 1)
                return

        if first_deleted is not None:
            self._table[first_deleted] = [key, value, OCUPAT]
            self._n += 1
            if self._n > len(self._table) // 2:
                self._resize(2 * len(self._table) - 1)

    def get(self, key: int) -> int:
        idx = self._find(key)
        if idx is not None:
            return self._table[idx][1]
        return -1

    def remove(self, key: int) -> None:
        idx = self._find(key)
        if idx is not None:
            self._table[idx][0] = None
            self._table[idx][1] = None
            self._table[idx][2] = ESBORRAT
            self._n -= 1

    def __len__(self):
        return self._n


if __name__ == "__main__":
    hm = MyHashMap()
    hm.put(40, 7)
    hm.put(14, 3)
    hm.put(27, 1)
    assert hm._table[1:4] == [[40, 7, "O"], [14, 3, "O"], [27, 1, "O"]]
    hm.remove(14)
    assert hm._table[2] == [None, None, "B"]
    assert hm.get(27) == 1
    assert hm.get(14) == -1
    hm.put(53, 9)
    assert hm._table[2] == [53, 9, "O"]
    assert len(hm) == 3

    hm2 = MyHashMap()
    for k in [23, 45, 16, 26, 40, 14, 5, 12, 9, 25]:
        hm2.put(k, 10 * k)
    assert len(hm2._table) == 25
    assert hm2.get(25) == 250
