# Adapted from PC-5216 verify.py (Apache-2.0). Changes and source are in log.md.
"""Exact tests of the internal marks in (3) and (7). Standard library."""
from fractions import Fraction as Q
from itertools import product

V = range(3)
stable = list(product((0, -1), repeat=3))  # -1 is a sleeper


def plus(v, i):
    v = list(v)
    v[i] = abs(v[i]) + 1
    return tuple(v)


def solve(rows, n):
    for k in range(n):
        pivot = rows[k][k]
        assert pivot
        rows[k] = [v / pivot for v in rows[k]]
        for j in range(n):
            if k != j and rows[j][k]:
                rows[j] = [v - rows[j][k] * w for v, w in zip(rows[j], rows[k])]
    return [row[n:] for row in rows]


def absorption(s, drop):
    # First active site, exact first-step equations, at most four particles.
    states = [v for v in product(range(-1, 5), repeat=3)
              if max(v) > 0 and sum(map(abs, v)) <= 4]
    pos = {v: i for i, v in enumerate(states + stable)}
    rows = []
    for i, v in enumerate(states):
        row = [Q(0)] * len(pos)
        row[i] = Q(1)
        j = next(j for j in V if v[j] > 0)
        t = s if v[j] == 1 else Q(0)
        w = list(v)
        if t:
            w[j] = -1
            row[pos[tuple(w)]] -= t
        w[j] = v[j] - 1
        for y in (j - 1, j + 1):
            if not drop(j, y):
                dest = plus(w, y) if y in V else tuple(w)
                row[pos[dest]] -= (1 - t) / 2
        rows.append(row)
    data = solve(rows, len(states))
    ans = {v: [-a for a in b] for v, b in zip(states, data)}
    ans.update({v: [Q(v == z) for z in stable] for v in stable})
    assert all(min(row) >= 0 and sum(row) <= 1 for row in ans.values())
    return ans


def move(v, i, law, drop):
    return [sum(law[plus(v, y) if y in V else v][k] / 2
                for y in (i - 1, i + 1) if not drop(i, y))
            for k in range(len(stable))]


def check(s):
    pi = absorption(s, lambda j, y: False)[(1, 1, 1)]
    assert sum(pi) == 1
    for D in ([1], [0, 1], [1, 2]):
        def mark(j, y):
            return j in D and y not in D
        ordinary = absorption(s, mark)
        idx = {(i, v): a for a, (i, v) in enumerate(product(D, stable))}
        rows = []
        for i in D:
            def ret(j, y):
                return y == i

            def either(j, y):
                return ret(j, y) or mark(j, y)
            stop = absorption(s, either)
            first = absorption(s, ret)
            lhs = rhs = Q(0)
            for v, prob in zip(stable, pi):
                col = [Q(v == z) for z in stable]
                if v[i]:
                    z = list(v)
                    z[i] = 0
                    a = move(tuple(z), i, stop, either)
                    b = move(tuple(z), i, first, ret)
                    col = [x + (1-s) * y for x, y in zip(col, a)]
                    rhs += prob * (1-s) * (sum(b) - sum(a))
                else:
                    col = [(1-s) * x for x in col]
                lhs += prob * (1 - sum(col))
                row = [Q(0)] * (len(idx) + 1)
                row[idx[i, v]] = Q(1)
                for y in (i - 1, i + 1):
                    if y not in D:
                        row[-1] += sum(col) / 2
                    else:
                        for z, w in zip(stable, col):
                            row[idx[y, z]] -= w / 2
                rows.append(row)
            assert lhs == rhs and rhs >= 0
        path = solve(rows, len(idx))
        for i in D:
            left = 1 - sum(p * sum(ordinary[plus(v, i)]) for v, p in zip(stable, pi))
            right = sum(p * path[idx[i, v]][0] for v, p in zip(stable, pi))
            assert 0 < left == right < 1


if __name__ == "__main__":
    for s in (Q(1, 5), Q(1, 2), Q(4, 5)):
        check(s)
    print("15 path identities and 15 no-return identities verified exactly.")
