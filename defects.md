# Rejection of a single error

## No error or only marked errors in the first part

Here all sheets are good. Equation (1) gives $\sum_y b_i(y)=L$ for each $i$. Thus if there is a double and a hole they must have the same index $i$. The other three functions are constant by (1). The fourth is then constant too since on every sheet the sum of bits is two. With no defects all four functions are immediately constant. Either way we have a prescribed selection, so there are no actual defects.

## Error in the second or third part

Since every edge uses $B,C$ in the same sheet, the double and hole must share a sheet. Every other sheet is good and all actual first-part counts are one. Thus (1) has zero right side except possibly on one sheet for each bit, forcing it to vanish everywhere. In the exceptional sheet the projected $A$ residues now also run through the whole group. Summing charges there forbids a single double and hole in $B$ or $C$.

## First-part error involving unmarked rows

Let $T$ be the set of sheets with an actual error at an unmarked first coordinate. All sheets outside $T$ are good. Suppose first $|T|=1$. For each marked index without an actual error, (1) forces the projected counts everywhere to be one, because only one sheet can have nonzero difference. There is at most one other marked index. If both errors are unmarked, they now give a prohibited projected single defect. If just one is unmarked, conservation of the number of edges in that sheet forces the remaining marked index to compensate the unmarked discrepancy. Again a single projected defect is impossible.

It remains that $T=\{u,v\}$ with $u\ne v$; take the unmarked double to be on $u$. All actual marked counts are one. Put $\Delta_i=n_i(u)-1$. Summation of (1) gives $n_i(v)-1=-\Delta_i$. Each $\Delta_i\in\{-1,0,1\}$ and $\sum_i\Delta_i=-1$. A single nonzero entry would give a projected single defect on $u$. Thus exactly three entries are nonzero.

For each of these three indices, (1) says that the binary $f_i$ changes value just on arrival at $u$ and at $v$ along its cycle. Off $T$ it equals the indicator of $I_i(u,v)$ or its complement. The fourth bit is constant. Hence the parity of the four-bit sum is nonconstant off $T$ by the cycle certificate. But every such sheet is good and has bit sum two. This contradiction exhausts the possibilities.

No step compares charges in two different groups of residues. In particular all choices of the layer sizes are allowed.
