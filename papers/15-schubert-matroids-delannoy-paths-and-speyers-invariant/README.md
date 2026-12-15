[All manuscripts](../../README.md) / Paper 15

# Schubert matroids, Delannoy paths, and Speyer’s invariant

[arXiv:2311.01397](https://arxiv.org/abs/2311.01397) · [First version](https://arxiv.org/abs/2311.01397v1)

[Featured manuscript](#featured-manuscript) · [New findings](#new-findings) · [Questions and progress](#questions-and-progress)

## Featured manuscript

**Nonnegativity of Speyer’s polynomial via weighted simplicial cochains**

**Proof of Conjecture** · [PDF](../../featured%20papers/nonnegativity-speyer-g-polynomial/Speyer_cochains.pdf) · [LaTeX](../../featured%20papers/nonnegativity-speyer-g-polynomial/Speyer_cochains.tex)

**Conjecture 1.3.** The draft proposes a proof of coefficientwise nonnegativity for all matroids. Section 7.1 uses Ferroni’s activity formula to count the coefficients of $(1+g_M(t))/(1+t)$ for Schubert matroids. The Fano example distinguishes this result from the shifted positivity asked for in Conjecture 4.6. See also [Paper 10](../../papers/10-valuative-invariants-for-large-classes-of-matroids/).

## New findings

### M38 · A combinatorial characterization of matroids admitting series-parallel subdivisions

**Proof of Conjecture** · [PDF](qsp_subdivisions.pdf) · [LaTeX](qsp_subdivisions.tex) · [Verification code](qsp.py)

**Characterization question in [§4, p. 15](https://escholarship.org/content/qt4n0207rm/qt4n0207rm.pdf?v=lg#page=16).** The draft answers the question raised immediately before Conjecture 4.6. For connected $M$ on at least two elements, the subdivisions into quasi series-parallel matroids correspond bijectively to cliques of size $\beta(M)$ in a graph defined by basis exchange. The second criterion reconstructs each subdivision from a choice of one of three splits on each octahedral face. Both criteria include nonregular subdivisions. Corollary 3.4 recovers Speyer’s $g$-polynomial from the resulting families of bases.

Run `python qsp.py` with Python 3.9 or later to check the examples, including the 15 maximal cells for the Vámos matroid and the 10 maximal cells for a matroid that is not base-orderable.

*Flags describe the claims in the AI-generated manuscripts. No claim of correctness is made.*

## Questions and progress

Public sources checked on 14 December 2026. [How to read the statuses](../../README.md#reading-the-results)

[Open questions and partial results (3)](#open-questions-and-partial-results) · [Public claims (2)](#public-claims) · [Resolved questions (3)](#resolved-questions)

### Open questions and partial results

#### Remark 3.7 — What further information about g is encoded by the Tutte polynomial?

**Open in general.** The source recovers the first nonzero degree and evaluation at −1 via factorization and connected components. Its question concerns additional recoverable data.

#### Conjecture 4.6 — Shifted positivity under series-parallel subdivisions

**Open.** For connected M with an admissible subdivision, the shift is applied to $g_M(t)/t$. The Schubert case is proved in this paper, Corollary 4.4. The Fano example after the corollary shows why one cannot simply drop the subdivision hypothesis. [arXiv:2311.01397v1](https://arxiv.org/abs/2311.01397v1)

#### Around Conjecture 4.6 — Characterization and a positroid analogue of admissible paths

**Open in the public sources reviewed.** [M38, Theorems 1.1–1.3](qsp_subdivisions.pdf) proposes two combinatorial characterizations. The positroid analogue of admissible Delannoy paths and the shifted positivity assertion of Conjecture 4.6 remain separate questions.

### Public claims

#### Conjecture 1.1 — Speyer’s tropical f-vector bounds and simultaneous equality

**Public claim.** [First source found](https://arxiv.org/abs/2412.11759v1) · Andrew Berget and Alex Fink, 2024-12-16, The external activity complex of a pair of matroids, Theorem E. The original deduction of the full bounds has a gap.

The deduction used Fink–Shaw–Speyer’s Theorem 1.5. Their revised version adds a hypothesis after a sign error. The earlier unconditional claim cannot serve as a proof on that basis. [arXiv:2411.19521v2](https://arxiv.org/abs/2411.19521v2)

#### Conjecture 1.3 — Nonnegativity of every coefficient of Speyer’s g-polynomial

**Public claim.** [First source found](https://arxiv.org/abs/2412.11759) · The same 2024 argument in Berget–Fink, §1.4, claimed this via the now restricted Fink–Shaw–Speyer reduction. The omega coefficient alone does not establish the assertion.

Conjecture 1.3 concerns the coefficients of $g_M(t)$. Conjecture 4.6 concerns a shifted polynomial.

### Resolved questions

#### Definition 1.2 — Speyer’s uniqueness question for the g-polynomial

**Proved.** *First source found stating uniqueness explicitly* · Ferroni and Schröter, 2022-09-08, [arXiv:2208.04893v2](https://arxiv.org/abs/2208.04893v2), Theorem 13.8.

See also Theorem 9.15 and Appendix A of v4 for the conditions concerning loops and coloops and the spanning argument. [arXiv:2208.04893v4](https://arxiv.org/abs/2208.04893v4)

#### After Definition 1.2 — López de Medrano–Rincón–Shaw, Conjecture 1 on a Chow formula for g

**Proved with a sign correction.** [First source found](https://arxiv.org/abs/2103.08021v1) · Andrew Berget, Christopher Eur, Hunter Spink and Dennis Tseng, 2021-03-14, Tautological classes of matroids, v1 Theorem 10.11 (later Theorem 10.12).

The formula for loopless, coloopless matroids includes a global sign determined by the number of connected components.

#### After Conjecture 4.6 — Subdivisions for positroids, transversal matroids and their duals

**Answered for these classes.** [First source found](https://arxiv.org/abs/1305.6329) · Alex Fink and Felipe Rincón, 2013, Stiefel tropical linear spaces, for the construction in the transversal case. Duality gives the cotransversal case.

[First source found for positroids](https://arxiv.org/abs/2003.10231) · David Speyer and Lauren K. Williams, 2020-03-19, The positive Dressian equals the positive tropical Grassmannian, Theorem 6.6 on finest regular positroidal subdivisions.

Ferroni, Morales and Panova explicitly record the consequences for these classes and for gammoids in §4.4. [arXiv:2605.22673](https://arxiv.org/abs/2605.22673)
