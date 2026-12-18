# Six labels with rejection of one photon-count reassignment

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / 18 December 2026 UTC

## Result

**Theorem.** For every integer $m\ge106$ there is a balanced tripartite system with $m$ vertices in each part and six edge-disjoint perfect matchings. Every $m$-element subset of their union, except for the six prescribed matchings themselves, covers at most $3m-2$ vertices.

In the binary triplet-source model of [proposal #2601](https://github.com/OpenRSI-Foundation/physics-commons/issues/2601), the vertices are output paths, the edges are sources and the matching index is the internal photon label. The result gives six labels at every such size. It **does not** prove unboundedness in the number of labels, a dimension cap or optimality of the threshold.

Call the stated coverage property *robustness*. Since all groups receive $m$ counts, a violation is either an unintended perfect matching or one empty path and one doubled path in the same part. These are precisely the false acceptances possible with at most one count reassigned. We test robustness for arbitrary selections of distinct sources, not just small changes to one matching.

## Relation to prior work

[Li and Liu](https://arxiv.org/pdf/2611.32673v1) obtained unbounded dimension for ideal acceptance. We use their affine seeds, the marked-row principle of Supplement S4, and their graft of Supplement S3. Their ideal matching theorem does not impose rejection of a single false count. Our [initial material](https://github.com/DelicateNorman/pc-open-questions-20261216/tree/801bb00811c4ec6b30ba924d7a48df16259ca3b4/triplets) already checked six labels at $m=13$ and constructed four for all $m\ge85$. It also found single-count failures in two specific linear examples from Li and Liu.

We introduce a different synchronization rule for one-error rejection: four marked positions follow four different cyclic orders. A common parity constraint on the labels then rules out transfer of a defect between two exceptional sheets. The sheets need not have the same size or even the same charge group. Equal sheet counts in two parts provide a safe graft interface without globally injective charges.

We first construct networks on $6$ to $10$ sheets. These include every part size from 106 through 182, and a host at size 78. A graft adds 77 to any available guest size. All finite checks below have reproduction instructions in the [repository](README.md).
