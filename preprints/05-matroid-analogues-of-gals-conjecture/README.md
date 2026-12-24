[All manuscripts](../../README.md) / Preprint 5

# Matroid analogues of Gal’s conjecture

[arXiv:2604.04550](https://arxiv.org/abs/2604.04550) · [First version](https://arxiv.org/abs/2604.04550v1) · [Version reviewed (v4)](https://arxiv.org/abs/2604.04550v4)

[Featured manuscript](#featured-manuscript) · [New findings](#new-findings) · [Questions and progress](#questions-and-progress)

## Featured manuscript

### Real-rooted integer polynomials and balanced face vectors

**Proof of Conjecture** · [PDF](../../featured%20papers/bell-skandera-balanced-complexes/Bell_Skandera.pdf) · [LaTeX](../../featured%20papers/bell-skandera-balanced-complexes/Bell_Skandera.tex) · [Verification](../../featured%20papers/bell-skandera-balanced-complexes/README.md#verification)

The discussion after Question 9.4 in [the first version](https://arxiv.org/abs/2604.04550v1) mentions [Bell and Skandera’s Question 5.1](https://www.lehigh.edu/~mas906/papers/logc.pdf). The draft proposes that every real-rooted polynomial with positive integer coefficients and constant term one is the face polynomial of a balanced simplicial complex. Corollary 1.2 gives the corresponding result for the $\gamma$-vector of a real-rooted palindromic polynomial with nonnegative integer coefficients and constant term one.

## New findings

### M12 · The g-vector of a flag nested set complex is an f-vector

**Partial result** · [PDF](Nested_g_vectors.pdf) · [LaTeX](Nested_g_vectors.tex)

**Question 9.8 (9.5 in v1).** For a flag building set, the draft realizes the nested g-vector as the face vector of a simplicial complex. This covers the maximal building set. The complete case remains open in general.

### M14 · Joins of flag building sets and a comparison of nested and Chow polynomials

**Proof of Conjecture** · [PDF](Building_sets.pdf) · [LaTeX](Building_sets.tex)

**Question 9.3 in v1 (9.4 in v3).** Flag building sets are closed under nonempty joins. The draft gives counterexamples for joins of complete building sets and for meets in both classes.

Also filed under [Preprint 3](../../preprints/03-structural-properties-of-nested-set-complexes/).

### M42 · A sharp strengthening of Newton’s inequalities for balanced face vectors

**Sharp bound** · [PDF](Newton_FFK.pdf) · [LaTeX](Newton_FFK.tex) · [Verification code](FFK_check.py)

**How much of real-rootedness do we need?** The [featured manuscript](#featured-manuscript) starts with a real-rooted polynomial. Keeping only Newton’s inequalities loses information. Even strict ultra log-concavity permits $(1,8,19,15)$, whereas the Frankl–Füredi–Kalai inequalities allow at most 14 triangles on 19 edges in a three-colorable graph. For positive integer vectors starting with one, the draft gives the optimal uniform multiplier $3249/3100$ in the strict normalized log-concavity inequalities. With weak inequalities at this threshold, the only exceptions are $(1,8,25,38,31,u,1)$ for $9\le u\le 12$. Theorem 3 gives the asymptotically sharp correction to Maclaurin’s inequality at each fixed rank.

Run `python3 FFK_check.py` with Python 3.9 or later to reproduce the finite verification in Section 3. The script uses only the standard library.

### M43 · Sharp log-concavity constants for balanced and flag face vectors

**Sharp bound** · [PDF](LC_balanced_flag.pdf) · [LaTeX](LC_balanced_flag.tex) · [Verification code](LC_check.py)

**What changes if every clique must be a face?** Two examples on twelve vertices explain the difference. With 45 edges, a balanced two-dimensional complex has at most 54 triangles. With 33 edges, a flag complex can have no triangles or several, but never exactly one. The polynomial $1+12x+33x^2+x^3$ even has three distinct real roots.

The draft drops the binomial normalization of [M42](Newton_FFK.pdf) and asks for the least constant $C$ such that $a_i^2>C a_{i-1}a_{i+1}$ at every internal index forces a realization. As in M42, the entries are positive integers and $a_0=1$.

| Realization | Degree | Sharp $C$ | Exceptions if equality is allowed |
| --- | --- | --- | --- |
| Balanced | All | $4$ | None |
| Balanced | $d\ge 3$ | $135/44$ | $(1,12,45,55)$ |
| Flag, or simultaneously balanced and flag | All | $48/11$ | $(1,12,33,1)$ |

The balanced proof uses M42 to reduce the problem to degrees two and three. The flag proof constructs a properly $d$-colored graph, starting with the largest cliques and working down to the edges.

Run `python3 LC_check.py` to reproduce the checks for both theorems. Run `python3 LC_check.py 1 12 33 12 1 --edges` to construct the graph in Example 3. Both commands use only the Python 3.9+ standard library.

*Flags describe the claims in the AI-generated manuscripts. No claim of correctness is made.*

## Questions and progress

Public sources checked on 14 December 2026. [How to read the statuses](../../README.md#reading-the-results)

[Open questions and partial results (6)](#open-questions-and-partial-results) · [Public claims (1)](#public-claims) · [Resolved questions (9)](#resolved-questions)

### Open questions and partial results

#### Conjecture 1.3 (Charney–Davis) — Nonnegativity of the Charney–Davis quantity

**Open for general odd-dimensional flag simplicial spheres.**

#### Conjecture 1.4 (Gal, Conjecture 2.1.7) — γ-positivity

**Open for general flag simplicial spheres.**

#### Conjecture 1.5 (Nevo–Petersen) — Realizing the γ-vector as a face vector

**Open for general flag simplicial spheres.** The stronger requirement of a balanced realizing complex also remains open.

#### Question 9.2 in v2 (Question 9.3 in v3) — Extra hypotheses for γ-positivity

**Partial. Sufficiency of the Kähler package alone for the specified Koszul algebras remains open.** For the Chow rings of built matroids, Edward Xiong, Theorem 1.1 and Proposition 3.5, gives the implication from Koszulity. Version 4 of this paper, Theorem 1.6, gives a sufficient criterion for polarized Lefschetz modules using successive differentials. [arXiv:2612.08112v1](https://arxiv.org/abs/2612.08112v1) · [arXiv:2604.04550v4](https://arxiv.org/abs/2604.04550v4)

#### Question 9.3 in v1–v2 (Question 9.4 in v3) — Sublattices of flag and complete building sets

**Open in the public record checked.** Repository draft [M14](Building_sets.pdf) proposes counterexamples to closure under meets in both classes and to closure under joins in the complete case. It claims join closure for flag building sets. More general questions about the embeddings remain.

#### Question 9.5 in v1–v2 (v3 Question 9.7, v4 Question 9.8) — Is the g-vector of the nested set complex a face vector?

**Open in the public record checked.** Repository draft [M12](Nested_g_vectors.pdf) proposes an affirmative answer for flag building sets, including the maximal one. The complete case in general remains unresolved. The face-vector statement for the Chow polynomial in v4 Corollary 8.7 concerns a different g-vector.

[Back to questions](#questions-and-progress)

### Public claims

#### Discussion after v1 Question 9.4 (Bell–Skandera, Conjecture 4.1 and Question 5.1) — Face vectors of real-rooted integer polynomials

**Public proof claim for the ordinary case.** [First source found](https://itsdavis.com/solved-conjectures/results/bell-skandera/proof/) · Cinna Davis, 2026-12-12, Bell–Skandera conjecture, written proof.

[Proof file in the repository on 2026-12-12](https://github.com/1337isnot1337/solved-conjectures/blob/c9f447dff4917b018e1f9896022dec2c262e1362/results/bell-skandera/PROOF.md)

The claim concerns polynomials with nonnegative integer coefficients, constant term one and only real zeros. It does not impose a balanced coloring. The [featured draft](#featured-manuscript) proposes a proof for balanced complexes.

[Back to questions](#questions-and-progress)

### Resolved questions

#### Conjecture 1.1 — Real-rooted Chow polynomials for maximal building sets

**Disproved.** *First source found* · Gergely Bérczi, Basile Coron, Christopher Eur and Shiyue Li, 2026-10-12, [arXiv:2610.17135v1](https://arxiv.org/abs/2610.17135v1), Corollary D.

The counterexamples to log-concavity refute the Huh–Stevens and Ferroni–Schröter conjecture. The earlier Boolean example in v3 of this paper uses a nonmaximal building set.

#### Conjecture 1.2 (Aluffi–Chen–Marcolli) — Real-rootedness for braid matroids with minimal building sets

**Proved.** *First source found* · Gergely Bérczi and Young-Hoon Kiem, 2026-05-27, [arXiv:2605.29151v1](https://arxiv.org/abs/2605.29151v1), Theorem 1.1.

This is the Poincaré polynomial of the moduli space of stable pointed rational curves with the usual index shift.

#### Matroid analogues of Conjectures 1.3–1.5

**Proved under the stated building-set hypotheses.** [First source found](https://arxiv.org/abs/2604.04550v1) · Basile Coron, Luis Ferroni and Shiyue Li, 2026-04-06, this paper, v1, Theorems 1.6–1.8.

Complete and flag building sets have γ-positive Chow polynomials. Complete building sets give face vectors, with balanced realizations for maximal building sets. These are analogues of the sphere conjectures.

#### Section 9.1 (Dotsenko) — Koszulity for the maximal building set

**Proved.** [First source found](https://arxiv.org/abs/2111.00393v1) · Matthew Mastroeni and Jason McCullough, 2021-10-31, Chow rings of matroids are Koszul, main theorem.

#### Conjecture 9.1 in v1–v2 (v3 Conjectures 9.1 and 9.2) — Koszulity for complete or flag building sets

**Disproved for both classes.** [First source found](https://arxiv.org/abs/2604.04550v4) · Coron, Ferroni and Li, 2026-12-08, this paper, v4, Example 9.4.

A single building set on U(5,6) is both complete and flag. Its Chow ring is quadratic but fails Koszulity over every field. This also answers the existence part of Mastroeni–McCullough Question 6.5 affirmatively. Their request for a general combinatorial characterization remains open. [arXiv:2111.00393v3](https://arxiv.org/abs/2111.00393v3)

#### Section 9.1 (Mastroeni–McCullough, Question 6.7) — Quadratic Gröbner bases after a linear change of coordinates

**Disproved in characteristic different from two.** [First source found](https://arxiv.org/abs/2604.04550v4) · Coron, Ferroni and Li, 2026-12-08, this paper, v4, Theorems 1.20 and 9.5.

The maximal building set on U(5,10) gives a counterexample in every choice of degree-one coordinates. The theorem leaves the characteristic-two case open.

#### Question 9.2 in v1 — γ-positivity for standard graded Koszul Artinian Gorenstein rings

**Disproved before the question was posed.** *First source found* · Alessio D’Alì and Lorenzo Venturello, 2021-06-09, [arXiv:2106.05051v1](https://arxiv.org/abs/2106.05051v1), Example 7.5 and Artinian reduction.

The octahedron example has h-vector (1,14,24,14,1), hence γ₂ = −2. The revised question adds hypotheses.

#### Question 9.4 in v1–v2 — Real-rootedness for complete and flag building sets

**Disproved for both classes.** [First source found](https://arxiv.org/abs/2604.04550v3) · Coron, Ferroni and Li, 2026-07-10, this paper, v3, Example 9.5 and Theorem 9.6.

The Boolean example is both complete and flag. This also refutes Conjecture 6.1 of Structural properties of nested set complexes. In v4 these results appear as Example 9.6 and Theorem 9.7.

#### Question 9.6 in v1–v2 (v3 Question 9.8) — Is the Chow γ-vector of a flag built matroid the face vector of a flag complex?

**Disproved.** [First source found](https://ideosphere.ai/papers/matroid-chow) · Machina Mathematica, released by Korea Superintelligence Labs, 2026, Flag γ-vectors that are not f-vectors, total nonnegativity for Bose–Burton geometries, and Chow polynomials of projective deletions.

Coron, Ferroni and Li reproduce the conclusion in v4, Remark 5.6. For a flag building set on U(7,8), the vector (1,5,2,1) requires a triangle with only two edges, impossible for any simplicial complex. [arXiv:2604.04550v4](https://arxiv.org/abs/2604.04550v4)

[Back to questions](#questions-and-progress)
