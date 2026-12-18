# The construction

## Affine seeds

Each sheet $y$ independently chooses a size $q$ from the table. It has its own copies of $\mathbb Z/q$ in each part $A,B,C$. In that sheet the six labels in order have shifts $s$ in the order listed. The unmodified triples for shift $s$ are
$$
 (a,\lambda a+s,-(\lambda+1)a-s),\qquad a\in\mathbb Z/q.
$$

| $q$ | $\lambda$ | shifts | marked rows $D$ in order |
|:--:|:--:|:--|:--|
| 13 | 2 | 0,1,2,4,5,8 | 0,1,3,9 |
| 19 | 3 | 0,1,3,12,14,15 | 0,1,3,7 |
| 23 | 2 | 0,1,2,9,10,11 | 0,1,3,7 |

The first three columns are from [Li and Liu's certificate table](https://github.com/xliu2022/xliu2022.github.io/blob/1fa53f858121889bf3fef00c86e52ab27573a257/GHZ_supplementary_data/certificates.md). Both slopes $\lambda$ and $\lambda+1$ are units. Two coordinates determine the third by the charge sum and hence determine the label. The six classes are the only perfect matchings, as verified again below.

## Moving four rows

Use $L\in\{6,7,8,9,10\}$ sheets numbered from zero. Give the six labels the respective bit supports $01,02,03,12,13,23$, i.e. the six two-element subsets of $\{0,1,2,3\}$. Take the following cycles $P_i$ of the sheets. The first, $P_0$, always runs in natural increasing order. Each digit in a string maps to the next, with wraparound.

| $L$ | $P_1$ | $P_2$ | $P_3$ |
|:--:|:--|:--|:--|
| 6 | 012453 | 031524 | 041325 |
| 7 | 0124365 | 0314526 | 0325164 |
| 8 | 07613425 | 02471635 | 03265471 |
| 9 | 016354782 | 023864175 | 046812537 |
| 10 | 0573829614 | 0439628517 | 0861497523 |

For label $h$ leave $B,C$ unchanged. A first coordinate in the $i$th marked row of sheet $y$ moves to the $i$th marked row of sheet $P_i(y)$ if bit $i$ of $h$ is one. All other first coordinates stay put. Row indices start at zero, so a move can change the numerical residue. The operation permutes the first part for each label, and the $B,C$ pair still determines the original edge. Thus we have six disjoint perfect matchings.

**Cycle certificate.** For distinct $u,v$ let $I_i(u,v)$ denote the sheets strictly between $u$ and $v$ going forward in $P_i$. For any three different indices, the parity of membership in their three intervals is nonconstant on the other $L-2$ sheets. An exact finite check is given below.
