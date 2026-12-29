"""Finite sanity checks for PROOF.md, using only exact integer/rational operations.

These tests do not establish the asymptotic estimates. To run:
python -I -B audit.py
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb


def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def check_design(points, blocks):
    pairs = Counter()
    for block in blocks:
        require(2 <= len(block) < len(points) and block <= points, ("block", block))
        pairs.update(combinations(sorted(block), 2))
    goal = Counter(combinations(sorted(points), 2))
    require(pairs == goal, ("pairs", list((pairs - goal).items())[:3],
                            list((goal - pairs).items())[:3]))
    return Counter(map(len, blocks))


def restrict(points, blocks, deleted):
    keep = points - deleted
    return check_design(keep, [b & keep for b in blocks if len(b & keep) > 1])


def family25():
    points = set(range(25))
    lines = [{x * 5 + (a * x + b) % 5 for x in range(5)}
             for a in range(5) for b in range(5)]
    lines.extend({x * 5 + y for y in range(5)} for x in range(5))
    require(check_design(points, lines) == {5: 30}, "affine plane")
    blocks = []
    for line in lines:
        if 0 not in line:
            blocks.append(line)
            continue
        a, b, c, d = sorted(line - {0})
        blocks.extend(({0, a, b}, {0, c, d}, {a, c}, {a, d}, {b, c}, {b, d}))
    profile = check_design(points, blocks)
    require(profile == {2: 24, 3: 12, 5: 24}, "replacement")
    center = restrict(points, blocks, {0})
    profiles = [restrict(points, blocks, {x}) for x in points - {0}]
    require(all(t == {2: 23, 3: 11, 4: 5, 5: 19} for t in profiles), "outside")
    others = Counter(max(t.values()) for t in profiles)
    require(center == {2: 36, 5: 24} and others == {23: 24}, "deletion")
    # Reject a duplicate pair, an uncovered pair, and an improper restriction.
    for bad in (blocks + [{0, 1}], blocks[:-1], [points]):
        try:
            check_design(points, bad)
        except ArithmeticError:
            continue
        raise ArithmeticError("accepted a damaged design")
    print("25 points, 300 unique pairs", dict(sorted(profile.items())))
    print("Delete 0", dict(sorted(center.items())), "other maxima", dict(others))
    print("Rejected 3 damaged designs")
    return points, blocks


def family625():
    # F_5[u] with u^2=3. Encode a+b*u by a+5*b.
    def op(i, j, b):
        a0, a1 = i % 5, i // 5
        b0, b1 = j % 5, j // 5
        return ((a0 * b0 + 3 * a1 * b1 + b) % 5
                + 5 * ((a0 * b1 + a1 * b0 + b // 5) % 5))

    points = set(range(625))
    planes = [{25 * x + op(a, x, b) for x in range(25)}
              for a in range(25) for b in range(25)]
    planes.extend({25 * x + y for y in range(25)} for x in range(25))
    require(check_design(points, planes) == {25: 650}, "plane 25")
    lines = [{x * 5 + (a * x + b) % 5 for x in range(5)}
             for a in range(5) for b in range(5)]
    lines.extend({x * 5 + y for y in range(5)} for x in range(5))
    blocks = []
    for outer in planes:
        if 0 not in outer:
            blocks.append(outer)
            continue
        lift = sorted(outer)
        for inside in lines:
            line = {lift[i] for i in inside}
            if 0 not in line:
                blocks.append(line)
                continue
            a, b, c, d = sorted(line - {0})
            blocks.extend(({0, a, b}, {0, c, d}, {a, c}, {a, d}, {b, c}, {b, d}))
    profile = check_design(points, blocks)
    require(profile == {2: 624, 3: 312, 5: 624, 25: 624}, "second level")
    require(restrict(points, blocks, {0}) == {2: 936, 5: 624, 25: 624}, "center")
    counts = Counter()
    for x in points:
        hist = Counter(len(b) - (x in b) for b in blocks)
        hist.pop(1, None)
        counts[max(hist.values())] += 1
    require(counts == {623: 624, 936: 1}, "all single deletions")
    print("625 points, 195000 unique pairs", dict(sorted(profile.items())))
    print("All single deletions, counts by maximum", dict(sorted(counts.items())))


def incidences():
    # Binary rows and columns stand for points and blocks. Empty columns are
    # allowed. Intersections of size at most one are the only hypothesis.
    count = 0
    tests = 0
    for code in range(1 << 16):
        rows = [(code >> (4 * j)) & 15 for j in range(4)]
        if any((u & v).bit_count() > 1 for u, v in combinations(rows, 2)):
            continue
        count += 1
        for mask in range(16):
            n = mask.bit_count()
            deg = [(r & mask).bit_count() for r in rows]
            J = sum(a * a for a in deg)
            require(J <= n * (n - 1) + sum(deg), ("pairs", rows, mask))
            require(J <= 2 * n * n + 4, ("squares", rows, mask))
            for threshold in range(1, 5):
                if threshold * threshold < 2 * n:
                    continue
                I = sum(a for a in deg if a >= threshold)
                require(I <= 2 * n, ("absorption", rows, mask, threshold))
            tests += 1
    require((count, tests) == (18521, 296336), "matrix counts")
    print("Linear matrices", count, "column selections", tests)


def condition():
    # Direct ratio for every pattern with r deletions on u specified points.
    count = 0
    for v in range(2, 33):
        for d in range(1, v):
            for u in range(v + 1):
                for r in range(max(0, d - v + u), min(u, d) + 1):
                    left = comb(v - u, d - r) * v**u * (v - u + 1)
                    right = (v + 1) * comb(v, d) * d**r * (v - d)**(u - r)
                    require(left <= right, ("conditioning", v, d, u, r))
                    count += 1
    print("Exact conditioning comparisons", count)


def binomial(m, j, a, b):
    # Probability of j successes, parameter a/b.
    if not 0 <= j <= m:
        return Fraction(0)
    return Fraction(comb(m, j) * a**j * (b - a)**(m - j), b**m)


def envelope():
    count = 0
    for a, b in ((1, 2), (3, 5), (7, 8), (31, 32), (499, 500)):
        p = Fraction(a, b)
        mass = [[binomial(m, j, a, b) for j in range(29)] for m in range(82)]
        for j in range(1, 29):
            row = [r[j] for r in mass]
            variation = sum(abs(r[j] - r[j - 1]) for r in mass[:-1])
            require(p * variation == 2 * max(row) - row[-1], ("variation", p, j))
            for h in range(1, min(8, j) + 1):
                actual = sum(max(r[j - h:j + 1]) for r in mass[:-1])
                budget = 1 + 2 * sum(max(r[t] for r in mass)
                                      for t in range(j - h + 1, j + 1))
                require(p * actual <= budget, ("envelope", p, j, h))
                count += 1
    print("Binomial envelopes", count)


def exposure(points, blocks):
    # Sample d=3 in all possible ways. After each possible prefix, compute
    # every conditional mean directly and compare to the transposition bound.
    guarded = {0, 1, 5}
    free = sorted(points - guarded)
    require(max(len(b & guarded) for b in blocks) == 2, "triple")
    count = 0
    d = 3
    for target in range(2, 6):
        group = [b for b in blocks if target <= len(b) <= target + d]
        degree = {x: sum(x in b for b in group) for x in free}
        J = sum(a * a for a in degree.values())
        values = {frozenset(s): sum(len(b.difference(s)) == target for b in group)
                  for s in combinations(free, d)}
        for length in range(d):
            for prefix in combinations(free, length):
                rem = sorted(set(free).difference(prefix))
                g = {}
                for x in rem:
                    total = sum(values[frozenset(prefix + (x,) + later)]
                                for later in combinations(set(rem) - {x}, d - length - 1))
                    g[x] = Fraction(total, comb(len(rem) - 1, d - length - 1))
                for x, y in combinations(rem, 2):
                    require(abs(g[x] - g[y]) <= degree[x] + degree[y],
                            ("transposition", prefix, x, y))
                mean = sum(g.values()) / len(rem)
                var = sum((y - mean)**2 for y in g.values()) / len(rem)
                require(len(rem) * var <= 2 * J, ("variance", prefix))
                count += 1
    print("Conditional mean tables", count)


if __name__ == "__main__":
    exposure(*family25())
    family625()
    incidences()
    condition()
    envelope()
    print("All finite checks passed.")
