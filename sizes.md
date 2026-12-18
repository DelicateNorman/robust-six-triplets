# Obtaining every size from 106 onward

Each $106\le m\le182$ is $13L+6j+10k$ with $6\le L\le10$, $j,k\ge0$, $j+k\le L$. Use $j$ sheets of size 19, $k$ of size 23 and the rest of size 13. For a short verification take $L$ maximal with the parity of $m$ and $13L\le m-16$. Then $L\ge6$, and cap $L$ at 10 for even sizes and 9 for odd ones. Before the cap, $(m-13L)/2$ is in $[8,20]$. After the cap it is at most 32 for the odd case and 26 for the even case. Every integer $z$ in $[8,32]$ is $3j+5k$ with $j\le4$: take $j$ in $[0,4]$ congruent to $2z$ modulo five. Then $k=(z-3j)/5$ is nonnegative (the numerator is a multiple of five at least $-4$). Moreover $j+k=(z+2j)/5$ is at most 5 before the cap and at most 8 when capped, as required.

## Adding 77

Use six sheets of size 13 as a host of size 78. Choose any host first vertex $v_A$, a second vertex $v_B$ on sheet zero and a third $v_C$ on sheet one. For a robust six-label guest of size $q$, choose a first vertex $a_*$. In label $h$ let $e_h$ be the unique guest edge containing $a_*$. Apply the Li–Liu graft:

* Replace the three chosen host vertices by the three guest parts. In every host edge of label $h$ replace each chosen vertex present by the corresponding coordinate of $e_h$. These are the inherited edges.
* Include the internal guest edges, omitting $e_h$ for each $h$.

Each label still partitions the paths. Inherited edges contract to distinct host edges. An internal edge uses a guest first vertex different from $a_*$; an inherited one cannot. Thus all edges remain distinct and each part has size $q+77$.

## Why this interface is safe

Let a selection of $q+77$ edges have at most one hole, with $k$ internal edges. The $q-1$ guest first vertices other than $a_*$ can be hit only internally, and those are the only first vertices available internally. Hence $q-2\le k\le q$.

* If $k=q$, the first part has a double at a nonanchor and the second and third parts have no defect. Those $q$ internal edges alone give a forbidden guest selection missing $a_*$.
* If $k=q-2$, a first nonanchor is missing. The other two groups are exact. Contracting the inherited edges therefore gives host counts in $B,C$ that are one except for a double at $v_B$ and $v_C$ respectively. This is impossible: on every sheet the two host counts summed within that sheet are equal, whereas the doubles are on different sheets.
* If $k=q-1$, contraction of the inherited edges gives 78 host edges with at most one hole. Each contracted count minus one is the sum of the deviations from one on that planted part, so contraction cannot increase the hole count. Host robustness forces a prescribed matching $h$. In the guest parts, the inherited hits together are exactly $e_h$. Adding it to the internal selection gives a guest selection with at most one hole, hence the prescribed matching of the same label. This gives just the prescribed grafted matching.

Thus we can repeatedly add 77. This uses the surplus obstruction in our original [graft note](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/801bb00811c4ec6b30ba924d7a48df16259ca3b4/triplets/graft.md), now excluded by sheet balance rather than an omitted charge.
