# An overlap converse and an invariant encoding

## Compress before bounding the overlap

Split the packets into A,B,C with sizes t,n−2t,t. Independently twirl each group, then compress each as in the [model](model.md). Continue using the letters for the compressed spaces. Both AB and BC admit successful decoding from this same state. For AB, restore its two fresh permutation factors and twirl the entire surviving block before applying the original decoder. Those twirls average allowed permutations after deleting C. The operation on C disappears on tracing it out. Exchange A and C for the other decoder.

With reference R and H(R)=log K, data processing and entropy continuity give

    I(R:AB), I(R:BC) ≥ 2 log K − o(log K) − o(1).

Indeed the trace distance at the decoder is at most the square root of Bell infidelity, and the joint output has dimension K². Each mutual information is at most twice the log dimension of its received system, so log K=O(n log n). Weak monotonicity gives H(R|A)+H(R|C) ≥ 0, or I(R:A)+I(R:C) ≤ 2 log K. Each of I(R:B|A) and I(R:B|C) is at most 2 log L_(n−2t), by the entropy bounds on B with arbitrary conditioning. Add the two lower bounds and use these estimates to obtain

    log K ≤ log L_(n−2t) + o(n log n).

The common subsystem is charged after permutation compression. Charging the full raw space of B would miss the factor one half.

## A large invariant carrier

Choose λ maximizing D=u_λ at size n. Since Σ u_λ f_λ=d^n and Σ f_λ²=n! from the regular representation,

    D ≥ d^n / √(p(n)n!),     log D ≥ (n/2) log n − O(n).

Use a subspace of U_λ and tensor it with the maximally mixed state on M_λ. Encode by the inverse Schur transform. This is permutation invariant including the reference, so there is exactly one channel to analyze. Split into n−t survivors and t lost packets. Compress the survivors.

For survivor and lost shapes μ,ν write c for the Littlewood–Richardson multiplicity c^λ_{μν}. Restricting M_λ to the two permutation groups gives c copies of M_μ ⊗ M_ν. In the paired Schur decomposition these copies correspond to c isometries from U_λ into U_μ ⊗ U_ν. Indeed decompose both groups separately and then decompose their U spaces under the diagonal unitary group. Matching the λ component with the original decomposition identifies the multiplicity spaces unitarily. The identity state on M_λ removes all dependence on that basis choice.

Each isometry contributes its embedded input, traced over U_ν, to the μ output block with weight f_μ f_ν / f_λ. The weights sum to one counting all copies. Thus the channel N has a Kraus description with at most

    E = Σ_{μ,ν} c^λ_{μν} u_ν

operators. There is no Kraus factor f_ν from the large discarded permutation space. Restriction gives c f_μ f_ν ≤ f_λ. Induction and Frobenius reciprocity give c f_λ ≤ binom(n,t) f_μ f_ν. Hence c² ≤ binom(n,t), and E ≤ p(n−t)√binom(n,t) L_t. Consequently log E ≤ (t/2) log n + O(n).

## A subspace decoupling estimate

A channel with input dimension D and E Kraus operators maps I/D to a state of purity at most E/D. Each Kraus operator is a contraction, so the largest eigenvalue of the image is at most E/D.

Choose an isometry from K to D by taking K columns x_i of a Haar unitary. Send half of the resulting Bell state through N, with complementary channel C of output dimension at most E. Let ρ be the reference–environment state. Write A=Tr[C(I)²] and B=Tr[N(I)²]. For D ≥ 2 the elementary Haar moments give

    E_Haar Tr ρ² = (A+B)/(K D(D+1)) + (K−1)(B−A/D)/(K(D²−1)).

The tensor average of two equal column projectors is (I+swap)/[D(D+1)]. For different columns the average of |x_i⟩⟨x_j| ⊗ |x_j⟩⟨x_i| is (swap−I/D)/(D²−1), obtained by taking ordinary and swap traces. Applying C twice and tracing with the output swap evaluates I to A and the input swap to B by exchanging the two environments in a Stinespring dilation.

The mean state is I_R/K ⊗ C(I/D) of purity A/(KD²). Subtracting yields mean squared deviation at most 2B/D² ≤ 2E/D. Thus mean trace-norm deviation is at most √(2 K E² / D) by Cauchy–Schwarz on a space of dimension at most KE. Choose K=⌊D/(n² E²)⌋ for large n. Some fixed subspace has vanishing deviation. Purifying the product state and applying Uhlmann’s theorem yields a decoder on the survivors, with squared Bell fidelity tending to one.

The logarithm of this K gives the claimed payload. The chosen code and decoder work unchanged for all patterns. Schur transforms, preparing a mixed factor, and the existence of a large Haar subspace do not bound the computational complexity of finding or implementing them.

[Model](model.md) · [Finite check](../verification/check.py) · [Learning guide](../learning/README.md) · [References](../references/RELATED_WORK.md)
