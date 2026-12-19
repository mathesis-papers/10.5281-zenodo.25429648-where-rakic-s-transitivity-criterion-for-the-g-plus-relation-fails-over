"""Exhaustive check of the upper triangular example over F_2."""
from itertools import product

positions = [(i, j) for i in range(3) for j in range(i, 3)]
ring = list(product(range(2), repeat=6))
zero = (0,) * 6
one = (1, 0, 0, 1, 0, 1)
a = (1, 0, 0, 0, 0, 0)
b = (1, 0, 0, 1, 0, 0)
c = (1, 0, 1, 1, 0, 0)


def multiply(x, y):
    left, right = dict(zip(positions, x)), dict(zip(positions, y))
    return tuple(sum(left[i, k] * right[k, j] for k in range(i, j+1)) % 2
                 for i, j in positions)


m = {(x, y): multiply(x, y) for x in ring for y in ring}
g = {x: u for x, u in m if m[x, u] == m[u, x] == one}
units = len(g)
g.update({zero: zero, a: a, b: c})
space = {y: {m[y, r] for r in ring} & {m[r, y] for r in ring} for y in ring}
edges = set()
for x, u in g.items():
    if m[m[x, u], x] != x or m[m[u, x], u] != u:
        raise ValueError("Invalid selection")
    for y in ring:
        if x in space[y] and m[m[m[x, u], y], m[u, x]] == x:
            edges.add((x, y))

chains = [(x, y, z) for x, y, z in product(ring, repeat=3)
          if (x, y) in edges and (y, z) in edges]
failures = sum((x, z) not in edges for x, y, z in chains)
witnesses = [h for h in ring if m[m[a, h], a] == a and
             m[h, a] == m[h, c] and m[a, h] == m[c, h]]
if failures or witnesses or b == one or not {(a, b), (b, one)} <= edges:
    raise ValueError("Counterexample failed")
print(f"Elements {len(ring)}, units {units}, support {len(g)}, comparisons {len(edges)}")
print(f"Triples {len(ring)**3}, chains {len(chains)}, transitivity failures {failures}")
print(f"a <= b <= 1 with b != 1, minus witnesses for a below c {len(witnesses)}")

