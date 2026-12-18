"""Recognize outputs of the six-label construction, allowing edge reorderings.

This is a sufficient test, not a classifier for all robust networks.
Use the bundled finite certificate checks to validate the fixed tables.
"""

import json
import sys
from itertools import combinations
from build import DATA, CODES, decomposition, cycles


def need(test):
    if not test:
        raise ValueError("outside this certified family")


def direct(maps, sizes):
    # Read by B path. B,C determine the pre-move A row by the charge rule.
    offsets = [sum(sizes[:i]) for i in range(len(sizes))]
    order = cycles(len(sizes))
    for label, lookup in enumerate(maps):
        for u, q in enumerate(sizes):
            slope, shifts, marks = DATA[q]
            off = offsets[u]
            for b in range(q):
                B = off + b
                a1, c1 = lookup[B]
                c = c1 - off
                need(0 <= c < q)
                a = (-b - c) % q
                need((b - slope * a) % q == shifts[label])
                if a not in marks or marks.index(a) not in CODES[label]:
                    need(a1 == off + a)
                else:
                    j = marks.index(a)
                    cycle = order[j]
                    v = cycle[(cycle.index(u) + 1) % len(sizes)]
                    need(a1 == offsets[v] + DATA[sizes[v]][2][j])


def undo(maps, q):
    # Guest on 0..q-1, anchor A0. The three entry coordinates need
    # not occur on a single inherited edge.
    pins = (0, 0, 13)
    host_maps, guest_maps = [], []
    for lookup in maps:
        host = {}
        guest = {}
        anchor = [None] * 3
        for b, (a, c) in lookup.items():
            if 0 < a < q:
                need(b < q and c < q)
                guest[b] = a, c
                continue
            t = []
            for j, v in enumerate((a, b, c)):
                if v < q:
                    need(anchor[j] is None)
                    anchor[j] = v
                    t.append(pins[j])
                else:
                    t.append(v - q + int(v - q >= pins[j]))
            x, y, z = t
            need(y not in host)
            host[y] = x, z
        need(len(host) == 78 and len(guest) == q - 1)
        need(None not in anchor and anchor[0] == 0 and anchor[1] not in guest)
        guest[anchor[1]] = 0, anchor[2]
        host_maps.append(host)
        guest_maps.append(guest)
    direct(host_maps, (13,) * 6)
    return guest_maps


def verify(obj):
    need(type(obj) is dict and set(obj) == {"labels"})
    data = obj["labels"]
    need(type(data) is list and len(data) == 6 and type(data[0]) is list)
    m = len(data[0])
    need(m >= 106)
    maps = []
    pairs = set()
    for row in data:
        need(type(row) is list and len(row) == m)
        for t in row:
            need(type(t) is list and len(t) == 3)
            need(all(type(x) is int and 0 <= x < m for x in t))
            for i, j in combinations(range(3), 2):
                key = (i, j, t[i], t[j])
                need(key not in pairs)
                pairs.add(key)
        need(all(len(set(xs)) == m for xs in zip(*row)))
        maps.append({b: (a, c) for a, b, c in row})
    n = m
    while n > 182:
        n -= 77
        maps = undo(maps, n)
    direct(maps, decomposition(n))
    return m


def no_duplicates(items):
    out = dict(items)
    need(len(out) == len(items))
    return out


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as stream:
        m = verify(json.load(stream, object_pairs_hook=no_duplicates))
    print("recognized six-label construction, part size", m)
