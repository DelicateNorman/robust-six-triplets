"""Independent local conservation check, inverse recognition and controls."""

import json
from itertools import combinations, product
from build import family, cycles, ORDERS, DATA
from verify import verify, no_duplicates


def flow(L):
    # No interval/XOR test: solve the unreduced integer recurrences.
    pred = [{c[i]: c[i - 1] for i in range(L)} for c in cycles(L)]
    tested = 0
    for u, v in combinations(range(L), 2):
        choices = []
        for p in pred:
            rows = {-1: [], 0: [], 1: []}
            for f in product(range(2), repeat=L):
                diff = [f[y] - f[p[y]] for y in range(L)]
                if any(diff[y] for y in range(L) if y not in (u, v)):
                    continue
                assert diff[v] == -diff[u]
                rows[diff[u]].append(f)
            assert [len(rows[x]) for x in (-1, 0, 1)] == [1, 2, 1]
            choices.append(rows)
        for delta in product((-1, 0, 1), repeat=4):
            if abs(sum(delta)) != 1 or delta.count(0) != 1:
                continue
            for state in product(*(options[d] for d, options in zip(delta, choices))):
                assert any(
                    sum(f[y] for f in state) != 2 for y in range(L) if y not in (u, v)
                )
                tested += 1
    return tested


def check_marks(q):
    # Use actual repeated or missing residues without assuming the Sidon lemma.
    marks = DATA[q][2]
    count = 0
    for row in product(range(3), repeat=4):
        change = [v - 1 for v in row]
        if abs(sum(change)) != 1:
            continue
        for a in set(range(q)) - set(marks):
            if sum(x * (u - a) for x, u in zip(change, marks)) % q:
                continue
            assert sum(x != 0 for x in change) == 3
            count += 1
    return count


def network(m):
    return json.loads(json.dumps({"labels": family(m)}))


def reject(obj):
    try:
        verify(obj)
    except ValueError:
        return
    raise AssertionError("accepted a negative control")


if __name__ == "__main__":
    print("residue tests", {q: check_marks(q) for q in DATA})
    print("recurrence tests", {L: flow(L) for L in ORDERS})
    for m in list(range(106, 260)) + [260, 337, 519, 1000]:
        obj = network(m)
        for row in obj["labels"]:
            row.reverse()
        assert verify(obj) == m
    print("158 inverse checks, including reversed lists")
    for raw in (
        {},
        None,
        {"labels": []},
        {"labels": [[1]] * 6},
        {"labels": [None] * 6},
    ):
        reject(raw)
    try:
        json.loads('{"labels":0,"labels":[]}', object_pairs_hook=no_duplicates)
    except ValueError:
        pass
    else:
        raise AssertionError("duplicate field")
    tested = 6
    for m in [106, 182, 183, 259, 260, 337]:
        for wrong in (False, 0.5, -1, m, "2"):
            obj = network(m)
            obj["labels"][0][0][0] = wrong
            reject(obj)
            tested += 1
        for i in range(3):
            # Deliberate global renumbering still gives a robust graph, but is
            # outside the fixed numbering of this sufficient certificate.
            obj = network(m)
            for row in obj["labels"]:
                for t in row:
                    t[i] = (t[i] + 1) % m
            reject(obj)
            tested += 1
            obj = network(m)
            a, b = obj["labels"][0][0], obj["labels"][0][-1]
            a[i], b[i] = b[i], a[i]
            reject(obj)
            tested += 1
        obj = network(m)
        obj["labels"][0] = obj["labels"][1]
        reject(obj)
        tested += 1
    print(tested, "malformed or noncanonical inputs rejected")
