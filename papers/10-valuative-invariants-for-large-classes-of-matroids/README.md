[All manuscripts](../../README.md) / Paper 10

# Valuative invariants for large classes of matroids

[arXiv:2208.04893](https://arxiv.org/abs/2208.04893) · [First version](https://arxiv.org/abs/2208.04893v1) · [Version reviewed (v4)](https://arxiv.org/abs/2208.04893v4)

[Featured manuscript](#featured-manuscript) · [New findings](#new-findings) · [Questions and progress](#questions-and-progress)

## Featured manuscript

**Nonnegativity of Speyer’s polynomial via weighted simplicial cochains**

**Proof of Conjecture** · [PDF](../../featured%20papers/nonnegativity-speyer-g-polynomial/Speyer_cochains.pdf) · [LaTeX](../../featured%20papers/nonnegativity-speyer-g-polynomial/Speyer_cochains.tex)

**Conjecture 9.20.** The draft uses weighted simplicial cochains to argue that every coefficient of Speyer’s polynomial is nonnegative. Section 7.1 applies the Ferroni–Schröter paving formula to show that, for a connected sparse paving matroid of rank at least two with $\lambda$ circuit-hyperplanes, the polynomial $Q_M(t)=(1+g_M(t))/(1+t)$ satisfies $Q_M(t)=Q_{U_{r,n}}(t)-\lambda t$. See also [Paper 15](../../papers/15-schubert-matroids-delannoy-paths-and-speyers-invariant/).

## New findings

### M23 · Prescribing the numbers of stressed subsets of elementary split matroids

**Proof of Conjecture** · [PDF](stressed_profiles.pdf) · [LaTeX](stressed_profiles.tex)

**Problem 4.16 (14.1 in v1).** An integer feasibility test determines which prescribed numbers of stressed subsets can occur. The asymptotic bounds assume fixed rank and bounded subset sizes.

### M24 · Flat enumerators and Kazhdan–Lusztig polynomials of elementary split matroids

**Partial result** · [PDF](flat_enumerators.pdf) · [LaTeX](flat_enumerators.tex)

**Sections 8.3, 9.1 and 9.4.** The draft counts chains of flats and gives a recurrence for the Kazhdan–Lusztig and Z-polynomials of elementary split matroids. It also tests which flat enumerators are valuative.

## Related work

**Proof of Conjecture** · [M08 · Free bases](../../papers/04-matroid-relaxations-and-kazhdan-lusztig-non-degeneracy/free_basis.pdf) in [Paper 4](../../papers/04-matroid-relaxations-and-kazhdan-lusztig-non-degeneracy/). The free-basis comparison leaves the predominance of sparse paving matroids open.

*Flags describe the claims in the AI-generated manuscripts. No claim of correctness is made.*

## Questions and progress

Public sources checked on 14 December 2026. [How to read the statuses](../../README.md#reading-the-results)

[Open questions and partial results (8)](#open-questions-and-partial-results) · [Public claims (3)](#public-claims) · [Resolved questions (13)](#resolved-questions)

### Open questions and partial results

#### V1 Questions 1.1 and 1.2 — Detecting valuations and finding useful subdivisions

**Partial.** [First source found for a universal test](https://arxiv.org/abs/0908.2988) · Harm Derksen and Alex Fink, 2009, Valuative invariants for polymatroids, Theorem 1.4.

For the stressed-subset construction, Ferroni and Schröter give the relaxation and subdivision formulas in v1 Theorems 1.3–1.6. A general characterization of matroids with no nontrivial subdivisions remains open. [arXiv:2208.04893v1](https://arxiv.org/abs/2208.04893v1)

#### Conjecture 4.10 (v1 4.1) — Sparse-paving predominance

**Open.** Pendavingh and van der Pol proved asymptotic equivalence for logarithms of counts. This does not imply that the ratio of counts tends to one. The free-basis comparison in [M08](../04-matroid-relaxations-and-kazhdan-lusztig-non-degeneracy/free_basis.pdf) also leaves this open. [arXiv:1411.0935](https://arxiv.org/abs/1411.0935)

#### Conjecture 4.11 — Elementary split predominance after removing sparse paving matroids

**Open.** Both limits, for labeled matroids and for isomorphism classes, remain unresolved. Conjecture 4.10 alone would not establish these conditional limits.

#### Problem 4.16 (v1 14.1) — Feasibility of prescribed numbers of stressed subsets

**Open in the public record checked.** Draft [M23](stressed_profiles.pdf) proposes an exact finite feasibility test. For the two follow-ups on improving Lemma 4.15 and bounding maximal profiles, [M23](stressed_profiles.pdf) gives inequalities and a fixed-rank asymptotic result. Exact extremal profiles in general remain open.

#### Section 5.3 (v1 §14) — Extending the split formula and relaxation

**Partial.** [First source found for the expansion by chains of cyclic flats](https://arxiv.org/abs/1602.07167) · Simon Hampe, 2016, The intersection ring of matroids, Theorem 3.12.

Theorem 5.9 here gives the corresponding formula for valuations of all loopless matroids. A general extension of the relaxation operation beyond stressed subsets is a separate open problem.

#### V1 Remark 7.10 — Unimodality and real-rootedness of matroid Ehrhart h\*-polynomials

**Open for unimodality, disproved for real-rootedness.** *First source found for the counterexample* · Houshan Fu, 2026-09-29, [arXiv:2609.37439v1](https://arxiv.org/abs/2609.37439v1), Theorem 1.1.

The same paper proves ultra log-concavity in rank or corank two.

#### Sections 8.3–8.4 and 9.4 — Further valuative formulas

**Partial.** [M24](flat_enumerators.pdf) proposes formulas for chain counts, Kazhdan–Lusztig and Z-polynomials and tests the order and zeta polynomials of the lattice of flats. The conormal ring question and the full list of other valuation and evaluation problems in §9.4 remain unresolved here. For topological zeta functions see Ferroni and Vecchi, 2026. [arXiv:2606.05869v1](https://arxiv.org/abs/2606.05869v1)

#### Section 9.1 — Gedeon’s uniform dominance conjecture and its variants

**Open in general.** [First source found for the full paving class](https://arxiv.org/abs/2110.08869v1) · Ferroni, Nasr and Vecchi, 2021-10-17, Theorem 1.5, for P, Q and Z.

Ferroni and Schröter treat the corank-two comparison for Z in v1 Theorem 11.17 (v4 Theorem 9.10), using a stronger γ comparison. The general coefficient bounds remain open. [arXiv:2208.04893v1](https://arxiv.org/abs/2208.04893v1)

[Back to questions](#questions-and-progress)

### Public claims

#### Section 7.2 — Ehrhart positivity of positroids

**Public proof claims.** [First source found](https://hexagonmath.org/pdf/2611.00653v1) · Luis Ferroni (contributor), 2026-11-19, Ehrhart positivity for polypositroids, Theorem 1.1 and Corollary 1.2.

Li and Shao report an earlier discovery date in the comments to their later public posting. See paper 6 for details. [arXiv:2611.36392](https://arxiv.org/abs/2611.36392)

#### Conjecture 9.20 (v1 13.14) — Nonnegative coefficients of Speyer’s g-polynomial

**Public claim.** *First source found* · Andrew Berget and Alex Fink, 2024-12-16, §1.4, invoking the original Fink–Shaw–Speyer reduction. The deduction has a gap because the corrected reduction needs an extra hypothesis. [arXiv:2412.11759v1](https://arxiv.org/abs/2412.11759v1) · [arXiv:2411.19521v2](https://arxiv.org/abs/2411.19521v2)

Anish Gupta gives a later proposed general proof, 2026-12-12, Theorem A. The sparse paving case appears in the source paper, v1 Theorem 13.15. Gao and Xie prove the split case, Theorem 1.1. [Zenodo record 25133033](https://doi.org/10.5281/zenodo.25133033) · [arXiv:2609.35550v1](https://arxiv.org/abs/2609.35550v1)

#### V1 Conjecture 13.13 (v2 13.14) — Tropical f-vector bounds

**Public claim for hypersimplices, open in the wider formulation checked.** *First source found for the hypersimplex claim* · Berget and Fink, 2024-12-16, Theorem E, subject to the gap in the original Fink–Shaw–Speyer reduction. Gupta’s later Theorem B specifically addresses hypersimplices. [arXiv:2412.11759v1](https://arxiv.org/abs/2412.11759v1) · [Zenodo record 25133033](https://doi.org/10.5281/zenodo.25133033)

The literal v1 conjecture here quantifies over subdivisions of the base polytope of every connected matroid. The statement of Gupta’s Theorem B alone does not establish that larger scope.

[Back to questions](#questions-and-progress)

### Resolved questions

#### Conjecture 7.9 (v1 7.2) — De Loera–Haws–Köppe Ehrhart positivity

**Disproved.** [First source found](https://arxiv.org/abs/2105.04465v1) · Luis Ferroni, 2021-05-10, Matroids are not Ehrhart positive, v1 Theorem 2.9.

The counterexample has rank nine on twenty elements.

#### After Lemma 7.14 (v1 Lemma 7.8) — Ehrhart positivity of cuspidal matroids

**Proved.** [First source found](https://arxiv.org/abs/2605.22673v1) · Luis Ferroni, Alejandro Morales and Greta Panova, 2026-05-21, Ehrhart positivity for lattice path matroids, Theorem 1.2.

The theorem covers Schubert matroids, including cuspidal matroids, settling Fan and Li’s Conjecture 1.6. Theorem 3.7 gives a polynomial formula via paths.

#### Corollary 7.22 — Larson’s question about $T_M(x+1,x+1)$

**Disproved.** [First source found](https://arxiv.org/abs/2208.04893v3) · Luis Ferroni and Benjamin Schröter, 2023-12-03, this paper, v3 Corollary 7.22.

The example fails even unimodality. The question was posed in March 2023, after v1 and v2.

#### V1 Conjecture 9.3 (v4 §8.2) — Mason’s log-concavity and ultra-log-concavity for flats

**Disproved.** [First source found](https://arxiv.org/abs/2607.02208v1) · Matt Larson, 2026-07-02, Counterexamples to two conjectures about matroids, Example 2.2 and Theorem 2.3.

The graphic example fails ordinary log-concavity and therefore also its stronger normalization.

#### V1 Conjecture 9.3 (v4 §8.2) — Rota’s unimodality for flats

**Disproved.** [First source found](https://arxiv.org/abs/2607.22515v1) · Alexander Divoux, Chayim Lowen and Shouda Wang, 2026-07-24, Matroid flat counts are not unimodal, Theorem 1.2.

A later paper with Matt Larson constructs arbitrarily many peaks. [arXiv:2608.07342](https://arxiv.org/abs/2608.07342)

#### V1 Theorem 9.4 — Dowling–Wilson top-heaviness

**Proved.** [First source found for all matroids](https://arxiv.org/abs/2010.06088v1) · Tom Braden, June Huh, Jacob Matherne, Nicholas Proudfoot and Botong Wang, 2020-10-13, Theorem 1.1.

#### Conjectures 8.9 and 8.18 (v1 9.9 and 10.19) — Real-rootedness of chain and Chow polynomials

**Disproved.** *First source found* · Gergely Bérczi, Basile Coron, Christopher Eur and Shiyue Li, 2026-10-12, [arXiv:2610.17135v1](https://arxiv.org/abs/2610.17135v1), Theorem C and Corollary D.

Both polynomials can fail log-concavity. The example also applies to augmented Chow polynomials.

#### Remark 8.15 — Dotsenko’s Koszulness conjecture

**Proved.** [First source found](https://arxiv.org/abs/2111.00393v1) · Matthew Mastroeni and Jason McCullough, 2021-10-31, Chow rings of matroids are Koszul, Theorem 1.1.

#### V1 Conjecture 10.18 — Hameister–Rao–Simpson’s uniform Chow identity

**Proved.** *First source found* · Luis Ferroni, Jacob Matherne, Matthew Stevens and Lorenzo Vecchi, 2022-12-06, [arXiv:2212.03190v1](https://arxiv.org/abs/2212.03190v1), Corollary 3.16 and Appendix A.

The proof gives the binomially inverted formula in v1. The separate extra-coloop variant proposed in v1 equation (25) was replaced by the computable recursion in v4 equation (22). No separate proof of that exact variant was located.

#### V1 §11 — Ferroni–Nasr–Vecchi’s γ-positivity conjecture for Z

**Proved.** *First source found* · Ferroni, Matherne, Stevens and Vecchi, 2022-12-06, [arXiv:2212.03190v1](https://arxiv.org/abs/2212.03190v1), Theorem 4.7.

#### Section 9.1 — Real-rootedness of P and Z

**Disproved in general.** [First source found for P](https://arxiv.org/abs/2607.24186v1) · Ronnie Cheng and Shurui Liu, 2026-07-27, Corollary 1.3.

[First source found for Z](https://arxiv.org/abs/2609.20903v1) · Jens Niklas Eberhardt, 2026-09-17, §6, extended binary Golay matroid.

The special case of arbitrary corank-two matroids beyond the finite verification in Theorem 9.11 remains open in the sources checked.

Earlier announcement. Ferroni reported Eberhardt’s counterexample on MathOverflow on 2026-07-28, before the detailed preprint. [MathOverflow answer](https://mathoverflow.net/a/513674)

#### Theorem 9.15 — Speyer’s uniqueness conjecture for the g-polynomial

**Proved.** [First source found stating uniqueness explicitly](https://arxiv.org/abs/2208.04893v2) · Ferroni and Schröter, 2022-09-08, this paper, v2 Theorem 13.8.

See Theorem 9.15 and Appendix A of v4 for the conditions concerning loops and coloops and the spanning argument. [arXiv:2208.04893v4](https://arxiv.org/abs/2208.04893v4)

#### Example 9.30 — Kook–Reiner–Stanton, Question 2 on spectrum polynomials

**Answered negatively.** [First source found](https://arxiv.org/abs/2208.04893v1) · Ferroni and Schröter, 2022-08-09, this paper, v1 Example 12.10.

Two rank-three matroids on nine elements have identical spectrum polynomials and different Tutte polynomials.

[Back to questions](#questions-and-progress)
