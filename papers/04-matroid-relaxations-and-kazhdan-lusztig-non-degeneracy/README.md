[All manuscripts](../../README.md) / Paper 4

# Matroid relaxations and Kazhdan–Lusztig non-degeneracy

[arXiv:2104.14531](https://arxiv.org/abs/2104.14531) · [First version](https://arxiv.org/abs/2104.14531v1) · [Version reviewed (v4)](https://arxiv.org/abs/2104.14531v4)

[New findings](#new-findings) · [Questions and progress](#questions-and-progress)

## New findings

### M08 · Free bases and circuit-hyperplanes of almost all matroids

**Proof of Conjecture** · [PDF](free_basis.pdf) · [LaTeX](free_basis.tex)

**Remark 4.5.** The numbers of free bases and circuit-hyperplanes are asymptotically equivalent for uniformly random labeled matroids.

Also filed under [Paper 7](../../papers/07-stressed-hyperplanes-and-kazhdan-lusztig-gamma-positivity-for-matroids/).

*Flags describe the claims in the AI-generated manuscripts. No claim of correctness is made.*

## Questions and progress

Public sources checked on 14 December 2026. [How to read the statuses](../../README.md#reading-the-results)

[Open questions and partial results (4)](#open-questions-and-partial-results) · [Resolved questions (7)](#resolved-questions)

### Open questions and partial results

#### Conjecture 1.2 (Gedeon–Proudfoot–Young) — Every connected regular matroid is non-degenerate

**Open in general.** The free-basis criterion gives a sufficient condition. Proposition 6.1 and Remark 6.2 in v1 classify regular matroids with a free basis as cycles with one edge replaced by a parallel class. [arXiv:2104.14531v1](https://arxiv.org/abs/2104.14531v1)

#### Remark 4.5 — Do almost all labeled matroids have a free basis?

**Open in the public record checked.** [M08](free_basis.pdf) proposes an asymptotic comparison of free bases and circuit-hyperplanes. A circuit-hyperplane becomes a free basis after relaxation, which changes the matroid. The public result on Conjecture 22 concerns circuit-hyperplanes.

#### Gedeon's coefficient bound — The uniform matroid maximizes P at fixed rank and size

**Open in general.** [First source found for sparse paving](https://arxiv.org/abs/2006.10209v1) · Kyungyong Lee, George D. Nasr and Jamie Radcliffe, 2020-06-18, Theorem 1.1 and the discussion preceding Conjecture 1.1.

Ferroni–Vecchi v1, Theorem 1.5, includes Q and Z in the sparse paving case. Ferroni–Nasr–Vecchi v1, Theorem 1.5, covers all paving matroids. [arXiv:2110.08869v1](https://arxiv.org/abs/2110.08869v1)

#### Section 5 — Do sparse paving matroids predominate?

**Open.** The logarithmic comparison of the two counting sequences is weaker than convergence of their ratio to one. [M08](free_basis.pdf) concerns a different statistic.

[Back to questions](#questions-and-progress)

### Resolved questions

#### Conjecture 1.1 (Gedeon–Proudfoot–Young) — Real-rooted matroid Kazhdan–Lusztig polynomials

**Disproved.** [First source found](https://arxiv.org/abs/2607.24186v1) · Ronnie Cheng and Shurui Liu, 2026-07-27, Kazhdan–Lusztig polynomials of matroids need not be unimodal, Corollary 1.3.

The authors also document the initial Rethlas counterexample in Appendix A. Jens Niklas Eberhardt independently found a different example, the extended binary Golay matroid, that also refutes real-rootedness of the Z-polynomial. [arXiv:2609.20903v1](https://arxiv.org/abs/2609.20903v1)

#### Question 6.3 — Are projective geometries the only connected simple degenerate matroids?

**Disproved.** [First source found](https://arxiv.org/abs/2104.14531v1) · Nicholas Proudfoot's example in Luis Ferroni and Lorenzo Vecchi, 2021-04-29, Example 6.4 in v1.

Deleting one point from PG(4,2) gives a rank-five example with polynomial 1 + t. The answer was already included at first posting.

#### Remark 3.8 in v1 — Valuativeness of the inverse Kazhdan–Lusztig polynomial Q

**Proved.** [First source found](https://arxiv.org/abs/2010.11178v3) · Federico Ardila and Mario Sanchez, 2021-11-17, Valuations and the Hopf Monoid of Generalized Permutahedra, Theorem 8.8 in v3.

The earlier arXiv versions did not contain the inverse-polynomial theorem.

#### Remark 3.12 (Remark 3.8 in v1) — Valuativeness of the Z-polynomial

**Proved.** [First source found](https://arxiv.org/abs/2208.04893v1) · Luis Ferroni and Benjamin Schröter, 2022-08-09, Valuative invariants for large classes of matroids, Theorem 11.6(a) in v1.

This is Theorem 9.3 in the revised paper. The proof uses the convolution theorem of Ardila and Sanchez.

#### Bansal–Pendavingh–van der Pol, Conjecture 22 — Almost all matroids have a circuit-hyperplane

**Proved.** [First source found](https://arxiv.org/abs/1602.04763v1) · Rudi Pendavingh and Jorn van der Pol, 2016-02-15, On the number of bases of almost all matroids, Theorem 36 in v1.

The original conjecture is stated here. [arXiv:1206.6270](https://arxiv.org/abs/1206.6270)

#### Introduction and v1 Remark 5.4 — Nonnegativity of P, Q and Z

**Proved.** [First source found for all matroids](https://arxiv.org/abs/2010.06088v1) · Tom Braden, June Huh, Jacob Matherne, Nicholas Proudfoot and Botong Wang, 2020-10-13, Singular Hodge theory for combinatorial geometries, Theorems 1.2 and 1.4.

The assertion for Z also follows by summing shifted P-polynomials. The requested direct sparse-paving proof for Q and Z appears in Ferroni–Vecchi v2, Theorem 1.6 (Theorem 1.7 in v4). [arXiv:2104.14531v2](https://arxiv.org/abs/2104.14531v2)

#### Introduction of v1 — Historical positivity conjecture for Coxeter groups

**Proved.** [First source found in general](https://arxiv.org/abs/1212.0791v1) · Ben Elias and Geordie Williamson, 2012-12-04, The Hodge theory of Soergel bimodules, Corollary 1.2.

This is the classical Kazhdan–Lusztig positivity theorem. The matroid version concerns different polynomials.

[Back to questions](#questions-and-progress)
