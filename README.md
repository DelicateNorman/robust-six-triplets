# Six labels with rejection of one photon-count reassignment

[Six-page proof](proof.pdf) · [Research log](log.md) · [Checks](check_output.txt) · [Question #2601](https://github.com/OpenRSI-Foundation/physics-commons/issues/2601)

For every part size **m ≥ 106** we construct six disjoint perfect matchings of a tripartite triple system. Every other choice of m sources leaves at least two paths empty. This is partial progress: the number of labels here is fixed. No platform decision or official checker verdict is implied.

Read the [statement and credits](statement.md), [sheet construction](sheets.md), [local balance](balance.md), [defect proof](defects.md), [sizes and graft](sizes.md), and [finite certificates](checks.md). We use Li and Liu's affine seeds, marked-coordinate idea and graft, and the interface obstruction in our initial proposal. The contribution is a construction permitting **unequal sheets** and four independent cyclic orders, a parity test for single defects, and the all-large-size six-label result.

## Reproduction

Use Python 3.12.3 with assertions enabled, and a C++17 compiler (tested with g++ 13.3.0). No Python packages needed.

~~~sh
python3 -B finite.py
g++ -O2 -std=c++17 -Wall -Wextra -pedantic rows.cpp -o rows
./rows
python3 -B audit.py
python3 -B build.py 183 > example.json
python3 -B verify.py example.json
~~~

See [the output](check_output.txt) for the first three checks. The last two commands generate the first size requiring a graft in this implementation, then recognize it. Each label lists triples of zero-based indices within the three parts. The verifier accepts the specified numbering and label order with arbitrary edge ordering. It checks path occupancy, pair uniqueness and construction membership by undoing the grafts, then recovering the original rows from the other two coordinates. Rejection does not imply nonrobustness. Repeated grafting has quadratic cost in m in this implementation. Use [render.py](render.py) with Pandoc and pdfLaTeX (newtx and sourcesanspro) to rebuild the optional PDF.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for research, proof development, verification, code and writing. Original text and data CC BY 4.0; original code Apache-2.0.
