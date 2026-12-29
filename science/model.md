# What survives an unknown permutation?

Use n packets, each of dimension d=n. A quantum channel encodes a K-dimensional system into the packets. Delete t=⌊αn⌋ positions and permute all survivors arbitrarily. The pattern is fixed independently of private randomness. One decoder knows n and t but receives no pattern. The goal is squared overlap tending to one with a maximally entangled state of dimension K after encoding and decoding one half, uniformly for all patterns.

With fixed 0 ≤ α < 1/2, log₂ K can attain (1/2−α)n log₂ n − O(n) and no sequence exceeds (1/2−α)n log₂ n + o(n log n). The lower-order terms are not asserted to match.

## Compressing m packet positions

All logarithms are base two. Schur–Weyl duality splits the m-fold tensor power into a direct sum over partitions λ of m of the spaces

    U_λ(d) ⊗ M_λ,     dimensions u_λ and f_λ.

U carries the unitary action and M carries the permutation action. Partitions have at most d rows, automatic for m ≤ n here. Averaging conjugations over all permutations erases coherence between partitions and replaces M in each surviving block by the maximally mixed state. A decoder can therefore store the direct sum of U spaces, block diagonal in λ, and reinsert fresh mixed M spaces later.

Write L_m=Σ u_λ. Then

    Σ u_λ² = binom(d²+m−1,m),
    log L_m ≤ ½ log binom(d²+m−1,m) + ½ log p(m),

where p(m) counts partitions. For the first identity decompose two copies of the tensor power and take invariants under simultaneous permutations. The invariant dimension in the two M factors is one for equal shapes and zero otherwise, by irreducibility and self-duality. Regrouping into m pairs instead gives the symmetric power of a d²-dimensional space. Cauchy–Schwarz gives the inequality. Since p(m) ≤ 2^m and d=n, Stirling gives log L_m ≤ (m/2) log n+O(n) for m proportional to n. For m=0 the dimension is one.

This compression is exact for a twirled state including its correlations with a reference. In the converse the decoder must work under a twirl since it works under every allowed order. In the construction the state is itself invariant.

[Continue to the proof](proof.md) · [Related work](../references/RELATED_WORK.md) · [Overview](../README.md)
