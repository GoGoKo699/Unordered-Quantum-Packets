# Related work · Quantum payload in an unordered batch

## Starting point

[Mark M. Wilde, *From Classical to Quantum Shannon Theory*](https://arxiv.org/pdf/1106.1445v8), arXiv:1106.1445v8, §§5.1–5.2, 10.6 and 24.1–24.5. [Source bridge](../learning/README.md).

## Scientific references and distinctions

- A. Diebra et al., [Quantum-Enhanced Zero-Error Communication and Storage under Positional Uncertainty](https://arxiv.org/abs/2605.28945). Distinguishable messages under positional uncertainty lead to related representation counts. Here the payload is entanglement under both loss and reordering, with growing packet dimension.
- I. Shomorony and R. Heckel, [Capacity Results for the Noisy Shuffling Channel](https://arxiv.org/abs/1902.10832). Classical indexing motivates the address comparison. The present channel must preserve superpositions.
- Z. Baghali Khanian, D. Leung and G. Smith, [From Permutation Symmetry to Communication Bounds and Additivity](https://arxiv.org/abs/2610.02176). Permutation-invariant inputs for memoryless channels give a separate fixed-dimension setting.
- W. Fulton and J. Harris, [Representation Theory](https://doi.org/10.1007/978-1-4612-0979-9). Schur–Weyl duality, branching and tensor product multiplicities are representation-theoretic inputs.

[Structured bibliography](sources.json) · [Statement](../science/model.md) · [Proof](../science/proof.md)

## Two bags and a common frame

The [two-bag result](../science/two-bags.md) combines a common reference frame mismatch with independent permutations and an extensive worst-case loss. Its [companion proof](https://github.com/GoGoKo699/Reference-Free-Erasure-Coding/blob/main/science/two-bag-purity.md) supplies a bound on compressed survivor purity and a single recovery.

- I. Pak, G. Panova and D. Yeliussizov, [On the largest Kronecker and Littlewood–Richardson coefficients](https://arxiv.org/abs/1804.04693), JCTA 165 (2019), 44–77, study the size of large multiplicities. Dimension estimates motivate the encoding. A separate weighted recoupling estimate is needed after deletion.
- Y. Ouyang, [Permutation-invariant quantum coding for quantum deletion channels](https://arxiv.org/abs/2102.02494), connects permutation invariance to deletion correction. Here locally mixed permutation registers allow general shapes and a shared unitary acts across the bags.
- J. Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge, 2018, §§2.2, 3.2, 7.1–7.2, supplies channel dilations, fidelity and Haar integration.
