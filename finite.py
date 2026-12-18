"""Small certificates for the lifting theorem, no third-party modules."""

from itertools import combinations, permutations, product
from build import DATA, CODES, ORDERS, base, cycles, decomposition


def partitions(Ms, n):
    assert all(
        len(m) == n and all(sorted(c) == list(range(n)) for c in zip(*m)) for m in Ms
    )
    for i, j in combinations(range(3), 2):
        assert len({(e[i], e[j]) for m in Ms for e in m}) == n * len(Ms)


def matchings(Ms):
    # Exact cover on individual vertices, branching at lowest residual degree.
    n = len(Ms[0])
    masks = [0] * (3 * n)
    for e, t in enumerate(t for m in Ms for t in m):
        for j, x in enumerate(t):
            masks[j * n + x] |= 1 << e
    vertices = [sum(1 << (j * n + x) for j, x in enumerate(t)) for m in Ms for t in m]
    conflicts = [
        masks[x] | masks[n + y] | masks[2 * n + z] for m in Ms for x, y, z in m
    ]
    nodes = 0

    def visit(left, allowed, chosen):
        nonlocal nodes
        nodes += 1
        if not left:
            yield chosen
            return
        v = left
        best = allowed
        while v:
            one = v & -v
            opts = masks[one.bit_length() - 1] & allowed
            if not opts:
                return
            if opts.bit_count() < best.bit_count():
                best = opts
            v ^= one
        while best:
            one = best & -best
            i = one.bit_length() - 1
            yield from visit(left ^ vertices[i], allowed & ~conflicts[i], chosen | one)
            best ^= one

    solutions = list(visit((1 << (3 * n)) - 1, (1 << (n * len(Ms))) - 1, 0))
    assert sorted(solutions) == [((1 << n) - 1) << (n * j) for j in range(len(Ms))]
    return len(solutions), nodes


def multiplicities(q, D):
    assert len({(a - b) % q for a in D for b in D if a != b}) == 12
    count = 0
    for row in product(range(4), repeat=4):
        if sum(row) != 4 or row.count(3) > 1:
            continue
        count += 1
        if sum((u - 1) * a for u, a in zip(row, D)) % q == 0:
            assert row == (1,) * 4
    return count


def parity(cycles):
    L = len(cycles[0])
    assert all(sorted(c) == list(range(L)) for c in cycles)
    count = 0
    for a, b in combinations(range(L), 2):
        bits = []
        for c in cycles:
            start = c.index(a)
            segment = c[start:] + c[:start]
            bits.append(set(segment[1 : segment.index(b)]))
        for i, j, k in combinations(range(4), 3):
            odd = bits[i] ^ bits[j] ^ bits[k]
            if not 0 < len(odd) < L - 2:
                raise ValueError((a, b, i, j, k))
            count += 1
    return count


if __name__ == "__main__":
    assert len(CODES) == len(set(CODES)) == 6
    for q in DATA:
        Ms = base(q)
        partitions(Ms, q)
        assert all(sum(t) % q == 0 for M in Ms for t in M)
        print(
            "seed",
            q,
            "matches and nodes",
            matchings(Ms),
            "multiplicities",
            multiplicities(q, DATA[q][2]),
            flush=True,
        )
    bad = 0
    for L in ORDERS:
        c = cycles(L)
        print("sheets", L, "endpoint/triple checks", parity(c))
        for i, j in permutations(range(4), 2):
            try:
                parity([u if k != j else c[i] for k, u in enumerate(c)])
            except ValueError:
                bad += 1
    assert bad == 60
    for m in range(106, 183):
        sizes = decomposition(m)
        assert (
            all(q in DATA for q in sizes) and len(sizes) in ORDERS and sum(sizes) == m
        )
    print("rejected", bad, "repeated-cycle controls; direct interval 106..182 checked")
