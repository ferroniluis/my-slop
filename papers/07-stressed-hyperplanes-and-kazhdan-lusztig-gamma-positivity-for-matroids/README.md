[All manuscripts](../../README.md) / Paper 7

# Stressed hyperplanes and Kazhdan–Lusztig gamma-positivity for matroids

[arXiv:2110.08869](https://arxiv.org/abs/2110.08869) · [First version](https://arxiv.org/abs/2110.08869v1) · [Version reviewed (v2)](https://arxiv.org/abs/2110.08869v2)

[New findings](#new-findings) · [Questions and progress](#questions-and-progress)

## New findings

### M08 · Free bases and circuit-hyperplanes of almost all matroids

**Proof of Conjecture** · [PDF](free_basis.pdf) · [LaTeX](free_basis.tex)

**After Corollary 4.7.** The free-basis estimate gives a free subset in almost all labeled matroids.

Also filed under [Paper 4](../../papers/04-matroid-relaxations-and-kazhdan-lusztig-non-degeneracy/).

### M17 · Increasing forests for the γ-coefficients of braid matroids and Dowling geometries

**Proof of Conjecture** · [PDF](braid_forests.pdf) · [LaTeX](braid_forests.tex)

**Problem 5.22 (5.21 in v1).** Increasing forests give a positive model for γ-coefficients of braid matroids and Dowling geometries.

### M18 · Matchings, subspaces and the γ-polynomial of a projective geometry

**Proof of Conjecture** · [PDF](projective_matchings.pdf) · [LaTeX](projective_matchings.tex)

**Before Proposition 5.17.** A direct bijection between subspaces and decorated matchings explains the recurrence.

### M37 · A single skew shape cannot model all coefficients of uniform matroid Z-polynomials

**Counterexample to conjecture** · [PDF](uniform_tableaux.pdf) · [LaTeX](uniform_tableaux.tex)

**Remark 6.10.** With distinct labels from the ground set, one skew shape cannot realize the quadratic Z-coefficient in rank five for $n=6$ or $n\ge 128$.

*Flags describe the claims in the AI-generated manuscripts. No claim of correctness is made.*

## Questions and progress

Public sources checked on 14 December 2026. [How to read the statuses](../../README.md#reading-the-results)

[Open questions and partial results (8)](#open-questions-and-partial-results) · [Resolved questions (5)](#resolved-questions)

### Open questions and partial results

#### Introduction — Positive combinatorial models of the coefficients of P, Q and Z

**Open in general.** There are counting rules for special families. For example, Ferroni and Larson’s Theorem 1.1 treats P and Z for braid matroids. [arXiv:2303.02253v1](https://arxiv.org/abs/2303.02253v1)

#### Theorem 1.5 and discussion after the paving bound — Uniform dominance at fixed rank and size

**Proved for paving matroids, open in general.** *First source found for all paving matroids* · Luis Ferroni, George D. Nasr and Lorenzo Vecchi, 2021-10-17, [arXiv:2110.08869v1](https://arxiv.org/abs/2110.08869v1), Theorem 1.5.

This handles P, Q and Z. For P on sparse paving matroids, Lee, Nasr and Radcliffe had proved Gedeon's bound via Theorem 1.1 in 2020. [arXiv:2006.10209v1](https://arxiv.org/abs/2006.10209v1)

#### Conjecture 4.6 (4.4 in v1) — Non-degeneracy of connected regular matroids

**Open in general.** Theorem 1.6 proves non-degeneracy in the presence of a free subset. Proposition 4.8 (4.6 in v1) identifies the regular matroids covered by this argument. [arXiv:2110.08869v1](https://arxiv.org/abs/2110.08869v1)

#### After Corollary 4.7 (4.5 in v1) — Do almost all matroids have a free subset?

**Open in the public record checked.** [M08](free_basis.pdf) proposes that almost all labeled matroids have a free basis, which would give the requested free subset. For circuit-hyperplanes the earlier positive theorem is Pendavingh–van der Pol, Theorem 36 in v1. Relaxing a circuit-hyperplane changes the matroid. [arXiv:1602.04763v1](https://arxiv.org/abs/1602.04763v1)

#### Section 2 — Do sparse paving matroids predominate?

**Open.** The proportions of matroids with a free subset and of sparse paving matroids are different asymptotic questions.

#### Before Proposition 5.17 (5.16 in v1) — A positive formula for projective geometries

**Partial.** Proudfoot, Xu and Young, 2017-06-17, Example 4.10 and Proposition 5.5, identify Z with the Gaussian-binomial enumerator and prove real-rootedness. The classical Rogers–Szegő recurrence gives a positive expansion by iteration. [M18](projective_matchings.pdf) proposes a direct bijection with decorated matchings. No earlier explicit answer to the bijective version was located. [arXiv:1706.05575v1](https://arxiv.org/abs/1706.05575v1)

For the recurrence see Johann Cigler, Elementary observations on Rogers–Szegö polynomials, equation (1.19). [Cigler’s preprint](https://homepage.univie.ac.at/johann.cigler/preprints/elementary5.pdf)

#### Problem 5.22 (5.21 in v1) — A combinatorial formula for the γ-polynomial of braid matroids

**Open in the public record checked.** Ferroni and Larson, 2023, Theorems 1.1 and 1.2 give counting formulas for P and Z. [M17](braid_forests.pdf) proposes a positive formula for γ using increasing forests. [arXiv:2303.02253v1](https://arxiv.org/abs/2303.02253v1)

#### Remark 6.10 — A single Young tableau shape for each uniform Z-coefficient

**Open in the public record checked.** The source supplies a sum over several shapes. [M37](uniform_tableaux.pdf) proposes an obstruction for a single skew shape under the convention of distinct labels drawn from the ground set.

[Back to questions](#questions-and-progress)

### Resolved questions

#### Conjectures 1.7 and 5.6 (5.5 in v1) — γ-positivity of the matroid Z-polynomial

**Proved.** [First source found](https://arxiv.org/abs/2212.03190v1) · Luis Ferroni, Jacob P. Matherne, Matthew Stevens and Lorenzo Vecchi, 2022-12-06, Hilbert–Poincaré series of matroid Chow rings and intersection cohomology, Theorems 1.8 and 4.7.

#### Section 5 — Stronger real-rootedness conjecture for Z (Proudfoot–Xu–Young)

**Disproved.** [First source found with a proof](https://arxiv.org/abs/2609.20903v1) · Jens Niklas Eberhardt, 2026-09-17, Condensed configurations and valuative matroid invariants, Theorem 6.1.

The extended binary Golay matroid also refutes real-rootedness for P. Luis Ferroni publicly reported Eberhardt's example on 2026-07-28 while the paper was in preparation. [MathOverflow answer](https://mathoverflow.net/a/513674)

#### Introduction and Section 2 — Real-rootedness for P (Gedeon–Proudfoot–Young)

**Disproved.** [First source found](https://arxiv.org/abs/2607.24186v1) · Ronnie Cheng and Shurui Liu, 2026-07-27, Kazhdan–Lusztig polynomials of matroids need not be unimodal, Corollary 1.3.

#### Introduction in v1 — Log-concavity of Q (Gao–Xie)

**Disproved.** [First source found](https://arxiv.org/abs/2609.13417v1) · Elias Badalov, 2026-09-11, Prescribed Turán sign patterns for inverse Kazhdan–Lusztig polynomials of matroids, Proposition 3.3.

The ordinary, unnormalized inverse polynomial fails log-concavity in a rank-ten binary example.

#### Theorem 1.1 — Nonnegativity of P and Q (Elias–Proudfoot–Wakefield and Gao–Xie)

**Proved.** [First source found for arbitrary matroids](https://arxiv.org/abs/2010.06088v1) · Tom Braden, June Huh, Jacob P. Matherne, Nicholas Proudfoot and Botong Wang, 2020-10-13, Singular Hodge theory for combinatorial geometries, Theorems 1.2 and 1.4.

[Back to questions](#questions-and-progress)
