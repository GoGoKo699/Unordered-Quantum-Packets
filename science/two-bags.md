# Two unordered bags in an unknown frame

**Two bags can carry quantum information in the multiplicity of a shared representation.** If the first bag loses any eighth of its packets, the pair can still transmit one logical qubit per twenty physical packets sent, up to rounding.

## Result and resources

Each of two distinguishable bags contains $`n`$ packets of dimension $`2n`$. Allow arbitrary permutations within each bag, one common unknown $`U\in U(2n)`$ on all packets and deletion of any $`t`$ packets in the first bag. The receiver knows the bag names and sizes. There are no slot labels, erasure flags, shared entanglement, shared randomness, alignment token or side channel. Local joint channels are allowed. Send half a maximally entangled state. Error is one minus the probability that the decoded pair passes projection onto that state.

Write $`t=\lfloor xn\rfloor`$ for fixed $`0\le x\le 1`$. For binary entropy $`h_2`$ and every positive $`R`$ satisfying

```math
R \lt 1-2h_2(x/2),
```

one fixed code transmits $`\lfloor Rn\rfloor`$ qubits with exponentially small error uniformly over the specified operations. At $`x=1/8`$ the threshold in this bound is 0.3254198668, so $`R=0.1`$ works. At this requested rate the error is at most $`2^{-0.1127099n+o(n)}`$. This is an existence bound. The optimal positive-loss rate and efficient implementation remain open.

The [single-bag code](proof.md) mixes a permutation register. Here the unknown frame also acts on the register that carried that code. We derive the replacement channel below. [Reference-Free Erasure Coding](https://github.com/GoGoKo699/Reference-Free-Erasure-Coding/blob/main/science/two-bag-purity.md) develops its survivor-purity and recovery test, including an example where one deletion destroys the full no-loss qubit.

## The common multiplicity

Write $`V_\lambda`$ for a unitary irrep, $`M_\lambda`$ for the Specht space and $`f_\lambda=\dim M_\lambda`$. Let $`L_{ab}^c`$ be the multiplicity space of $`V_c`$ in $`V_a\otimes V_b`$, of Littlewood–Richardson dimension $`c_{ab}^c`$. All diagrams fit because the local dimension is $`2n`$. Decomposing each bag and coupling their unitary factors gives sectors

```math
V_\nu\otimes M_\lambda\otimes M_\mu
  \otimes L_{\lambda\mu}^{\nu},
\qquad
|\lambda|=|\mu|=n,\quad |\nu|=2n .
```

Only the last factor escapes all three actions. Put the input there, append normalized identities on the other three factors and undo the basis change. This preparation uses local mixing and retains no purification. For every input, including its correlations with a reference, the encoded state is invariant. Permuting an arbitrary cut to the last $`t`$ positions leaves one and the same channel. The rotation also commutes through the partial trace. With fewer deletions the receiver can discard extra packets from the first bag to reach the design count.

Two dimension identities will be useful. For $`|\xi|=m`$, $`|v|=t`$, $`|u|=m-t`$, restriction and induction give

```math
f_\xi=\sum_{u,v}c_{uv}^\xi f_u f_v,
\qquad
\sum_{\xi} c_{uv}^\xi f_\xi=\binom{m}{t} f_u f_v .
```

Here and below each partition sum runs over shapes of the indicated size. The multiplicities agree by comparing Schur–Weyl decompositions before and after splitting the slots, then applying Frobenius reciprocity. Multiply the individual bound $`c_{uv}^\xi f_\xi\le\binom{m}{t} f_u f_v`$ by $`c_{uv}^\xi`$, sum over the lower labels and use restriction. Thus

```math
\sum_{u,v}(c_{uv}^\xi)^2\le\binom{m}{t} .
```

Let $`p(m)`$ count partitions, with $`p(0)=1`$. Take $`\lambda=\mu`$ maximizing $`f_\lambda`$, then choose $`\nu`$ maximizing $`D=c_{\lambda\mu}^{\nu}`$. The regular representation gives $`\sum f_\lambda^2=n!`$. Consequently $`f_\lambda\ge\sqrt{n!/p(n)}`$. Induction and Cauchy–Schwarz give

```math
\binom{2n}{n}f_\lambda^2
\le D\sqrt{p(2n)(2n)!},
\qquad
D\ge\frac{\sqrt{\binom{2n}{n}}}{p(n)\sqrt{p(2n)}} .
```

This proves the no-loss dimension estimate. We still have to identify what is left after a partial trace.

## Two branchings for the same lost shape

Put $`s=n-t`$ and $`m=2n-t`$. Use $`\alpha,\beta,\gamma`$ of sizes $`s,t,m`$, respectively. The following labels play different roles.

| Dimension | Meaning | Accessible to the decoder |
| --- | --- | --- |
| $`P_{\alpha\beta}=c_{\alpha\beta}^\lambda`$ | Split the original first bag | Its copy index and the lost shape are hidden |
| $`Q_{\gamma\beta}=c_{\gamma\beta}^\nu`$ | Couple all survivors to the lost packets | Its copy index and the lost shape are hidden |
| $`c_{\alpha\mu}^\gamma`$ | Couple the two surviving bags | The quantum output, in block $`(\alpha,\gamma)`$ |

The receiver Schur transforms the bags and couples the surviving unitary registers. It reads $`\alpha,\gamma`$ and keeps $`L_{\alpha\mu}^\gamma`$. The second bag has fixed label $`\mu`$. Tracing the remaining registers is a legitimate local operation. Invariance also implies that those registers are maximally mixed within each block, with no coherence between inequivalent blocks.

To see the map on the retained factor, decompose $`V_\alpha\otimes V_\beta\otimes V_\mu`$ in two orders. First combine $`\alpha,\beta`$ through $`\lambda`$. Alternatively combine $`\alpha,\mu`$ through $`\gamma`$, then add $`\beta`$. The basis change on the total $`\nu`$ multiplicity is unitary when all intermediate shapes are included. Restrict its input to the chosen $`\lambda`$ and project its output to $`\gamma`$. This gives the block

```math
W_{\alpha\beta\gamma}\colon
 L_{\lambda\mu}^\nu\otimes L_{\alpha\beta}^\lambda
 \longrightarrow L_{\alpha\mu}^\gamma\otimes L_{\gamma\beta}^\nu .
```

For fixed $`\alpha,\beta`$, stacking the blocks over $`\gamma`$ gives an isometry. In particular $`\sum_\gamma W^\dagger W=I`$ and each $`WW^\dagger\le I`$. A single block need not be an isometry.

Restricting the mixed $`M_\lambda`$ leaves the **unnormalized** identity on the first copy space with weight $`w_{\alpha\beta}=f_\alpha f_\beta/f_\lambda`$. Distinct lost shapes are orthogonal. In the other branching, the isometric inclusions $`T_j:V_\nu\to V_\gamma\otimes V_\beta`$ obey $`T_k^\dagger T_j=\delta_{jk}I`$. Tracing the lost and discarded unitary registers therefore gives $`\mathrm{Tr}(T_j\tau_\nu T_k^\dagger)=\delta_{jk}`$ for the normalized gauge $`\tau_\nu`$. No unitary dimension multiplies this trace.

The effective channel on the input multiplicity is consequently

```math
\mathcal N(\rho)_{\alpha,\gamma}
 =\sum_\beta w_{\alpha\beta}
 \mathrm{Tr}_{L_{\gamma\beta}^\nu}
 \left[W_{\alpha\beta\gamma}
 (\rho\otimes I_{P_{\alpha\beta}})
 W_{\alpha\beta\gamma}^{\dagger}\right].
```

This sums over the unseen $`\beta`$ inside each output block. Stacking and $`\sum_{\alpha,\beta}w_{\alpha\beta}P_{\alpha\beta}=1`$ prove trace preservation. Choosing a basis vector on each of the two copy spaces yields a Kraus list of length

```math
r=\sum_{\alpha,\beta,\gamma}P_{\alpha\beta}Q_{\gamma\beta}
\le\sqrt{p(s)p(m)\binom{n}{t}\binom{2n}{t}}.
```

The inequality uses Cauchy–Schwarz on the triples and the two squared-sum bounds. Some entries can vanish. This count bounds the dimension of a complement of the effective channel, even though the physical preparation and loss discard many more systems.

## From the channel to the payload

For $`\Omega=\mathcal N(I_D/D)`$ the row contraction $`WW^\dagger\le I`$ leaves at most $`Q_{\gamma\beta}`$ copies after the output partial trace. The [survivor calculation and Haar argument](https://github.com/GoGoKo699/Reference-Free-Erasure-Coding/blob/main/science/two-bag-purity.md) give

```math
\mathrm{Tr}\,\Omega^2\le
 \frac{\sqrt{s!\,t!\binom{2n}{t}}}{D f_\lambda},
\qquad
1-F_e\le\sqrt{K r\,\mathrm{Tr}\,\Omega^2}
```

for some fixed subcode of dimension $`K\le D`$ and its decoder. The factor $`\binom{n}{t}`$ cancels against $`s!\,t!/n!`$. Combining the bounds gives a finite certificate

```math
(1-F_e)^4\le
 K^2 p(s)p(m)p(n)^3p(2n)
 \frac{\binom{2n}{t}^2}{\binom{2n}{n}} .
```

Whenever the right side is below one, the dimension lower bound already implies $`K\le D`$. Since $`\log_2 p(m)=O(\sqrt m)`$ and $`\log_2\binom{2n}{t}=2nh_2(x/2)+o(n)`$, the stated rate follows. The generic purity estimate $`r/D`$ with the same Kraus count would charge both branching counts twice. At one eighth loss it would give a rate bound of $`1-2h_2(1/16)-h_2(1/8)`$, which is negative.

The [integer checks](../verification/check_bag_rate.py) certify $`1-F_e\le 2^{-87}`$ for $`n=4096`$, $`t=512`$, $`K=2^{409}`$. They evaluate a sufficient bound without finding the code vectors.

## A ceiling from the surviving bags

For any uniformly successful protocol average the common rotation and the two surviving permutations at one fixed cut. Schur orthogonality leaves a mixture of survivor blocks with independent mixed representation factors. In each block the reference can have Schmidt number at most the surviving multiplicity dimension. Local decoding preserves that upper bound. Cauchy–Schwarz bounds the squared overlap of a Schmidt-rank-$`d`$ vector with a rank-$`K`$ Bell state by $`d/K`$, and the same bound holds for mixtures. Thus for worst-case infidelity $`\varepsilon`$,

```math
K(1-\varepsilon)\le
 \max_{\alpha,\mu,\gamma} c_{\alpha\mu}^\gamma
 \le\sqrt{\binom{2n-t}{n}} .
```

The bounds coincide to leading order at zero loss. At one eighth loss this ceiling leaves a gap. If the bags underwent **independent** unknown unitaries, averaging those and both permutations would leave only classical labels, precluding even one reliable qubit.

[Learning exercise](../learning/README.md#two-unordered-bags) · [Attribution](../references/RELATED_WORK.md) · [Overview](../README.md)
