[All manuscripts](../../README.md) / Paper 13

# Examples and counterexamples in Ehrhart theory

[arXiv:2307.10852](https://arxiv.org/abs/2307.10852) · [First version](https://arxiv.org/abs/2307.10852v1) · [Version reviewed (v4)](https://arxiv.org/abs/2307.10852v4)

[New findings](#new-findings) · [Questions and progress](#questions-and-progress)

## New findings

### M29 · The last possible failure of log-concavity in an Ehrhart series

**Proof of Conjecture** · [PDF](Ehrhart_cutoff.pdf) · [LaTeX](Ehrhart_cutoff.tex)

**Question 5.1.** The draft gives a finite test for log-concavity of the Ehrhart series and a sharp asymptotic bound on the last index where the inequality can fail.

### M43 · Magic positivity for the harmonic polytope

**Proof of Conjecture** · [PDF](harmonic.pdf) · [LaTeX](harmonic.tex) · [Verification code](harmonic_weighted.py)

**Problem 4.23, item 2.** Every magic coefficient of the harmonic polytope is positive. The draft determines the support of each coefficient when the two permutohedra are dilated independently and gives a common strict interlacer for the resulting $h^*$-polynomials.

Run `python harmonic_weighted.py` with Python 3.9 or later to verify the finite inequalities in rational arithmetic. The program uses only the standard library.

*Flags describe the claims in the AI-generated manuscripts. No claim of correctness is made.*

## Questions and progress

Public sources checked on 14 December 2026. [How to read the statuses](../../README.md#reading-the-results)

[Open questions and partial results (15)](#open-questions-and-partial-results) · [Public claims (5)](#public-claims) · [Resolved questions (25)](#resolved-questions)

### Open questions and partial results

#### Introduction — Balletti’s Conjecture 8.7 on three-dimensional h\*-vectors

**Partial.** The first two inequalities follow from known lower bounds. The search found no general proof or disproof of the full proposed region for polytopes with interior lattice points. [arXiv:1811.03357](https://arxiv.org/abs/1811.03357)

#### Section 2.1 — Oda’s conjecture and the stronger triangulation questions

**Open.** The IDP property for arbitrary smooth lattice polytopes, the existence of regular unimodular triangulations, and the still stronger requirement of regular unimodular flag triangulations remain open in the sources checked. [arXiv:0812.1418](https://arxiv.org/abs/0812.1418)

#### Discussion after Conjecture 3.17 — White’s conjectures on matroid toric ideals

**Partial.** *First source found for failure of symmetric-exchange generation* · M. Larson, 2026-07-02, [arXiv:2607.02208v1](https://arxiv.org/abs/2607.02208v1), Example 1.4 and Theorem 1.5.

Generation by arbitrary quadrics, the weakest version singled out in the survey, remains open in general. Failure of a quadratic Gröbner basis alone would not answer it.

#### Conjecture 3.28 in v4 (v1 Conjecture 3.26) — Ehrhart version of Gal’s conjecture

**Open in general.** The prediction is γ-positivity of h\* for Gorenstein polytopes admitting regular unimodular flag triangulations. Brändén proved the graded order-polytope case. Ferroni’s 2026-10-27 supplement, Cayley sums of rectangular prisms and Gal’s conjecture, Theorem 1.1, proves the Gorenstein Cayley-box case. [arXiv:math/0406019](https://arxiv.org/abs/math/0406019) · [Supplementary note](https://drive.google.com/file/d/1Ivwmq8Upq5bFML6eQTygD7V_g_8PD0g0/view?usp=sharing)

#### Problem 4.23, item 1 — Magic positivity for partial permutohedra

**Disproved in general, partial classification.** *First source found* · F. Liu and Z. Zhang, 2026-07-04, [arXiv:2607.03854v1](https://arxiv.org/abs/2607.03854v1), Theorems 1.3 and 1.6.

For n ≥ m−1 the only exception is P(2,1). The paper also treats n = 1, 2, 3 below that range. A full classification for n < m−1 remains open in the sources checked.

#### Problem 4.23, item 2 — Magic positivity for harmonic polytopes

**Open in the public record checked.** S. Schubr, 2026-11-27, reports explicit positive formulas at the lower end and asymptotic results at the upper end of the coefficient sequence. [Manuscript on magic positivity](https://research.luminaryoddities.org/all-research?edition=1&paper=magic-positivity-fertilitopes-harmonic-polytope-upper-coefficients). Repository draft [M43](harmonic.pdf) proposes a proof for all $n$, including a two-parameter extension.

#### Problem 4.23, item 3 — Magic positivity for bipermutahedra

**Open.** No general proof or counterexample located.

#### Problem 4.23, item 5 — Magic positivity for generalized parking-function polytopes

**Disproved in general, partial classification.** *First source found for the exceptional triangle* · F. Liu and Z. Zhang, 2026-07-04, [arXiv:2607.03854v1](https://arxiv.org/abs/2607.03854v1), Theorem 1.3, P(2,1).

The triangle is the ordinary parking-function polytope in dimension two. C. Hill, A. Luo, V. Trinh and A. R. Vindas-Meléndez, 2026-07-16, Theorem 7.2, prove that it is the only exception in the two-parameter family Xₙ(a,b,…,b). [arXiv:2607.15503v1](https://arxiv.org/abs/2607.15503v1)

For unrestricted vectors in dimension at least three, the earliest public counterexample claim found is E. Chan, 2026-11-26, [aiXiv:2611.03093](https://aixiv.online/abs/2611.03093), in dimension 14.

#### After Problem 4.23 — Classification of magic-positive Y-generalized permutohedra

**Open in general.** N. Avila, L. Ferroni and A. H. Morales, 2026, Theorem 1.3, give a sufficient condition for large coefficients. Example 5.3 exhibits failure in general. [arXiv:2603.19194v1](https://arxiv.org/abs/2603.19194v1)

#### Question 5.1 — When is the Ehrhart series log-concave?

**Partial.** The survey proves several sufficient conditions in Proposition 5.3 and Theorem 5.9, with arbitrarily many possible failures as dimension grows in Theorem 5.2. [arXiv:2307.10852v1](https://arxiv.org/abs/2307.10852v1)

[M29](Ehrhart_cutoff.pdf) proposes a finite test in terms of h\*, dimension and degree. A structural characterization remains open in the public record checked.

#### Section 6.1 — Unimodality of matroid h\*-polynomials

**Open in general.** The known failure of real-rootedness does not decide the unimodality question of De Loera, Haws and Köppe. Neither does a counterexample for general IDP polytopes.

#### Section 6.1 — Unimodality of h\* for alcoved polytopes

**Open in general.** The question of Sinn and Sjöberg remains open in the sources checked. Positivity of Ehrhart coefficients for the narrower class of polypositroids would not imply it.

#### Section 6.1 — Real-rootedness of h\* for shard polytopes

**Open in the public record checked.** Ferroni, Morales and Panova, Proposition 5.8, identify type A shard polytopes with snake matroid polytopes. The general counterexample for series-parallel matroids does not by itself settle this subclass. [arXiv:2503.16403v1](https://arxiv.org/abs/2503.16403v1)

#### Section 6.1 — Hypersimplex h\*-real-rootedness and unimodality

**Open in general.** K. Adiprasito and M. Zhang, Eventual unimodality of the hypersimplex, prove results in rank three and for each fixed rank when the ground set is sufficiently large. [hal-05747878v1](https://hal.science/hal-05747878v1)

#### Section 6.1 — Remaining order-polytope questions

**Open in general.** The search found no resolution of h\*-unimodality or h\*-log-concavity for arbitrary order polytopes. For graded posets, γ-positivity gives unimodality, but real-rootedness and log-concavity remain open in the sources checked. [arXiv:math/0406019](https://arxiv.org/abs/math/0406019)

[Back to questions](#questions-and-progress)

### Public claims

#### Conjecture 4.8 — Ehrhart positivity for positroids

**Public proof claims.** *First source found* · L. Ferroni, 2026-11-19, Ehrhart positivity for polypositroids, [Hexagon 2611.00653v1](https://hexagonmath.org/2611.00653v1), Theorem 1.1 and Corollary 1.2.

This proves the stronger statement for integral polypositroids. Y. Li and S. Shao posted Theorem 1.1 of their paper on 2026-11-26. Their arXiv comments report an earlier discovery date of 2026-10-13. [arXiv:2611.36392v1](https://arxiv.org/abs/2611.36392v1) · [arXiv:2611.36392v2](https://arxiv.org/abs/2611.36392v2)

#### Conjecture 4.9(i) — Ehrhart positivity for edge polytopes

**Public counterexample claim.** [First source found](https://itsdavis.com/solved-conjectures/results/ferroni-higashitani-edge-polytope-ehrhart/proof/) · C. Davis, 2026-12-08, Disproof of the Ehrhart Positivity Conjecture for Edge Polytopes.

[Proof file in the repository on 2026-12-08](https://github.com/1337isnot1337/solved-conjectures/blob/f5d1bcf037190e072372cb2d34867bb79a90963c/results/ferroni-higashitani-edge-polytope-ehrhart/PROOF.md)

The construction covers disjoint unions of four equal cliques and a connected family.

#### Conjecture 4.9(ii) — Ehrhart positivity for symmetric edge polytopes

**Public counterexample claim.** [First source found](https://aixiv.online/abs/2612.04104) · J. Nistal, 2026-12-12, Symmetric edge polytopes need not be Ehrhart positive, Theorem 1.

The claimed counterexamples have negative linear Ehrhart coefficients even though their h\*-polynomials are γ-positive.

#### Problem 4.23, item 4 — Magic positivity for fertilitopes

**Public counterexample claim.** [First source found](https://research.luminaryoddities.org/all-research?edition=1&paper=magic-positivity-fertilitopes-harmonic-polytope-upper-coefficients) · S. Schubr, 2026-11-27, Magic positivity of fertilitopes and the upper coefficients of the harmonic polytope, edition 1.

The reported negative coefficients rule out universal positivity. The same source gives sufficient conditions on weights in the tree of simplex supports.

#### Section 6.1 — Unimodular triangulations of lattice zonotopes

**Public counterexample claim.** *First source found* · P. Graham, 2026-11-23, A lattice parallelepiped with no unimodular triangulation, [Hexagon 2611.00855v1](https://hexagonmath.org/2611.00855v1).

The proposed four-dimensional parallelepiped is already a lattice zonotope.

[Back to questions](#questions-and-progress)

### Resolved questions

#### Conjectures 1.1 and 3.2 — Unimodality of h\* for IDP polytopes

**Disproved.** [First source found](https://arxiv.org/abs/2609.10513v1) · L. Ferroni, 2026-09-09, Unimodality shenanigans in Ehrhart theory, Theorem 1.2.

Theorem 4.1 also supplies smooth examples with regular unimodular flag triangulations. The counterexamples disprove the broader unimodality prediction for standard graded Cohen–Macaulay domains attributed to Brenti in Section 3.

#### Conjectures 1.2 and 5.7 — Log-concavity of Ehrhart series for IDP polytopes

**Disproved.** *First source found* · L. Ferroni, 2026-09-09, [arXiv:2609.10513v1](https://arxiv.org/abs/2609.10513v1), Theorem 1.3.

The nine-dimensional examples violate log-concavity at the second positive index. This concerns the values E(0), E(1), …, distinct from the coefficients of h\* in Question 3.9(b).

#### Conjecture 3.1 — Stanley’s log-concavity conjecture for standard graded Cohen–Macaulay domains

**Disproved.** [First source found](https://doi.org/10.1007/978-1-4612-2752-6_14) · G. Niesi and L. Robbiano, 1993, Disproving Hibi’s Conjecture with CoCoA or Projective Curves with bad Hilbert Functions, Example 2.3.

The h-vector (1, 3, 5, 4, 4, 1) has 4² < 5·4. The IDP-polytope version is addressed separately in Question 3.9(b).

#### Question 3.4(a) — Log-concavity of h\* under Cartesian products

**Proved.** [First source found](https://arxiv.org/abs/2609.11589v1) · Y. Liu and J. Mao, 2026-09-10, Preservation of log-concavity under Hadamard products, Theorem 1.2 and Corollary 5.1.

The statement uses the survey’s convention that log-concavity excludes internal zeros.

#### Question 3.4(b) — Unimodality of h\* under Cartesian products

**Disproved.** [First source found](https://arxiv.org/abs/2309.16848v1) · G. Balletti, 2023-09-28, A genetic algorithm to search the space of Ehrhart h\*-vectors, Theorem 4.4.

The product has dimension 52. The survey’s earlier Example 3.5 answered the analogous question for general polynomial sequences, outside Ehrhart theory.

#### Question 3.9(a) — A very ample polytope with nonunimodal h\*

**Answered affirmatively.** *First source found* · J. Hofscheier, V. Kurylenko and B. Nill, 2026-08-21, [arXiv:2608.21507v1](https://arxiv.org/abs/2608.21507v1), Theorem 1.3.

Their 58-dimensional example is a Cartesian square and is not IDP. The IDP counterexamples followed in September 2026.

#### Question 3.9(b) — An IDP polytope with non-log-concave h\*

**Answered affirmatively.** *First source found* · J. Hofscheier, V. Kurylenko and B. Nill, 2025-05-24, [arXiv:2505.18896v1](https://arxiv.org/abs/2505.18896v1), Theorem 1.2.

The seven-dimensional example has h\* = (1, 2, 3, 4, 5, 3, 2, 1). Theorem 1.3 also gives a 0/1 example.

#### Conjecture 3.17 — Quadratic triangulations of integral generalized permutohedra

**Disproved.** *First source found* · J. A. De Loera, L. Ferroni, S. Morales and J. Rambau, 2026-06-09, [arXiv:2606.11014v1](https://arxiv.org/abs/2606.11014v1), Theorem 1.1.

The Fano matroid base polytope has no regular unimodular flag triangulation. This also answers the Herzog–Hibi question about quadratic Gröbner bases.

#### Section 3.3 — Hibi’s conjecture on unimodality of h\* for reflexive polytopes

**Disproved.** [First source found](https://arxiv.org/abs/math/0504486) · M. Mustaţă and S. Payne, 2005, Ehrhart polynomials and stringy Betti numbers.

#### Section 3.3 — Hibi–Ohsugi unimodality for Gorenstein IDP polytopes

**Proved.** [First source found](https://arxiv.org/abs/2210.10734v1) · K. Adiprasito, S. Papadakis, V. Petrotou and J. K. Steinmeyer, 2022-10-19, Beyond positivity in Ehrhart theory, Theorem 1.3.

The theorem treats the reflexive IDP case. The passage to general Gorenstein IDP polytopes uses W. Bruns and T. Römer, h-vectors of Gorenstein polytopes, Corollary 7. [arXiv:math/0508392](https://arxiv.org/abs/math/0508392)

#### Conjecture 3.28 in v1 — Existence of a Gorenstein polytope with a quadratic triangulation and nonreal h\* roots

**Proved.** *First source found* · H. Ohsugi and A. Tsuchiya, 2018-10-29, [arXiv:1810.12258v1](https://arxiv.org/abs/1810.12258v1), Example 3.6 and the proof of Proposition 3.7.

The example and its flag regular unimodular triangulation predate the survey. Ferroni and Higashitani explicitly resolved their v1 conjecture in v2 (2023-07-27), Theorem 3.23, now Theorem 3.24. [arXiv:2307.10852v2](https://arxiv.org/abs/2307.10852v2)

#### Conjecture 4.3 — Prescribed signs of Ehrhart coefficients

**Proved in the corrected formulation.** *First source found* · F. Liu, S. Tao and G. Xin, 2026-05-22, [arXiv:2605.23544v1](https://arxiv.org/abs/2605.23544v1), Theorem 1.7.

The Hibi–Higashitani–Tsuchiya–Yoshida problem allows arbitrary negative positions among 1 through d−2. The survey corrected the required nonnegative positions from {0, 1, d} to {0, d−1, d} in v2. The literal v1 statement fails because the second-highest coefficient is half the normalized boundary volume. [arXiv:2307.10852v2](https://arxiv.org/abs/2307.10852v2)

#### Theorem 4.5 and Section 6.1 — Ehrhart positivity for matroids and integral generalized permutohedra

**Disproved.** [First source found](https://arxiv.org/abs/2105.04465v1) · L. Ferroni, 2021-05-10, Matroids are not Ehrhart positive, v1 Theorem 2.9.

A rank-nine sparse paving matroid on 20 elements disproves both the De Loera–Haws–Köppe and Castillo–Liu conjectures.

#### Remark 4.7 — Bruns’s question on Ehrhart positivity for smooth polytopes

**Disproved.** [First source found](https://arxiv.org/abs/1704.05532) · F. Castillo, F. Liu, B. Nill and A. Paffenholz, 2017, Smooth polytopes with negative Ehrhart coefficients.

#### After Conjecture 4.8 — Fan–Li positivity for notched rectangle matroids

**Proved.** [First source found](https://arxiv.org/abs/2605.22673v1) · L. Ferroni, A. H. Morales and G. Panova, 2026-05-21, Ehrhart positivity for lattice path matroids, Theorem 1.2.

The result includes all Schubert matroids and hence the cuspidal class.

#### After Conjecture 4.8 — Hanely et al. on Ehrhart positivity of panhandle matroids

**Proved.** *First source found* · D. Deligeorgaki, D. McGinnis and A. R. Vindas-Meléndez, 2023-11-02, [arXiv:2311.01640v1](https://arxiv.org/abs/2311.01640v1), Theorem 1.2.

#### Section 4.3 — Postnikov’s question on Ehrhart positivity and h\*-unimodality

**Answered.** [First source found](https://arxiv.org/abs/1804.08258v1) · F. Liu and L. Solus, 2018-04-23, On the Relationship Between Ehrhart Unimodality and Ehrhart Positivity.

All four combinations occur. The survey’s Theorem 4.10 gives a positive implication with the additional hypothesis of real-rootedness of the Ehrhart polynomial.

#### Section 5.1 — Implications between h\*-unimodality, Ehrhart positivity and log-concavity of the Ehrhart series

**Answered.** *First source found* · L. Ferroni and A. Higashitani, 2023-07-20, [arXiv:2307.10852v1](https://arxiv.org/abs/2307.10852v1), Theorems 5.4, 5.5 and 5.8.

Neither h\*-unimodality nor Ehrhart positivity suffices for log-concavity of the series. Conversely a log-concave series need not have unimodal h\*.

#### Question 5.10 in v1 — Log-concavity of the interior Ehrhart series for all lattice polytopes

**Disproved.** *First source found* · L. Ferroni and A. Higashitani, 2023-09-29, [arXiv:2307.10852v3](https://arxiv.org/abs/2307.10852v3), Theorem 5.10 (v4 Theorem 5.11).

A four-dimensional reflexive polytope has first three interior counts 1, 6, 41. It is not very ample.

#### Question 5.12(a) (v3 Question 5.11(a)) — Failure at the first three interior counts for a very ample polytope

**Public affirmative answer.** *First source found* · C. Davis, 2026-11-24, A counterexample at the first three interior Ehrhart values. [Pull request #412](https://github.com/1337isnot1337/solved-conjectures/pull/412) · [Written proof](https://itsdavis.com/solved-conjectures/results/ferroni-higashitani-early-interior-ehrhart/proof/)

[Proof file in the repository on 2026-11-24](https://github.com/1337isnot1337/solved-conjectures/blob/0db9cab29b0181685a2555f0e8f17cb9ac437fb8/results/ferroni-higashitani-early-interior-ehrhart/PROOF.md)

The dimension-170 IDP example satisfies $|E(-2)|^2 < |E(-1)|\cdot|E(-3)|$.

#### Question 5.12(b) (v3 Question 5.11(b)) — Any failure of interior log-concavity for a very ample polytope

**Answered affirmatively.** *First source found* · L. Ferroni, 2026-09-09, [arXiv:2609.10513v1](https://arxiv.org/abs/2609.10513v1), Corollary 6.1.

The Gorenstein IDP example fails at the sixth interior count. By Proposition 5.10 of the survey in v4, this also disproves the proposed log-concavity of the absolute K-polynomial coefficients for very ample polytopes.

#### Section 6.1 and the discussion before Problem 4.23 — Real-rootedness of matroid and generalized permutohedron h\*-polynomials

**Disproved.** *First source found* · H. Fu, 2026-09-29, [arXiv:2609.37439v1](https://arxiv.org/abs/2609.37439v1), Theorem 1.1(2).

The theta graph with path lengths 4, 561 and 600 and the dual rank-two matroid have the same non-real-rooted h\*. Every matroid base polytope is a generalized permutohedron.

#### Section 6.1 — Ehrhart positivity for shard polytopes

**Proved.** [First source found](https://arxiv.org/abs/2503.16403v1) · L. Ferroni, A. H. Morales and G. Panova, 2025-03-20, Skew shapes, Ehrhart positivity, and beyond, Corollaries 1.3 and 5.9.

The result applies to type A shard polytopes.

#### Section 6.1 — Neggers–Stanley real-rootedness for order polytopes

**Disproved.** [First source found for naturally labeled posets](https://doi.org/10.1090/S0002-9947-06-04271-1) · J. R. Stembridge, Counterexamples to the poset conjectures of Neggers, Stanley, and Stembridge, circulated in 2005 and published in 2007.

Counterexamples for arbitrary labelings predated this result. The naturally labeled case is the one needed for order polytopes.

#### Section 6.1 — Ohsugi–Tsuchiya γ-positivity for symmetric edge polytopes

**Disproved.** [First source found](https://arxiv.org/abs/2607.02424v1) · L. Ferroni, 2026-07-02, Symmetric edge polytopes are not gamma-positive, Theorem 1.1.

This concerns h\* in the γ-basis, a separate assertion from Conjecture 4.9(ii).

[Back to questions](#questions-and-progress)
