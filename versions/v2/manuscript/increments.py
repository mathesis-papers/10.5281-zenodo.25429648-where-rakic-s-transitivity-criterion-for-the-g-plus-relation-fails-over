"""Compare the two additive spans for all reflexive pairs in UT3(F2)."""
from check import m, ring, space, one, zero


def add(x, y):
    return tuple(a ^ b for a, b in zip(x, y))


def span(generators):
    result = {zero}
    for x in generators:
        if x not in result:
            result |= {add(x, y) for y in result}
    return result


total = 0
for (b, v), e in m.items():
    f = m[v, b]
    if m[e, b] != b or m[f, v] != v:
        continue
    p, q = add(one, e), add(one, f)
    actual = span(add(z, b) for z in ring if b in space[z] and m[m[v, z], v] == v)
    corner = {m[m[p, x], q] for x in ring}
    expected = span({m[r, w] for r in ring for w in corner} |
                    {m[w, r] for r in ring for w in corner})
    if actual != expected:
        raise ValueError((b, v))
    total += 1
print(f"Increment spans agree for all {total} reflexive pairs.")

