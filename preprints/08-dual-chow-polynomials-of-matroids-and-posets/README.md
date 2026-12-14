[All manuscripts](../../README.md) / Preprint 8

# Dual Chow polynomials of matroids and posets

[arXiv:2605.28474](https://arxiv.org/abs/2605.28474) · [First version](https://arxiv.org/abs/2605.28474v1)

[New findings](#new-findings) · [Questions and progress](#questions-and-progress)

## New findings

### M11 · A degree-one obstruction to Lefschetz dual Chow modules

**Counterexample to conjecture** · [PDF](Dual_Chow_obstruction.pdf) · [LaTeX](Dual_Chow_obstruction.tex)

**Questions 7.1 and 7.2.** A degree-one obstruction rules out the module in Question 7.2 and the literal Leray subquotient construction for Question 7.1. The broader existence question in 7.1 remains open.

*Flags describe the claims in the AI-generated manuscripts. No claim of correctness is made.*

## Questions and progress

Public sources checked on 14 December 2026. [How to read the statuses](../../README.md#reading-the-results)

[Open questions and partial results (4)](#open-questions-and-partial-results) · [Resolved questions (5)](#resolved-questions)

### Open questions and partial results

#### Question 7.1 — A dual Chow module from the projective Leray model

**Open in the public record checked.** Draft [M11](Dual_Chow_obstruction.pdf) gives a dimension obstruction to a literal subquotient of that model. A natural construction using additional coefficient spaces remains a separate question.

#### Question 7.2 — Lefschetz and Hodge–Riemann properties for the dual Chow module

**Open in the public record checked.** [M11](Dual_Chow_obstruction.pdf) proposes a negative answer. For a non-Boolean lattice of rank at least three, its argument obstructs even the map from the bottom degree to the top.

#### Follow-up to Question 7.2 — Augmented dual Chow module

**Open in the public record checked.** [M11](Dual_Chow_obstruction.pdf) proposes an obstruction to the augmented Lefschetz property in non-Boolean rank at least two. This leaves the question of a natural module without that property.

#### Section 7.3 — Why do the inverse KL and dual Chow deletion formulas use different flat sets?

**Open research direction.** No general explanation or alternative proof by the suggested method was located.

### Resolved questions

#### Conjecture 7.3 and the next paragraph — Real-rootedness of the dual Chow and dual right augmented Chow polynomials

**Disproved in a public proof.** [First source found](https://itsdavis.com/solved-conjectures/results/caiolo-ferroni-hoster/proof/) · Cinna Davis, Counterexample to the Caiolo–Ferroni–Hoster conjecture, proof dated 2026-11-23, merged into solved-conjectures on 2026-11-24.

[Proof file in the repository on 2026-11-24](https://github.com/1337isnot1337/solved-conjectures/blob/fcc42ca163b8c292e188e6ac445c37aad3e41da7/results/caiolo-ferroni-hoster/PROOF.md) [Pull request #326](https://github.com/1337isnot1337/solved-conjectures/pull/326)

For any prime power q ≥ 17, the rank-five example has a quartic without real roots and a quintic whose only real root is −1. The proof page gives the scope of the accompanying Lean verification.

#### Follow-up to Conjecture 7.3 — Interlacing

**Disproved.** [First source found](https://itsdavis.com/solved-conjectures/results/caiolo-ferroni-hoster/proof/) · Cinna Davis, 2026-11-23, rank-five counterexample to the two real-rootedness claims.

[Proof file in the repository on 2026-11-24](https://github.com/1337isnot1337/solved-conjectures/blob/fcc42ca163b8c292e188e6ac445c37aad3e41da7/results/caiolo-ferroni-hoster/PROOF.md)

Even requiring that both polynomials be real-rooted does not rescue interlacing. The first such example located is silverdolphin863, 2026-12-07, Failure of Interlacing for Dual Chow Polynomials of Rank-Four Matroids, M₄₆₁. [Zenodo record 24934444](https://doi.org/10.5281/zenodo.24934444) · [Rank computations](https://itsdavis.com/solved-conjectures/results/caiolo-ferroni-hoster/ranks/)

For paving matroids all three assertions hold by Liu, Wang and Xiao, 2026-11-30, Theorem 1.2. [arXiv:2611.40956v1](https://arxiv.org/abs/2611.40956v1)

#### Remark 7.4 — Dual real-rootedness for Cohen–Macaulay posets

**Disproved.** *First source found* · Giovanni Caiolo, Luis Ferroni and Elena Hoster, 2026-05-27, [arXiv:2605.28474v1](https://arxiv.org/abs/2605.28474v1), Remark 7.4 and Figure 5.

The EL-shellable example already appears in the source.

#### Section 7.2 and end of Section 7.4 — Real-rootedness of ordinary Chow and Bergman h-polynomials of matroids

**Disproved.** *First source found* · Gergely Bérczi, Basile Coron, Christopher Eur and Shiyue Li, 2026-10-12, [arXiv:2610.17135v1](https://arxiv.org/abs/2610.17135v1), Corollary D.

This addresses the conjectures of Huh–Stevens, Ferroni–Schröter and Athanasiadis–Kalampogia-Evangelinou about ordinary or augmented Chow and chain polynomials. The dual case needs a separate argument.

#### Remark 7.4 — Ordinary real-rootedness for Cohen–Macaulay posets

**Disproved.** *First source found* · Luis Ferroni, Jacob Matherne and Lorenzo Vecchi, 2026-05-05, [arXiv:2411.04070v3](https://arxiv.org/abs/2411.04070v3), Remark 4.26 and Figure 4.

The distributive lattice there concerns the ordinary Chow polynomial. The example for its dual is in Caiolo–Ferroni–Hoster.
