[All manuscripts](../../README.md) / Paper 6

# Ehrhart polynomials of rank two matroids

[arXiv:2106.08183](https://arxiv.org/abs/2106.08183) · [First version](https://arxiv.org/abs/2106.08183v1) · [Version reviewed (v3)](https://arxiv.org/abs/2106.08183v3)

[New findings](#new-findings) · [Questions and progress](#questions-and-progress)

## New findings

### M31 · Real zeros of rank-two matroid $h^*$-polynomials with small parallel classes

**Proof of Conjecture** · [PDF](rank_bound.pdf) · [LaTeX](rank_bound.tex)

**Section 6.1, inequality (15).** The proposed bound $n\ge 32(a+1)$ proves inequality (15) for each fixed parallel class size $a$. It allows the largest class to grow linearly with the size of the ground set.

*Flags describe the claims in the AI-generated manuscripts. No claim of correctness is made.*

## Questions and progress

Public sources checked on 14 December 2026. [How to read the statuses](../../README.md#reading-the-results)

[Open questions and partial results (2)](#open-questions-and-partial-results) · [Public claims (1)](#public-claims) · [Resolved questions (6)](#resolved-questions)

### Open questions and partial results

#### Introduction — Unimodality of h\*-vectors in rank two

**Proved in rank two and corank two, open in general.** *First source found for both cases* · Houshan Fu, 2026-09-29, [arXiv:2609.37439v1](https://arxiv.org/abs/2609.37439v1), Theorem 1.2.

The proof gives ultra log-concavity even for the non-real-rooted examples.

#### Section 6.1, inequality (15) — Eventual bound at each fixed parallel-class size

**Open in the public record checked.** The examples with growing parallel classes do not settle this fixed-parameter question. [M31](rank_bound.pdf) proposes the sufficient bound n ≥ 32(a + 1).

### Public claims

#### Conjecture 6.3 (introduced in v2) — Ehrhart positivity for positroids

**Public proof claims.** *First source found* · Luis Ferroni (contributor), 2026-11-19, Ehrhart positivity for polypositroids, Theorem 1.1 and Corollary 1.2. [Hexagon 2611.00653v1](https://hexagonmath.org/2611.00653v1) · [Hexagon 2611.00653v1 (PDF)](https://hexagonmath.org/pdf/2611.00653v1)

Yao Li and Sihong Shao posted Polypositroids are Ehrhart positive on 2026-11-26, Theorem 1.1. Their arXiv comments report obtaining their result on 2026-10-13, before the Hexagon posting. The public posting and the reported discovery have different dates. [arXiv:2611.36392v1](https://arxiv.org/abs/2611.36392v1) · [arXiv:2611.36392v2](https://arxiv.org/abs/2611.36392v2)

### Resolved questions

#### Theorem 1.2 — Rank-two cases of the Ehrhart positivity and coefficient bounds conjectures

**Proved in rank two.** [First source found](https://arxiv.org/abs/2106.08183v1) · Luis Ferroni, Katharina Jochemko and Benjamin Schröter, 2021-06-15, Ehrhart polynomials of rank two matroids, Theorem 1.2.

This settles Ehrhart positivity for rank-two matroids and both coefficient bounds for connected rank-two matroids. The all-ranks lower bound fails by Ferroni's Theorem 2.9 in [arXiv:2105.04465v1](https://arxiv.org/abs/2105.04465v1). The upper bound fails by Theorem A.1 of the Hexagon manuscript on polypositroids. [Hexagon 2611.00653v1 (PDF)](https://hexagonmath.org/pdf/2611.00653v1)

#### Theorem 1.3 — Real-rootedness for rank-two sparse paving matroids

**Proved for this class.** [First source found](https://arxiv.org/abs/2106.08183v2) · Ferroni, Jochemko and Schröter, 2021-11-01, Theorem 1.3 in v2.

This includes the second hypersimplex.

#### Section 6.1 — Can the result extend to every rank-two matroid?

**Disproved.** [First source found](https://arxiv.org/abs/2609.37439v1) · Houshan Fu, 2026-09-29, Real-rootedness and ultra log-concavity of rank-two matroid Ehrhart h\*-polynomials, Theorem 1.1(2)–(3).

The three parallel classes of sizes 4, 561 and 600 give a counterexample. An infinite family follows.

#### Closing question — Does Ehrhart positivity hold for all real-representable matroids?

**Disproved.** [First source found](https://arxiv.org/abs/2610.03122v1) · Yao Li and Sihong Shao, 2026-10-02, Series-parallel extensions and Ehrhart positivity, Proposition 7.1.

Their rank-45 transversal matroid has a negative quadratic coefficient. Transversal matroids admit representations over the reals by using generic entries on the prescribed support.

#### Introduction — Heron–Rota–Welsh conjecture

**Proved.** [First source found for arbitrary matroids](https://arxiv.org/abs/1511.02888v1) · Karim Adiprasito, June Huh and Eric Katz, 2015-11-09, Hodge Theory for Combinatorial Geometries, Theorem 9.9(2) in v1.

The absolute coefficients of the matroid characteristic polynomial are log-concave.

#### Introduction — Strongest form of Mason's conjecture

**Proved.** *First sources found* · Two proofs were posted on 2018-11-05.

Nima Anari, Kuikui Liu, Shayan Oveis Gharan and Cynthia Vinzant, Log-Concave Polynomials III, Theorem 1.2. [arXiv:1811.01600v1](https://arxiv.org/abs/1811.01600v1)

Petter Brändén and June Huh, Hodge–Riemann relations for Potts model partition functions, Corollary 7. [arXiv:1811.01696v1](https://arxiv.org/abs/1811.01696v1)

These results concern independent-set counts, unlike the h\*-vector questions.
