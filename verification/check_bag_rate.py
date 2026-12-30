"""Check two Littlewood–Richardson branchings and the finite rate bound.

Run with Python 3.10+ using only the standard library. All tests use integers.
"""
from functools import cache
from math import comb, factorial


def shapes(n, width=None):
    if n == 0:
        yield ()
        return
    for row in range(min(n, width or n), 0, -1):
        for tail in shapes(n - row, row):
            yield (row,) + tail


@cache
def dim(shape):
    """Specht dimension by removing the largest entry of a standard tableau."""
    if not shape:
        return 1
    total = 0
    for i, row in enumerate(shape):
        if i + 1 == len(shape) or row > shape[i + 1]:
            smaller = shape[:i] + (row - 1,) + shape[i + 1:]
            total += dim(tuple(filter(None, smaller)))
    return total


def lr(outer, inner, content):
    """Count lattice words of semistandard tableaux of shape outer/inner."""
    assert sum(outer) == sum(inner) + sum(content)
    if len(inner) > len(outer) or any(x > y for x, y in zip(inner, outer)):
        return 0
    start = inner + (0,) * (len(outer) - len(inner))
    cells = [(i, j) for i, row in enumerate(outer)
             for j in reversed(range(start[i], row))]
    used = [0] * len(content)
    entries = {}

    def visit(k):
        if k == len(cells):
            return 1
        i, j = cells[k]
        count = 0
        for x, limit in enumerate(content):
            if used[x] == limit or (x and used[x] == used[x - 1]):
                continue
            if entries.get((i - 1, j), -1) < x <= entries.get((i, j + 1), len(content)):
                entries[i, j] = x
                used[x] += 1
                count += visit(k + 1)
                used[x] -= 1
                del entries[i, j]
        return count

    return visit(0)


def branching(top, t):
    m = sum(top)
    coeff = {(x, c): lr(top, x, c) for x in shapes(m - t) for c in shapes(t)}
    assert sum(dim(x) * dim(c) * v for (x, c), v in coeff.items()) == dim(top)
    assert sum(v * v for v in coeff.values()) <= comb(m, t)
    return coeff


def check_small():
    n, t = 6, 3
    lam = mu = (3, 2, 1)
    d, nu = max((lr(y, lam, mu), y) for y in shapes(2 * n))
    p, q = branching(lam, t), branching(nu, t)
    a, g, lost = [list(shapes(m)) for m in (n - t, 2 * n - t, t)]
    assert (d, nu) == (4, (5, 4, 2, 1))
    assert p[(2, 1), (2, 1)] == q[(4, 3, 2), (2, 1)] == 2
    assert sum(v**2 for v in p.values()) == 8
    assert sum(v**2 for v in q.values()) == 32
    # Pair branches with the same lost shape. The list can include zero maps.
    r = sum(p[x, c] * q[y, c] for x in a for y in g for c in lost)
    assert r**2 <= len(a) * len(g) * comb(n, t) * comb(2 * n, t)
    # Row contraction bound on the output norm, before dividing by d f_lam.
    b = max(dim(x) * sum(dim(c) * q[y, c] for c in lost) for x in a for y in g)
    assert b**2 <= factorial(n - t) * factorial(t) * comb(2 * n, t)
    assert (r, b, d * dim(lam)) == (63, 12, 64)
    print(f"n={n}, t={t}, nu={nu}, D={d}, Kraus list={r}, row bound={b}/{d * dim(lam)}")


def partition_counts(limit):
    """Euler's pentagonal recurrence, adding a pair of offsets at a time."""
    terms = []
    for k in range(1, limit + 1):
        left = k * (3 * k - 1) // 2
        if left > limit:
            break
        sign = 1 if k % 2 else -1
        terms.extend([(left, sign), (left + k, sign)])
    counts = [1]
    for m in range(1, limit + 1):
        value = 0
        for offset, sign in terms:
            if offset > m:
                break
            value += sign * counts[m - offset]
        counts.append(value)
    return counts


def certificate(n, p):
    t, k = n // 8, n // 10
    # The fourth power of the infidelity bound is numerator / denominator.
    factor = p[n - t] * p[2 * n - t] * p[n]**3 * p[2 * n]
    numerator = (1 << (2 * k)) * factor * comb(2 * n, t)**2
    denominator = comb(2 * n, n)
    # Find the largest z with numerator * 2^(4z) <= denominator, capping at 1.
    ratio = max(1, denominator // numerator)
    z = (ratio.bit_length() - 1) // 4
    assert z == 0 or numerator << (4 * z) <= denominator
    assert numerator << (4 * (z + 1)) > denominator
    print(f"n={n}, t={t}, k={k}, certified infidelity <= 2^(-{z})")
    return z


if __name__ == "__main__":
    check_small()
    counts = partition_counts(8192)
    assert counts[:13] == [len(list(shapes(m))) for m in range(13)]
    for size, expected in ((3072, 24), (4096, 87)):
        exponent = certificate(size, counts)
        assert exponent == expected
