[All manuscripts](../../README.md) / Preprint 1

# Chow functions for partially ordered sets

[arXiv:2411.04070](https://arxiv.org/abs/2411.04070) · [First version](https://arxiv.org/abs/2411.04070v1) · [Version reviewed (v3)](https://arxiv.org/abs/2411.04070v3)

[New findings](#new-findings) · [Questions and progress](#questions-and-progress)

## Featured manuscript

**Nonnegativity of the complete $cd$-index**

**Proof of Conjecture** · [PDF](../../featured%20papers/nonnegativity-complete-cd-index-bruhat-intervals/cd_index.pdf) · [LaTeX](../../featured%20papers/nonnegativity-complete-cd-index-bruhat-intervals/cd_index.tex)

**Conjecture 6.13.** The draft proposes a proof of Billera and Brenti’s conjecture and deduces γ-positivity for the $R$-Chow polynomials of Bruhat intervals.

## New findings

### M13 · Unimodality of augmented Chow functions and a central dip in the Z-polynomial

**Counterexample to conjecture** · [PDF](KLS_unimodality.pdf) · [LaTeX](KLS_unimodality.tex)

**Remark 3.18.** The draft gives a Z-polynomial with a central dip despite nonnegative Kazhdan–Lusztig–Stanley functions. It also gives a sufficient condition for unimodality of augmented Chow functions.

### M39 · Words and reciprocals of Chow polynomials

**Proof of Conjecture** · [PDF](Chow_reciprocals.pdf) · [LaTeX](Chow_reciprocals.tex)

**Reciprocal positivity.** For a finite graded bounded poset $P$, the draft interprets the coefficients of $1/H_P(-x)$ as counts of words on the $N$ elements of rank at least two. A bijection shows that $(1-x)^N/H_P(-x)$ counts reduced words. The proof starts from the chain formula in Theorem 4.1 of the preprint.

### M40 · Face vectors and Chow polynomials of posets

**Proof of Conjecture** · [PDF](Chow_gamma.pdf) · [LaTeX](Chow_gamma.tex)

**Face vectors.** The draft uses Theorem 4.25 of the preprint to realize the $\gamma$-vector of the Chow polynomial of every Cohen–Macaulay poset as an $f$-vector. The complex is balanced when the last possible $\gamma$-coefficient is nonzero. A rank-seven example shows that a nonnegative flag $h$-vector alone does not suffice. Section 4 gives $R$-labelled counterexamples with strictly positive flag $h$-vectors in every rank at least 23.

### M41 · Koszul duality and the reciprocal of a Chow polynomial

**Partial result** · [PDF](Chow_Koszul.pdf) · [LaTeX](Chow_Koszul.tex)

**Section 4.6.** The draft constructs an algebra with Hilbert series $1/H_P(-t)$ for every finite graded bounded poset and characterizes its Koszulness by the homology of rank selections. For upper semimodular lattices it gives a Koszul filtration and standard words for the Chow dual. These words agree with the counts in [M39](Chow_reciprocals.pdf) even after fixing the first letter.

*Flags describe the claims in the AI-generated manuscripts. No claim of correctness is made.*

## Questions and progress

Public sources checked on 14 December 2026. [How to read the statuses](../../README.md#reading-the-results)

[Open questions and partial results (6)](#open-questions-and-partial-results) · [Public claims (1)](#public-claims) · [Resolved questions (9)](#resolved-questions)

### Open questions and partial results

#### Remark 3.18 — Weakening the hypotheses of Theorem 3.17(ii)

**Open in the public record checked.** Repository draft [M13](KLS_unimodality.pdf) proposes an example with nonnegative left and right KLS functions but nonunimodal Z. It also gives separate conditions for unimodality of the augmented functions.

#### Remark 4.15 and Question 4.16 — Right augmented Chow modules

**Open in the intended natural or geometric sense.** The nonnegative coefficients already give a graded vector space, even a module over the ground field. A natural action explaining the two numerical decompositions and the suggested Kähler package is the substantive question. The non-log-concavity in Faustini and Nepal, Theorem 5.2, does not rule out hard Lefschetz. [arXiv:2611.37780](https://arxiv.org/abs/2611.37780)

#### Section 4.6 — A Chow ring for a general poset

**Partial.** *First source found for abstract existence* · Adam Schweitzer and Lorenzo Vecchi, 2026-01-02, [arXiv:2601.00782v1](https://arxiv.org/abs/2601.00782v1), Theorem 1.1 and Corollary 1.2.

The first version gives a Gorenstein algebra with strong Lefschetz. Version 2, Corollary 1.2, gives the Kähler package. A natural construction extending the matroid Chow ring remains open. This concerns the ordinary characteristic Chow polynomial, separately from Question 4.16. [arXiv:2601.00782v2](https://arxiv.org/abs/2601.00782v2)

Repository draft [M41](Chow_Koszul.pdf) gives commutative Koszul realizations of $H_P(t)$ for Cohen–Macaulay posets and for all posets of rank five. Its separate construction for upper semimodular lattices recovers the matroid Chow ring on geometric lattices. The unrestricted extension remains open.

#### Question 5.10 — Realization as the h-vector of a simplicial polytope

**Open in general.** The toric h interpretation for a convex polytope does not supply a simplicial realization. The question is separate from the real-rootedness prediction that follows it.

#### Conjectures 1.11 and 6.13 — γ-positivity of Coxeter Chow polynomials

**Open in the public record checked.** The featured repository manuscript on the complete cd-index proposes a proof of Billera and Brenti’s nonnegativity conjecture and deduces this assertion via Corollary 6.11. Its proof has not been independently certified.

#### Conjectures 1.12 and 6.14 — Real-rootedness of Coxeter Chow polynomials

**Open in general.** The proposed complete cd-index argument would give γ-positivity, which alone does not force real roots.

[Back to questions](#questions-and-progress)

### Public claims

#### Conjecture 6.15 and Theorem 6.16 — Combinatorial invariance for Bruhat intervals

**Public proof claims.** [First source found](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf) · OpenAI, Combinatorial invariance of Kazhdan–Lusztig polynomials, Theorem 1.1. The manuscript is dated 2026-09-24 and the first repository commit containing it is dated 2026-10-06.

Theorem 6.16 transfers the assertion to Coxeter Chow polynomials. A later direct proof for the Chow, R and Kazhdan–Lusztig polynomials appears in Yibo Gao, Tao Gui, Shixuan Zeng and Shanwei Zhang, 2026-12-07, Corollary 1.5. [arXiv:2612.10756v1](https://arxiv.org/abs/2612.10756v1)

[Back to questions](#questions-and-progress)

### Resolved questions

#### Conjecture 1.5 and Conjecture 4.26 in v1–v2 — Real-rootedness of the characteristic Chow polynomial for Cohen–Macaulay posets

**Disproved.** [First source found](https://arxiv.org/abs/2411.04070v3) · Luis Ferroni, Jacob Matherne and Lorenzo Vecchi, 2026-05-05, this paper, v3, Remark 4.26 and Figure 4.

The example is a distributive lattice. It also excludes EL-shellability as a sufficient condition.

#### Conjecture 1.5 in v3 — Real-rootedness for geometric lattices

**Disproved.** *First source found* · Gergely Bérczi, Basile Coron, Christopher Eur and Shiyue Li, 2026-10-12, [arXiv:2610.17135v1](https://arxiv.org/abs/2610.17135v1), Corollary D.

The matroid Chow polynomial can fail log-concavity. This addresses the narrower replacement for the original Conjecture 1.5.

#### Remark 4.29 (v1 Remark 4.31) — Does Cohen–Macaulayness force γ-positivity of F and Z?

**Disproved.** [First source found](https://arxiv.org/abs/2411.04070v1) · Ferroni, Matherne and Vecchi, 2024-11-06, this paper, v1, Remark 4.31.

The rank sizes 1, 4, 8, 1, 1 with all adjacent-level comparabilities give a negative middle coefficient in both polynomials.

#### Question 5.5 — Nonnegativity of the Eulerian Chow polynomial

**Disproved.** *First source found* · Tommaso Faustini, Luis Ferroni and Ludovico Piazza, 2026-09-18, [arXiv:2609.22078v1](https://arxiv.org/abs/2609.22078v1), Theorem 7.1 and Example 7.2.

The Eulerian example has negative coefficients in both the ordinary and right augmented polynomials.

#### Conjecture 1.8 — Real-rootedness for Gorenstein\* posets

**Disproved.** *First source found* · Faustini, Ferroni and Piazza, 2026-09-18, [arXiv:2609.22078v1](https://arxiv.org/abs/2609.22078v1), Theorem 7.3.

The rank-nine example does not settle the convex-polytope version by itself.

#### Conjecture 1.8 and Question 5.8 (Brenti–Welker) — Real-rootedness for face posets of convex polytopes

**Disproved.** *First source found* · Faustini, Ferroni and Piazza, 2026-11-26, [arXiv:2609.22078v3](https://arxiv.org/abs/2609.22078v3), Theorem 7.4.

The convex 140-polytope violates log-concavity. This example was added after the first two versions.

#### Question 5.9 — Interpretation of the augmented Eulerian Chow coefficients

**Answered via toric h-polynomials.** *First source found* · Faustini, Ferroni and Piazza, 2026-09-18, [arXiv:2609.22078v1](https://arxiv.org/abs/2609.22078v1), Theorem 5.2.

The right polynomial is the toric h-polynomial of the stellahedral transform. Duality handles the left polynomial. Example 7.2 precludes an unsigned enumeration for every Eulerian poset.

#### Discussion after Question 5.10 (Brenti, Problem 2.9) — Palindromic real-rooted polynomials as simplicial h-vectors

**Proved.** *First source found* · Peter L. Guo and Mingyang Kang, 2026-09-01, [arXiv:2609.00781v1](https://arxiv.org/abs/2609.00781v1), Theorem 1.1.

This proves the realization under the extra real-rootedness condition, which can fail for the polynomials in Question 5.10.

#### Prediction after Question 5.10 — Real-rootedness of the augmented Eulerian Chow polynomials of polytopes

**Disproved.** *First source found* · Faustini, Ferroni and Piazza, 2026-11-26, [arXiv:2609.22078v3](https://arxiv.org/abs/2609.22078v3), Theorem 7.4.

The right polynomial can fail log-concavity. Passing to the polar gives the left-hand failure.

[Back to questions](#questions-and-progress)
