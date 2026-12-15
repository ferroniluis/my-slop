[All manuscripts](../../README.md) / Paper 11

# Hilbert–Poincaré series of matroid Chow rings and intersection cohomology

[arXiv:2212.03190](https://arxiv.org/abs/2212.03190) · [First version](https://arxiv.org/abs/2212.03190v1) · [Version reviewed (v3)](https://arxiv.org/abs/2212.03190v3)

[Featured manuscript](#featured-manuscript) · [Questions and progress](#questions-and-progress)

## Featured manuscript

**Uniform matroids maximize Kazhdan–Lusztig polynomials coefficientwise**

**Proof of Conjecture** · [PDF](../../featured%20papers/uniform-maximality-matroid-kazhdan-lusztig/uniform_maximality.pdf) · [LaTeX](../../featured%20papers/uniform-maximality-matroid-kazhdan-lusztig/uniform_maximality.tex)

**Conjecture 3.29.** The draft proposes a proof for both $P$ and $Z$, as well as the analogous bound for $Q$. It gives a sharp bound for $P$ among nonuniform matroids of fixed rank and size.

## Related work

**Partial result** · [M24 · Flat enumerators](../../papers/10-valuative-invariants-for-large-classes-of-matroids/flat_enumerators.pdf) in [Paper 10](../../papers/10-valuative-invariants-for-large-classes-of-matroids/). The recurrence applies to elementary split matroids.

*Flags describe the claims in the AI-generated manuscripts. No claim of correctness is made.*

## Questions and progress

Public sources checked on 14 December 2026. [How to read the statuses](../../README.md#reading-the-results)

[Open questions and partial results (4)](#open-questions-and-partial-results) · [Resolved questions (15)](#resolved-questions)

### Open questions and partial results

#### Conjecture 3.29 (v1 3.33, v2 3.35) — Uniform dominance for P and Z

**Open in the public record checked.** The [featured draft](#featured-manuscript) proposes a proof in general. The paving case is covered by Ferroni, Nasr and Vecchi, Theorem 1.5. [M24](../10-valuative-invariants-for-large-classes-of-matroids/flat_enumerators.pdf) supplies a recurrence in another class but does not establish uniform dominance in general. [arXiv:2110.08869v1](https://arxiv.org/abs/2110.08869v1)

#### Remark 4.9 — The observed peak near one third of the rank

**Answered for uniform matroids of rank at least five and corank at least two.** [First source found](https://arxiv.org/abs/2609.40084v1) · Matthew H. Y. Xie and Zuo-Ru Zhang, 2026-09-30, Theorem 1.2.

For these uniform matroids the mode is floor(d/3) or the next integer, where d is the rank. The theorem gives the exact choice.

#### Problem 5.5 — Braid Chow and augmented Chow polynomials

**Partial.** [First source found for real-rootedness and interlacing](https://arxiv.org/abs/2511.13819v1) · Basile Coron, Luis Ferroni and Shiyue Li, 2025-11-17, Theorems 1.2, 1.3 and 1.8.

For formulas and recursions, Propositions 3.5–3.7 of the original paper specialize to chains of set partitions. A direct counterpart of the series-parallel model for P and Z was not located. [arXiv:2212.03190v1](https://arxiv.org/abs/2212.03190v1)

#### Section 5.3 — Enumerating Toeplitz minors and explaining them via Hodge–Riemann relations

**Open for the literal finite matrices and proposed interpretations.** The standard real-rootedness criterion uses the infinite Toeplitz matrix. For that matrix the counterexamples to Conjecture 1.6 preclude a general unsigned count of all minors. A negative minor need not lie in the finite truncation printed here.

[Back to questions](#questions-and-progress)

### Resolved questions

#### Conjecture 1.6, ordinary and augmented Chow parts, and Conjecture 5.7 — Real roots and interlacing

**Disproved.** *First source found* · Gergely Bérczi, Basile Coron, Christopher Eur and Shiyue Li, 2026-10-12, [arXiv:2610.17135v1](https://arxiv.org/abs/2610.17135v1), Theorem C and Corollary D.

The examples violate log-concavity for both Chow polynomials. Real interlacing would require real-rootedness of both polynomials.

#### Conjecture 1.6, Z part — Proudfoot–Xu–Young real-rootedness conjecture

**Disproved.** [First source found](https://arxiv.org/abs/2609.20903v1) · Jens Niklas Eberhardt, 2026-09-17, Condensed configurations and valuative matroid invariants, §6.

The extended binary Golay matroid has a Z-polynomial with nonreal roots.

Earlier announcement. Ferroni reported Eberhardt’s counterexample on MathOverflow on 2026-07-28, before the detailed preprint. [MathOverflow answer](https://mathoverflow.net/a/513674)

#### Conjecture 1.6, P part — Gedeon–Proudfoot–Young real-rootedness conjecture

**Disproved.** [First source found](https://arxiv.org/abs/2607.24186v1) · Ronnie Cheng and Shurui Liu, 2026-07-27, Kazhdan–Lusztig polynomials of matroids need not be unimodal, Corollary 1.3.

The examples are representable over finite fields.

#### Section 1.3 — Real-rootedness restricted to uniform matroids

**Proved for each of the four polynomials.** [First source found for augmented Chow](https://arxiv.org/abs/2212.03190v1) · Ferroni, Matherne, Stevens and Vecchi, 2022-12-06, this paper, Theorem 5.2.

[First source found for ordinary Chow](https://arxiv.org/abs/2501.07364v1) · Petter Brändén and Lorenzo Vecchi, 2025-01-13, Theorem 1.1.

[First source found for Z](https://arxiv.org/abs/2609.07636v1) · Matthew H. Y. Xie and Philip B. Zhang, 2026-09-07, Theorem 1.1, covering all sparse paving matroids.

[First source found for P](https://arxiv.org/abs/2610.07099v1) · Philip B. Zhang, 2026-10-05, Theorem 1.1, also for sparse paving matroids.

#### Corollary 3.17 (v1 Corollary 3.16) — Hameister–Rao–Simpson, Conjecture 6.2

**Proved.** [First source found](https://arxiv.org/abs/2212.03190v1) · Ferroni, Matherne, Stevens and Vecchi, 2022-12-06, this paper, Corollary 3.16 and Appendix A.

The formula relates uniform Chow polynomials to h-polynomials of Bergman complexes. Binomial inversion gives the equivalent alternating formula.

#### Section 3.7 — Uniform dominance for ordinary and augmented Chow polynomials

**Proved.** [First source found](https://arxiv.org/abs/2212.03190v1) · Ferroni, Matherne, Stevens and Vecchi, 2022-12-06, this paper, v1 Theorems 1.12 and 3.35 (v3 Theorems 1.11 and 3.31).

#### Conjecture 3.32 (v1 3.36, v2 3.38) — Rank-preserving injection on chains under weak maps

**Proved.** [First source found](https://arxiv.org/abs/2401.06869v1) · Ben Elias, Dane Miyata, Nicholas Proudfoot and Lorenzo Vecchi, 2024-01-12, Categorical valuative invariants of polyhedra and matroids, v1 Proposition 8.18 (v4 Proposition 8.19).

The result was announced in the 2023 revision of the present paper, which cited work in preparation. The proposition proves the equivalent surjectivity statement for fixed rank sequences.

#### Section 4 — Ferroni–Nasr–Vecchi, Conjecture 5.6 on γ-positivity of Z

**Proved.** [First source found](https://arxiv.org/abs/2212.03190v1) · Ferroni, Matherne, Stevens and Vecchi, 2022-12-06, this paper, Theorems 1.8 and 4.7.

Theorem 3.23 in the same version gives γ-positivity for ordinary and augmented Chow polynomials.

#### Remark 4.9 — Left or right nonsymmetric γ-positivity for P

**Disproved.** [First source found](https://arxiv.org/abs/2212.03190v1) · Ferroni, Matherne, Stevens and Vecchi, 2022-12-06, Remark 4.9.

The peak for U(15,16) is in degree 5, outside the two central degrees.

#### Remark 4.10 (v1 Example 4.14) — Equivariant γ-positivity of Z

**Disproved in general.** [First source found](https://arxiv.org/abs/2212.03190v1) · Ferroni, Matherne, Stevens and Vecchi, 2022-12-06, Example 4.14 and Proposition 4.16.

The full symmetric action on U(2,2) already fails. The Boolean case permits only trivial actions. A classification of the largest allowed groups for arbitrary matroids remains open. See paper 17 and draft [M04](../17-deletion-formulas-for-equivariant-kazhdan-lusztig-polynomials-of-matroids/equivariant_rank_four.pdf) for a refinement.

#### V1 §4.5 — Equivariant deletion formulas

**Proved.** [First source found](https://arxiv.org/abs/2212.03190v1) · Ferroni, Matherne, Stevens and Vecchi, 2022-12-06, v1 Theorem 4.17, for the stabilizer of the deleted element.

The equivariant section was subsequently developed separately in paper 17. [arXiv:2406.19962](https://arxiv.org/abs/2406.19962)

#### Remarks 5.3 and 5.4 — Haglund–Zhang realizations

**Disproved for the proposed generalizations.** [First source found](https://arxiv.org/abs/2212.03190v1) · Ferroni, Matherne, Stevens and Vecchi, 2022-12-06, Remarks 5.3 and 5.4.

The examples are U(3,4) plus a coloop for augmented Chow and U(5,6) for ordinary Chow. The search for a different derangement-polynomial model is a separate question.

#### Theorem 5.8 — Dotsenko’s Koszulness conjecture for matroid Chow rings

**Proved.** [First source found](https://arxiv.org/abs/2111.00393v1) · Matthew Mastroeni and Jason McCullough, 2021-10-31, Chow rings of matroids are Koszul, v1 Theorem 1.1.

#### Remark 5.11 — Is every graded Möbius algebra Koszul?

**Disproved.** [First source found](https://arxiv.org/abs/2212.03190v1) · Ferroni, Matherne, Stevens and Vecchi, 2022-12-06, Remark 5.11.

The reciprocal Hilbert series test fails for U(3,5).

#### Remark 5.11 — Rota’s unimodality conjecture for numbers of flats

**Disproved.** [First source found](https://arxiv.org/abs/2607.22515v1) · Alexander Divoux, Chayim Lowen and Shouda Wang, 2026-07-24, Matroid flat counts are not unimodal, Theorem 1.2.

[Back to questions](#questions-and-progress)
