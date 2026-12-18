# Finite checks needed in the proof

## Only six seed matchings

For each listed size $q$ let $E$ be the $6q$ base triples. Starting with $U$ the full vertex set, evaluate $F(\varnothing)=1$ and otherwise
$$
 F(U)=\sum_{e\in E:\,v\in e\subseteq U}F(U\setminus e)
$$
at a vertex $v\in U$ of minimum available degree. Each perfect matching uses exactly one of those edges. An implementation that also records each matching is [finite.py](finite.py). For an independent computation, [rows.cpp](rows.cpp) visits the first coordinates in increasing order, carrying used second and third coordinates as masks. A choice of a shift at the next row determines both. Reject collisions and count every completion. Neither implementation identifies matchings up to symmetry or assumes rigidity.

| $q$ | minimum-degree calls | fixed-order calls | complete matchings |
|:--:|--:|--:|--:|
| 13 | 1,462 | 36,385 | 6 |
| 19 | 10,607 | 2,052,222 | 6 |
| 23 | 29,700 | 74,611,862 | 6 |

Every completion was monochromatic, one per initial shift. These are checks of the existing seeds, not new seed claims.

## Interval test

For each $0\le u<v<L$, rotate each cycle string to start at $u$. Read off the four sets strictly before $v$ after deleting $u$. For each choice of three, the size of their symmetric difference is between 1 and $L-3$ inclusive. This is the entire test; reversing the endpoints complements each set relative to the other $L-2$ sheets. The numbers of tests in increasing order of $L$ are $60,84,112,144,180$, all passed by [finite.py](finite.py).

Independently [audit.py](audit.py) enumerates the full binary functions $f_i$ and directly evaluates (1). At each endpoint pair, keep only functions with zero difference off the pair. For the three changing indices take either sign pattern with sum $1$ or $-1$; the fourth function is constant. None of the resulting 6,960 tests permits sum two at every other sheet. The same script checks the residue constraints, including unmarked repeats and omissions, and exercises the implementation of the recursive construction and the input checker.

The finite work certifies the ingredients. The reduction from arbitrary many-edge selections is the balance and defect argument, not an extrapolation of the checks.
