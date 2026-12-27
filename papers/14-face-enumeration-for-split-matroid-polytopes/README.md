[All manuscripts](../../README.md) / Paper 14

# Face enumeration for split matroid polytopes

[arXiv:2310.05487](https://arxiv.org/abs/2310.05487) · [First version](https://arxiv.org/abs/2310.05487v1) · [Version reviewed (v2)](https://arxiv.org/abs/2310.05487v2)

[New findings](#new-findings) · [Questions and progress](#questions-and-progress)

## New findings

### M22 · Faces of independence polytopes of split matroids

**Proof of Conjecture** · [PDF](split_independence.pdf) · [LaTeX](split_independence.tex)

**Problems 3.1, 3.3 and Question 3.2.** The draft gives a face formula for independence polytopes of split matroids. Its tests for simultaneous cuts use full incidence data.

### M47 · Nonunimodal face vectors of matroid base polytopes

**Counterexample to conjecture** · [PDF](Matroid_faces.pdf) · [LaTeX](Matroid_faces.tex) · [Verification code](check_faces.py)

**Question 3.4.** The draft gives a rationally representable sparse paving matroid of rank 23 on 46 elements with $f_{17}>f_{18}<f_{19}$. It also gives sharp size and rank thresholds for both failures within sparse paving matroids, and constructs highly connected rational matroids whose base-polytope face vectors have arbitrarily many strict local maxima.

Run `python3 check_faces.py` to verify the four examples and the lower-bound certificates. Use `python3 check_faces.py --examples` for the examples alone. Both commands use only the Python standard library.

*Flags describe the claims in the AI-generated manuscripts. No claim of correctness is made.*

## Questions and progress

Public sources checked on 14 December 2026. [How to read the statuses](../../README.md#reading-the-results)

[Open questions and partial results (7)](#open-questions-and-partial-results) · [Public claims (1)](#public-claims) · [Resolved questions (3)](#resolved-questions)

### Open questions and partial results

#### Problem 3.1 — Faces of the independence polytope of a connected split matroid

**Open in the public record checked.** Draft [M22](split_independence.pdf) proposes a sum over tight flats and a split-matroid specialization in terms of cyclic-flat sizes and ranks.

#### Question 3.2 — Cuts and the data needed to recover an arbitrary matroid f-vector

**Open in general.** [M22](split_independence.pdf) proposes an exact test using incidence data for simultaneous cuts. It leaves open how far these data can be compressed.

#### Problem 3.3 — Supporting split hyperplanes of 0/1-polytopes

**Open in the public record checked.** [M22](split_independence.pdf) gives a proposed reconstruction from oriented supporting splits and a finite algorithm. Its cost can be exponential.

#### Discussion preceding Question 3.4 — Stanley’s pure O-sequence conjecture

**Open in general.** This concerns the h-vector of the independence complex. A recent public claim covers rank five. [Hexagon 2612.01255v1 (PDF)](https://hexagonmath.org/pdf/2612.01255v1)

#### Question 3.4 — Unimodality and log-concavity of matroid base-polytope f-vectors

**Open in the public record checked on 14 December 2026.** [M47](Matroid_faces.pdf) gives a proposed counterexample to both unimodality and log-concavity. The first page also gives a counting argument that avoids the computer checks.

#### Conjecture 3.6 — Extension complexity of the specified sparse paving family

**Open.** The nonconstructive lower bound of Rothvoß does not identify this particular lexicographically selected family. Proposition 3.7 proves exponential growth of its facet count, which alone yields only a linear lower bound on extension complexity.

#### After Conjecture 3.6 — Determine the extremal matroid $S_n$, in particular $S_{20}$

**Open in the public record checked.** The associated constant-weight code has length n, weight floor(n/2) and minimum distance four. The question also specifies a tie-breaking rule among maximum codes.

[Back to questions](#questions-and-progress)

### Public claims

#### Problem 3.5 — Can a fixed initial segment determine the entire f-vector?

**Public claim of a negative answer.** *First source found* · Ali Romman, 2026, FerroniFacePrefix, pull request 30 and claim IIS-C-1733. [Pull request #30](https://github.com/aliromman/math/pull/30) · [Claim 1733](https://isitsolved.com/claims/1733)

The construction gives connected rank-two examples with the same initial face counts but different facet counts for every prescribed prefix length. The Lean proof was not independently checked here.

[Back to questions](#questions-and-progress)

### Resolved questions

#### Remark 2.13 — The cd-index in rank two with three parallel classes

**Answered.** *First source found* · Tommaso Faustini and Alejandro Vargas, 2025-12-04, [arXiv:2512.05250v1](https://arxiv.org/abs/2512.05250v1), Theorem 4.2 and Remark 4.10.

The connected split recursion covers precisely the missing case in Kim’s rank-two calculation.

#### Discussion preceding Question 3.4 — Top-heaviness of the Whitney numbers

**Proved.** [First source found](https://arxiv.org/abs/2010.06088) · Tom Braden, June Huh, Jacob Matherne, Nicholas Proudfoot and Botong Wang, 2020-10-13, Singular Hodge theory for combinatorial geometries, Theorem 1.1.

The theorem compares counts of flats in complementary ranks.

#### Discussion preceding Question 3.4 — Unimodality of the Whitney numbers

**Disproved.** [First source found](https://arxiv.org/abs/2607.22515v1) · Alexander Divoux, Chayim Lowen and Shouda Wang, 2026-07-24, Matroid flat counts are not unimodal, Theorem 1.2.

This concerns the lattice of flats. The face numbers in Question 3.4 are different.

[Back to questions](#questions-and-progress)
