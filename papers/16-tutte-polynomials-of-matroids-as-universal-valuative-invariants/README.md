[All manuscripts](../../README.md) / Paper 16

# Tutte polynomials of matroids as universal valuative invariants

[arXiv:2403.17696](https://arxiv.org/abs/2403.17696) · [First version](https://arxiv.org/abs/2403.17696v1) · [Version reviewed (v3)](https://arxiv.org/abs/2403.17696v3)

[New findings](#new-findings) · [Questions and progress](#questions-and-progress)

## New findings

### M19 · Tutte coordinates from deletion trees and rank-deficient sets

**Corrigendum** · [PDF](tutte_coordinates.pdf) · [LaTeX](tutte_coordinates.tex)

**Problem 6.4 and Theorem D.** Deletion–contraction trees give a signed counting rule. The rank-two obstruction to integrality was already recorded by [Kung in 2015](https://arxiv.org/abs/1509.02117v1), immediately after Proposition 6.7. M19 applies it to Theorem D and gives a formula for the quotient of the two integer lattices.

### M45 · Tutte ranks of simple matroids over finite fields and of simple graphic matroids

**Proof of Conjecture** · [PDF](tutte_ranks.pdf) · [LaTeX](tutte_ranks.tex) · [Verification code](tutte_ranks.py)

**Problem 6.5.** The draft gives a sum for simple matroids representable over any fixed finite field, including the binary case. For simple graphic matroids of rank $r$ it gives a sum when at least $2r-3$ edges are missing from the complete graph on $r+1$ vertices, a partition matrix for the remaining cases and a determinant valid throughout.

Run `python tutte_ranks.py test` with Python 3.10 or later to compare the graphic formula with direct enumeration through six vertices. For example, `python tutte_ranks.py field 4 7 --q 2` returns 5 and `python tutte_ranks.py graphic 9 38` returns 60. Only the standard library is needed.

*Flags describe the claims in the AI-generated manuscripts. No claim of correctness is made.*

## Questions and progress

Public sources checked on 14 December 2026. [How to read the statuses](../../README.md#reading-the-results)

[Open questions and partial results (5)](#open-questions-and-partial-results) · [Resolved questions (3)](#resolved-questions)

### Open questions and partial results

#### Problem 6.1 — Universality for other valuative invariants

**Open in general.** The requested classification is analogous to Theorem A. The paper singles out the spectrum polynomial. Knowing that it is valuative does not classify the minor- and dual-closed families on which it is universal.

#### Problem 6.2 — Classifying maximal families without dual closure

**Open.** Theorem A treats classes closed under both minors and duality. The cases at sizes four and five in Section 6.2 explain why dual closure matters.

#### Question 6.3 (unnumbered in v1) — Finitely many forbidden minors

**Open.** This asks whether each inclusion-maximal minor-closed class on which the Tutte polynomial is valuatively universal has a finite list of excluded minors.

#### Problem 6.4 (v1 Problem 6.3) — Interpret the coefficients of the graphic Schubert expansion

**Open in the public record checked.** The source proves the expansion in Theorem E. Repository draft [M19](tutte_coordinates.pdf) proposes a signed formula using deletion–contraction trees, and also treats the cuspidal and uniform variants.

#### Problem 6.5 (v1 Problem 6.4, suggested by Kung) — Tutte ranks of simple graphic and simple binary matroids

**Open in the public record checked.** The formula for all simple matroids in Section 6.4 does not determine the rank for either of these more restricted classes. Repository draft [M45](tutte_ranks.pdf) proposes formulas for both families. The extension of the shorter graphic sum to all cases with at least $r-1$ missing edges remains conjectural.

### Resolved questions

#### Theorem D — Integral coordinates in the uniform family with loops and coloops

**Disproved by an earlier example.** [First source found](https://arxiv.org/abs/1509.02117v1) · Joseph P. S. Kung, 2015-09-07, Syzygies on Tutte polynomials of freedom matroids, v1, relation following Proposition 6.5 and observation immediately after Proposition 6.7.

Kung explicitly notes failure of the integral basis property for the join-irreducible family of rank two on four elements. His relation forces the coefficient of F(1100) in F(1010) to be 1/2. This predates Theorem D. [M19](tutte_coordinates.pdf) spells out the consequence for Theorem D and proposes the general lattice quotient.

#### Section 2 — Derksen’s universality conjecture for the G-invariant

**Proved over the rationals.** [First source found](https://arxiv.org/abs/0908.2988v1) · Derksen and Fink, 2009-08-20, Valuative invariants for polymatroids, Theorem 1.4.

The theorem states the spanning assertion for rational-valued invariants. It does not by itself give an integral extension of an arbitrary homomorphism defined on a subgroup.

#### Final remarks — Multiplicative Merino–Welsh inequality for loopless, coloopless matroids

**Proved for split matroids and disproved for unrestricted matroids.** [First source found for split matroids](https://arxiv.org/abs/2204.07132v1) · Ferroni and Schröter, 2022-04-14, Theorem 1.3.

[First general counterexamples found](https://arxiv.org/abs/2311.01932v1) · Beke, Csáji, Csikvári and Pituk, 2023-11-03, Theorem 1.1.

The general matroid counterexamples do not disprove the original graph conjecture.
