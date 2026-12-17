[All manuscripts](../../README.md) / Preprint 13

# Unimodality shenanigans in Ehrhart theory

[arXiv:2609.10513](https://arxiv.org/abs/2609.10513) · [First version](https://arxiv.org/abs/2609.10513v1) · [Version reviewed (v2)](https://arxiv.org/abs/2609.10513v2)

## Questions and progress

Public sources checked on 14 December 2026. [How to read the statuses](../../README.md#reading-the-results)

[Open questions and partial results (1)](#open-questions-and-partial-results) · [Resolved questions (7)](#resolved-questions)

### Open questions and partial results

#### Ferroni–Higashitani, Conjecture 3.28 — Ehrhart analogue of Gal’s conjecture

**Reduction to Gal’s conjecture.** [M42, Theorem 1.1](../../papers/13-examples-and-counterexamples-in-ehrhart-theory/Ehrhart_Gal.pdf) deduces γ-positivity from Gal’s conjecture for flag spheres, even without regularity. Ferroni’s supplementary note treats the Cayley family.

### Resolved questions

#### Conjecture 1.1 — Unimodality of h\* for IDP polytopes (attributed to Stanley, also Schepers–Van Langenhoven, Question 1.1)

**Disproved.** *First source found* · Luis Ferroni, 2026-09-09, [arXiv:2609.10513v1](https://arxiv.org/abs/2609.10513v1), Theorem 1.2.

The examples can be smooth and admit regular unimodular flag triangulations. Earlier violations of log-concavity alone did not refute unimodality.

#### Introduction — Hibi’s conjecture on unimodality for reflexive polytopes

**Disproved.** *First source found* · Mircea Mustaţă and Sam Payne, 2005-04-23, [arXiv:math/0504486v1](https://arxiv.org/abs/math/0504486v1), Example 1.1.

The six-dimensional reflexive example lacks IDP, so it leaves Conjecture 1.1 untouched.

#### Ferroni–Higashitani, Conjecture 1.2 — Log-concavity of the Ehrhart series for IDP polytopes

**Disproved.** *First source found* · Luis Ferroni, 2026-09-09, [arXiv:2609.10513v1](https://arxiv.org/abs/2609.10513v1), Theorem 1.3.

The counterexamples concern the infinite sequence of lattice-point counts.

#### Brenti, Conjecture 5.2 — Log-concavity of the Hilbert numerator for a standard graded Gorenstein domain

**Disproved.** *First source found* · Luis Ferroni, 2026-09-09, [arXiv:2609.10513v1](https://arxiv.org/abs/2609.10513v1), Theorem 1.4 and Section 6.

The Ehrhart ring of a Gorenstein IDP example has a non-log-concave numerator.

#### Ferroni–Higashitani, Question 5.12(b) — Can interior counts of a very ample polytope fail log-concavity?

**Answered affirmatively.** *First source found* · Luis Ferroni, 2026-09-09, [arXiv:2609.10513v1](https://arxiv.org/abs/2609.10513v1), Corollary 6.1 and Proposition 6.2.

The Gorenstein example fails at dilations 5, 6 and 7. A smooth example also appears in the first version.

#### After Corollary 6.1 — Failure at the first three interior counts (Ferroni–Higashitani, Question 5.12(a))

**Answered affirmatively in a public proof.** *First source found* · Cinna Davis, 2026-11-24, dimension-170 IDP construction, solved-conjectures PR 412. [Pull request #412](https://github.com/1337isnot1337/solved-conjectures/pull/412) · [Result and proof](https://itsdavis.com/solved-conjectures/results/ferroni-higashitani-early-interior-ehrhart/)

[Proof file in the repository on 2026-11-24](https://github.com/1337isnot1337/solved-conjectures/blob/0db9cab29b0181685a2555f0e8f17cb9ac437fb8/results/ferroni-higashitani-early-interior-ehrhart/PROOF.md)

This construction gives a strict inequality at dilations 1, 2 and 3. The accompanying page specifies the scope of the Lean formalization.

#### Introduction — Can a Gorenstein Cayley sum of coordinate rectangular prisms violate γ-positivity?

**Answered negatively for this family.** [First source found](https://drive.google.com/file/d/1Ivwmq8Upq5bFML6eQTygD7V_g_8PD0g0/view?usp=sharing) · Luis Ferroni, Cayley sums of rectangular prisms and Gal’s conjecture, note dated 2026-10-27, Theorem 1.1.

Version 1 announces the result. Version 2, footnote 1, points to this separate proof. [arXiv:2609.10513v2](https://arxiv.org/abs/2609.10513v2)
