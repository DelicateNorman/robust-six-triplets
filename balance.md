# Local balance

Fix a selection covering all but at most one path. Call the output counts *actual*. Attribute each edge to the sheet of its $B,C$ coordinates and undo the marked-row move for that edge. Call the resulting $A$ counts *projected*. A sheet of size $q$ with correct $B,C$ counts has $q$ selected edges; their projected $A$ residues sum to zero modulo $q$, by adding the seed charges and using $\sum_{a=0}^{q-1}a=0\bmod q$ for odd $q$. In particular a projected single double and single hole at distinct residues are impossible on such a sheet.

At bit $i$ let $f_i(y)$ count the selected edges on sheet $y$ with projected first coordinate its $i$th marked row and bit $i$ set. Write $n_i(y)$ for that row's projected count and $b_i(y)$ for its actual count. Then
$$
 n_i(y)-b_i(y)= f_i(y)-f_i(P_i^{-1}(y)). \tag{1}
$$
Indeed the first term on the right leaves and the second enters. If that marked position is correct on all sheets, $f_i$ takes values in $\{0,1\}$. When the right side vanishes except possibly at a single sheet it vanishes everywhere by summation, and $f_i$ is constant since $P_i$ is one cycle.

## Good sheets

Call a sheet good if its $B,C$ counts and its unmarked $A$ counts are all correct. Even a good sheet could see a marked actual defect. Nevertheless on **every** good sheet all projected counts are one.

To prove this, the four marked projected counts sum to four. Each is at most two, except possibly one of size three: selected edges with that projected mark can use only two actual positions, and there is at most one doubled actual position. The alternative multisets of counts are therefore $(2,1,1,0)$, $(2,2,0,0)$ and $(3,1,0,0)$. The first violates the residue sum. The others would imply equality of two distinct unordered pair sums from $D$ allowing repetitions. All ten sums are distinct modulo $q$, as can be checked from the table.

The inverse moves give a perfect matching on each good sheet. By seed rigidity this uses one label throughout, so the four $f_i(y)$ are its bits and sum to two. The four bits uniquely specify the label. In particular, if all sheets are good and all four functions are constant, the entire selection is one prescribed matching.
