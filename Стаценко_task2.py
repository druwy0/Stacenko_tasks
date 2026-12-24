import random
import string

N = 31  # число ячеек таблицы
M = 8   # длина случайной строки


def my_hash(key, size):
    # полиномиальный хеш по схеме Горнера
    h = 0
    for ch in key:
        h = (h * 131 + ord(ch)) % size
    return h


class HashTable:
    def __init__(self, size):
        self.size = size
        self.buckets = [[] for _ in range(size)]

    def insert(self, key):
        idx = my_hash(key, self.size)
        if key not in self.buckets[idx]:
            self.buckets[idx].append(key)

    def __contains__(self, key):
        idx = my_hash(key, self.size)
        return key in self.buckets[idx]

    def __iter__(self):
        self._idx = 0
        return self

    def __next__(self):
        if self._idx >= self.size:
            raise StopIteration
        length = len(self.buckets[self._idx])
        self._idx += 1
        return length


def random_string(m):
    chars = string.ascii_lowercase + string.digits
    return "".join(random.choice(chars) for _ in range(m))


random.seed(2026)  # чтобы результат повторялся при каждом запуске

keys = set()
while len(keys) < N * N:
    keys.add(random_string(M))

table = HashTable(N)
for key in sorted(keys):
    table.insert(key)

lengths = list(table)

print("Длины цепочек:")
for i, length in enumerate(lengths):
    print(f"ячейка {i}: {length}")

print("Всего строк:", sum(lengths))
print("min:", min(lengths))
print("max:", max(lengths))
print("Пустых ячеек:", lengths.count(0))

word = min(keys)
print(f"{word} in table:", word in table)
print("hello_world in table:", "hello_world" in table)
