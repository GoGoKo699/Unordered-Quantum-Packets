# Learning guide · Quantum payload in an unordered batch

## Bridge from the literature

Read [Mark M. Wilde, *From Classical to Quantum Shannon Theory*](https://arxiv.org/pdf/1106.1445v8), arXiv:1106.1445v8, §§5.1–5.2, 10.6 and 24.1–24.5.

Use the book’s reference system R to test entanglement transmission. The environment here belongs to the reduced channel after the receiver has discarded a redundant factor. Its size controls a single-batch estimate. The conditional mutual information identity applies to the compressed overlap B. Both the representation count and the reduction of the environment are specific to this batch model.

## Map of the argument

Twelve steps identify the surviving algebra and the task before turning to the two bounds. The proof phase joins an entropy argument with a representation-theoretic calculation. The prerequisite column gives the preceding step in a cumulative route. The linked questions point to the relevant scientific account. The closing steps combine the separate estimates into the physical conclusion.

### Background and preliminaries

| ID | Question | Understanding target and connection | Builds on |
|---|---|---|---|
| M01 | [What is one packet?](../science/model.md) | Count the log dimension at d=n. | Source bridge |
| M02 | [Which patterns are allowed?](../science/model.md) | Distinguish deletion from reordering the survivors. | M01 |
| M03 | [Who knows the pattern?](../science/model.md) | Use one decoder across all choices. | M02 |
| M04 | [What information must survive?](../science/model.md) | Test correlations with an untouched reference. | M03 |
| M05 | [How can one average an adversary?](../science/model.md) | Use linearity of squared Bell overlap. | M04 |
| M06 | [What acts on a tensor power?](../science/model.md) | Separate collective unitaries and permutations. | M05 |
| M07 | [What does a shape record?](../science/model.md) | Label the compatible irreducible representations. | M06 |
| M08 | [Which factor is erased by averaging?](../science/model.md) | Apply Schur orthogonality to M. | M07 |
| M09 | [What can be restored?](../science/model.md) | Insert a fresh mixed permutation factor conditioned on shape. | M08 |
| M10 | [How large is the remaining sum?](../science/model.md) | Count simultaneous invariants of two tensor powers. | M09 |
| M11 | [Why is the factor one half possible?](../science/model.md) | Take a square root of the invariant dimension. | M10 |
| M12 | [What problem remains after compression?](../science/model.md) | Track both loss and the decoding overlap. | M11 |

### Narrative and innovation

| ID | Question | Understanding target and connection | Builds on |
|---|---|---|---|
| M13 | [Why split into three groups?](../science/proof.md) | Isolate the packets shared by two valid survivors. | M12 |
| M14 | [Why twirl locally first?](../science/proof.md) | Preserve the ability to decode either pair. | M13 |
| M15 | [What does high fidelity imply?](../science/proof.md) | Bound both mutual informations by continuity. | M14 |
| M16 | [How much can the disjoint groups know?](../science/proof.md) | Apply weak monotonicity to R. | M15 |
| M17 | [What does their overlap cost?](../science/proof.md) | Bound each conditional mutual information on compressed B. | M16 |
| M18 | [Where can one hide a large state?](../science/proof.md) | Lower bound the largest unitary factor. | M17 |
| M19 | [How is symmetry enforced?](../science/proof.md) | Prepare the partner of that factor maximally mixed. | M18 |
| M20 | [Why does the pattern disappear?](../science/proof.md) | Move the deleted positions by a global permutation. | M19 |
| M21 | [How do shapes branch?](../science/proof.md) | Match restricted multiplicities with unitary embeddings. | M20 |
| M22 | [Which weights survive?](../science/proof.md) | Trace the identity on the permutation representation. | M21 |
| M23 | [How many Kraus operators remain?](../science/proof.md) | Count each lost unitary basis vector per embedding. | M22 |
| M24 | [Why is restriction insufficient alone?](../science/proof.md) | Combine its bound with induction. | M23 |
| M25 | [How does environment size affect purity?](../science/proof.md) | Sum the contracted Kraus contributions. | M24 |
| M26 | [What randomizes the payload?](../science/proof.md) | Choose orthogonal Haar columns in a single shape. | M25 |
| M27 | [How do equal and distinct columns differ?](../science/proof.md) | Compare their two-copy swap averages. | M26 |
| M28 | [Why does decoupling scale as E²?](../science/proof.md) | Combine output purity with trace-norm conversion. | M27 |
| M29 | [What recovery follows?](../science/proof.md) | Purify the product state and transfer its reference partner. | M28 |
| M30 | [Which savings survive deletion?](../science/proof.md) | Compare the achieved logarithm with the compressed overlap. | M29 |

[Overview](../README.md) · [Bibliography](../references/RELATED_WORK.md) · [Worked check](../verification/check.py)

## Two unordered bags

For this extension read John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge, 2018, standard manuscript, §§7.1–7.2 for the permutation algebra and Haar measure, then §3.2 for purification-based recovery. The decomposition into two coupling orders is developed in the [two-bag proof](../science/two-bags.md).

- **After M06–M09**, decompose each bag and then couple its unitary register to the other bag. Identify the three factors on which the nuisance actions act. Replacing the common unitary by two independent unitaries removes the joint quantum register entirely.
- **After M20–M24**, use n = 6 and t = 3 as a branching exercise. In shape (3,2,1), both lower shapes (2,1) give two copies. Each has weight 4/16. Counting just one copy would lose a quarter of the trace. Check both restrictions with [the tableau program](../verification/check_bag_rate.py).
- **After M25–M30**, compare the Kraus count with the [survivor row bound](https://github.com/GoGoKo699/Reference-Free-Erasure-Coding/blob/main/science/two-bag-purity.md#the-row-bound). The first copy index counts columns, but multiplying a contraction by its adjoint bounds their sum. Identify the cancelled binomial and divide the payload by 2n for a rate per physical packet.
