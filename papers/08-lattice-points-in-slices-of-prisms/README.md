[All manuscripts](../../README.md) / Paper 8

# Lattice points in slices of prisms

[arXiv:2202.11808](https://arxiv.org/abs/2202.11808) · [First version](https://arxiv.org/abs/2202.11808v1) · [Version reviewed (v2)](https://arxiv.org/abs/2202.11808v2)

[New findings](#new-findings) · [Questions and progress](#questions-and-progress)

## New findings

### M20 · Flag descents with unequal color bounds and the volumes of prism slices

**Corrigendum** · [PDF](flag_descents.pdf) · [LaTeX](flag_descents.tex)

**Corollaries 1.6 and 6.2.** For bounds $(2,1)$, the flag-descent polynomial is $1+3t$, while the proposed convolution gives $(1+t)^2$. A corrected statistic yields a bijection for arbitrary ordered bounds.

### M32 · Interlacing under coordinate splitting for prism slices at height two

**Partial result** · [PDF](second_slice.pdf) · [LaTeX](second_slice.tex)

**Conjecture 5.12.** The draft proves real-rootedness and weak interlacing under coordinate splitting for slices within two units of either end. The other heights remain open in general.

*Flags describe the claims in the AI-generated manuscripts. No claim of correctness is made.*

## Questions and progress

Public sources checked on 14 December 2026. [How to read the statuses](../../README.md#reading-the-results)

[Open questions and partial results (2)](#open-questions-and-partial-results) · [Public claims (1)](#public-claims) · [Resolved questions (1)](#resolved-questions)

### Open questions and partial results

#### Conjecture 5.12 — Real-rootedness of prism slices and interlacing under splitting

**Open in general.** The first version states the joint assertion for a capacity that can be split. The revision states real-rootedness separately for all nonempty slices. Draft [M32](second_slice.pdf) proposes both assertions for heights within two units of either endpoint. The general conjecture includes all hypersimplices.

#### After Corollary 6.2 — A direct proof of the flag-descent convolution

**Partial.** [First source found](https://arxiv.org/abs/1405.5475v1) · Guo-Niu Han and Matthieu Josuat-Vergès, 2014-05-21, Flag statistics from the Ehrhart series of multi-hypersimplices, §5, Proposition 5.2 in arXiv v1 (Proposition 20 in print).

Their bijection applies to equal bounds. No public resolution for arbitrary ordered bounds was located. Draft [M20](flag_descents.pdf) gives (2,1) as a counterexample to the printed formula, proposes a corrected statistic and supplies a bijection.

### Public claims

#### Conjecture 4.5 — Unit-circle roots of the weighted partition polynomials

**Public claim, priority uncertain.** [First source found](https://github.com/Aurantium-47/ferroni-mcginnis-unit-circle) · Aurantium-47, 2026-11-04, Ferroni–McGinnis unit-circle conjecture, proof candidate for arbitrary positive capacities.

A 2026-09-24 comment by Veronica Phan on MathOverflow links to a possible earlier solution. The linked argument was inaccessible, so its scope and priority remain uncertain. The repository documents this lead. [MathOverflow comment](https://mathoverflow.net/questions/449688/partitions-weights-and-polynomials-with-roots-on-the-unit-circle#comment1347048_449688) · [Prior work and attribution](https://github.com/Aurantium-47/ferroni-mcginnis-unit-circle/blob/main/docs/SOURCES.md)

The MathOverflow question covers the specialization with all capacities equal to one. The Lean proof credited to hkvst on 2026-12-10 concerns this specialization. The site still marked correspondence with the original statement as pending when checked. [Lean proof and status](https://lefttosolve.com/p/mo-449688)

### Resolved questions

#### Section 5 — Early’s h\*-vector conjectures for equal capacities

**Proved.** [First source found](https://arxiv.org/abs/1810.02255v1) · Donghyun Kim, 2018-10-04, A combinatorial formula for the Ehrhart h\*-vector of the hypersimplex, §2, proof of Conjecture 1.5 including 1.2.

Kim counts decorated ordered set partitions by winding number. Ferroni and McGinnis extend the construction to unequal capacities in this paper, v1 Theorem 1.3.
