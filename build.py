"""Construct six-label robust networks. Paths within each part start at zero."""

import json
import sys
from itertools import combinations

# Single-sum seed parameters from Li and Liu, S4.1 and certificates.md.
# Last tuple in each entry is our choice of marked first-part rows.
DATA = {
    13: (2, (0, 1, 2, 4, 5, 8), (0, 1, 3, 9)),
    19: (3, (0, 1, 3, 12, 14, 15), (0, 1, 3, 7)),
    23: (2, (0, 1, 2, 9, 10, 11), (0, 1, 3, 7)),
}
CODES = tuple(combinations(range(4), 2))
# Each string lists sheets in forward cyclic order; the first cycle is natural.
ORDERS = {
    6: ("012453", "031524", "041325"),
    7: ("0124365", "0314526", "0325164"),
    8: ("07613425", "02471635", "03265471"),
    9: ("016354782", "023864175", "046812537"),
    10: ("0573829614", "0439628517", "0861497523"),
}


def cycles(L):
    return (tuple(range(L)),) + tuple(tuple(map(int, s)) for s in ORDERS[L])


def base(q):
    slope, shifts, _ = DATA[q]
    return [
        [(a, (a * slope + s) % q, (-(slope + 1) * a - s) % q) for a in range(q)]
        for s in shifts
    ]


def cover(sizes):
    # The A path at each marked position moves forward in its own cycle.
    offsets = [sum(sizes[:i]) for i in range(len(sizes))]
    successor = [dict(zip(c, c[1:] + c[:1])) for c in cycles(len(sizes))]
    H = [[] for _ in CODES]
    for y, q in enumerate(sizes):
        for h, M in enumerate(base(q)):
            for a, b, c in M:
                path = offsets[y] + a
                for bit in CODES[h]:
                    if a == DATA[q][2][bit]:
                        w = successor[bit][y]
                        path = offsets[w] + DATA[sizes[w]][2][bit]
                H[h].append((path, offsets[y] + b, offsets[y] + c))
    return H


def decomposition(m):
    for L in range(6, 11):
        for k in range(L + 1):
            for j in range(L - k + 1):
                if 13 * L + 6 * j + 10 * k == m:
                    return (13,) * (L - j - k) + (19,) * j + (23,) * k
    raise ValueError("not among the direct sizes")


def graft(guest):
    # Host of six equal sheets. Retain the guest paths first in every part.
    # The three deleted host paths are A0, B0 (sheet zero), C13 (sheet one).
    host = cover((13,) * 6)
    q = len(guest[0])
    output = []
    for internal, inherited in zip(guest, host, strict=True):
        (anchor,) = [e for e in internal if e[0] == 0]
        row = [e for e in internal if e[0] != 0]
        for t in inherited:
            row.append(
                tuple(
                    hit if v == p else q + v - int(v > p)
                    for v, p, hit in zip(t, (0, 0, 13), anchor)
                )
            )
        output.append(row)
    return output


def family(m):
    if type(m) is not int or m < 106:
        raise ValueError("expected integer m>=106")
    repeats = (m - 106) // 77
    G = cover(decomposition(m - 77 * repeats))
    for _ in range(repeats):
        G = graft(G)
    return G


if __name__ == "__main__":
    print(json.dumps({"labels": family(int(sys.argv[1]))}))
