class MyHashMap:
    """Taula de hash oberta (encadenament separat) amb redimensionament."""

    def __init__(self, cap=13):
        self._table = cap * [None]
        self._n = 0

    def _hash_function(self, key):
        return key % len(self._table)

    def _bucket_put(self, j, key, value):
        bucket = self._table[j]
        if bucket is None:
            self._table[j] = [[key, value]]
            self._n += 1
            return
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self._n += 1

    def _bucket_get(self, j, key):
        bucket = self._table[j]
        if bucket is None:
            return -1
        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        return -1

    def _bucket_remove(self, j, key):
        bucket = self._table[j]
        if bucket is None:
            return
        for i, pair in enumerate(bucket):
            if pair[0] == key:
                bucket.pop(i)
                self._n -= 1
                if len(bucket) == 0:
                    self._table[j] = None
                return

    def _resize(self, c):
        old_table = self._table
        self._table = c * [None]
        self._n = 0
        for bucket in old_table:
            if bucket is not None:
                for key, value in bucket:
                    j = self._hash_function(key)
                    self._bucket_put(j, key, value)

    def put(self, key: int, value: int) -> None:
        j = self._hash_function(key)
        self._bucket_put(j, key, value)
        if self._n > len(self._table) // 2:
            self._resize(2 * len(self._table) - 1)

    def get(self, key: int) -> int:
        j = self._hash_function(key)
        return self._bucket_get(j, key)

    def remove(self, key: int) -> None:
        j = self._hash_function(key)
        self._bucket_remove(j, key)

    def __len__(self):
        return self._n


if __name__ == "__main__":
    hm = MyHashMap()
    hm.put(40, 7)
    hm.put(14, 3)
    assert hm.get(14) == 3
    assert hm.get(40) == 7
    assert hm.get(27) == -1
    hm.put(14, 99)
    assert hm.get(14) == 99
    hm.remove(40)
    assert hm.get(40) == -1
    assert len(hm) == 1

    hm2 = MyHashMap()
    for k in [23, 45, 16, 26, 40, 14, 5, 12, 9, 25]:
        hm2.put(k, 10 * k)
    assert len(hm2._table) == 25
    assert hm2._table[0] == [[25, 250]]
