[All manuscripts](../../README.md) / Paper 5

# Matroids are not Ehrhart positive

[arXiv:2105.04465](https://arxiv.org/abs/2105.04465) · [First version](https://arxiv.org/abs/2105.04465v1) · [Version reviewed (v3)](https://arxiv.org/abs/2105.04465v3)

[New findings](#new-findings) · [Questions and progress](#questions-and-progress)

## New findings

### M48 · The first negative Ehrhart coefficient of a graphic matroid

**Counterexample to conjecture** · [PDF](Graphic_Ehrhart.pdf) · [LaTeX](Graphic_Ehrhart.tex) · [Verification code](Graphic_checks.py)

**Ehrhart positivity for graphic matroids.** Replace every vertex of an $n$-cycle by an independent pair and every edge by a complete bipartite graph between the corresponding pairs. The draft proves that the cubic Ehrhart coefficient of the spanning tree polytope is asymptotic to $-2^n/(8n^4)$ and is less than $-10^{21}$ for $n=100$. It also proves that the quadratic coefficient is strictly positive for every graphic matroid base polytope of dimension at least two.

Run `python3 Graphic_checks.py` to check the finite bound and test the identities on small examples. The script uses only the Python standard library. The proof of the counterexample does not depend on these tests.

### M49 · Negative Ehrhart coefficients of self-dual fundamental transversal matroids

**Counterexample to conjecture** · [PDF](bitransversal.pdf) · [LaTeX](bitransversal.tex) · [Polynomial calculation](check_bitransversal.py) · [Direct count](direct_count.py)

**Ehrhart positivity for bitransversal matroids.** Take a direct sum of $m$ rank-three whirls, freely coextend it by one element and then freely extend it by another. The result is a 3-connected self-dual fundamental transversal matroid whose quadratic Ehrhart coefficient is asymptotic to $-(2/9)^4 2^m/m^4$. At $m=45$ this coefficient lies between $-5908$ and $-5907$. Replacing the six-cycle blocks by 21 copies of $K_{5,5}$ minus a perfect matching gives a rank-106 example on 212 elements with quadratic coefficient between $-4020.953448$ and $-4020.953447$.

Run `python3 check_bitransversal.py` for the table and both counterexamples. For an independent check by lattice-point enumeration and interpolation, run `python3 direct_count.py 45 3` and `python3 direct_count.py 21 5`. Both scripts use only the Python standard library.

*Flags describe the claims in the AI-generated manuscripts. No claim of correctness is made.*

## Questions and progress

Public sources checked on 14 December 2026. [How to read the statuses](../../README.md#reading-the-results)

[Open questions and partial results (3)](#open-questions-and-partial-results) · [Resolved questions (4)](#resolved-questions)

### Open questions and partial results

#### Remark 8.3 — Can the sparse paving construction work on 18 elements?

**Open in the public record checked.** The text gives a sufficient condition involving 4,240 nine-subsets of an 18-element set at pairwise distance at least four. It does not assert such a code exists. The argument for smaller sizes applies to sparse paving matroids.

#### Remark 8.5 — Unimodality of matroid h\*-vectors

**Open in general.** Fu's Theorem 1.2 proves ultra log-concavity for rank two and corank two. [arXiv:2609.37439v1](https://arxiv.org/abs/2609.37439v1)

#### Remark 2.9 — Do sparse paving matroids predominate?

**Open.** The logarithmic asymptotic does not answer the question about the proportion of matroids that are sparse paving.

### Resolved questions

#### Conjectures 1.1 and 1.2 — Ehrhart positivity for matroid base polytopes and integral generalized permutohedra

**Disproved.** [First source found](https://arxiv.org/abs/2105.04465v1) · Luis Ferroni, 2021-05-10, Matroids are not Ehrhart positive, Theorem 2.9 in v1 (Theorem 5.3 in v3).

One sparse paving matroid of rank nine on 20 elements disproves both the De Loera–Haws–Köppe and Castillo–Liu conjectures. Its negative quadratic and cubic coefficients also refute the minimal-matroid lower bound.

#### Section 7 — Does Ehrhart positivity hold for every rank-two matroid?

**Proved.** [First source found](https://arxiv.org/abs/2106.08183v1) · Luis Ferroni, Katharina Jochemko and Benjamin Schröter, 2021-06-15, Ehrhart polynomials of rank two matroids, Theorem 1.2.

The original paper's second version had already dealt with sparse paving matroids in rank two.

#### Section 8 — Is there an example with fewer than 20 elements?

**Answered affirmatively.** *First source found* · Luis Ferroni, 2021-05-17, [arXiv:2105.04465v2](https://arxiv.org/abs/2105.04465v2), Theorem 1.6 and the opening of Section 8.

A constant-weight code gives a rank-nine example on 19 elements with 6,726 circuit-hyperplanes.

#### Remark 8.5 — Real-rootedness of matroid h\*-polynomials

**Disproved.** [First source found](https://arxiv.org/abs/2609.37439v1) · Houshan Fu, 2026-09-29, Real-rootedness and ultra log-concavity of rank-two matroid Ehrhart h\*-polynomials, Theorem 1.1(2)–(3).

The counterexamples do not disprove real-rootedness within the sparse paving class.
