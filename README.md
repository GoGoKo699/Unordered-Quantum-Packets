# Quantum payload in an unordered batch

**How many qubits fit in n packets of dimension n if the receiver never learns their order?** Even after an arbitrary fixed fraction α below half disappears, the optimal leading payload is (½−α)n log₂ n qubits with vanishing entanglement error.

Writing a separate address on every packet would exhaust the local dimension. Instead encode in one large unitary representation of the collective system. Mix its permutation partner completely. Then every allowed loss and reordering acts in exactly the same way on the encoded state.

A random subspace argument establishes existence. The code requires collective operations with no efficient implementation guarantee. There is no shared key, entangled assistant or record of the hidden pattern.

## Two bags with no shared frame

Suppose two labelled bags each hold n packets of dimension 2n. Independently scramble the bags and apply one common unknown unitary. Even if any ⌊n/8⌋ packets disappear from the first bag, one code transmits ⌊n/10⌋ qubits with exponentially small entanglement infidelity. Only the bags and their sizes are identified.

The [two-bag proof](science/two-bags.md) finds a joint Littlewood–Richardson multiplicity and follows both branchings through the deletion. [Reference-Free Erasure Coding](https://github.com/GoGoKo699/Reference-Free-Erasure-Coding/blob/main/science/two-bag-purity.md) bounds the resulting survivor purity and derives recovery without the missing positions. The positive-loss rate is a lower bound. [Check the finite bound](verification/README.md#two-bags) · [Learning exercise](learning/README.md#two-unordered-bags)

## Read the argument

- [What survives an unknown permutation?](science/model.md)
- [An overlap converse and an invariant encoding](science/proof.md)
- [Learning guide and 30 milestones](learning/README.md)
- [Related work and bibliography](references/RELATED_WORK.md)
- [Reading routes for language models](llms.txt)

## Reproduce the example

Use Python 3.10 or later. From the repository root run

~~~sh
python3 verification/check.py
~~~

At n=8 the largest unitary factor has dimension 50,688, while the fully symmetric one has dimension 6,435. The check verifies the dimension identities. Recovery after loss uses the separate branching and concentration argument.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
