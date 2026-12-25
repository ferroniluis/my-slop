[All manuscripts](../../README.md) / Paper 22

# Skew shapes, Ehrhart positivity, and beyond

[arXiv:2503.16403](https://arxiv.org/abs/2503.16403) · [First version](https://arxiv.org/abs/2503.16403v1) · [Version reviewed (v3)](https://arxiv.org/abs/2503.16403v3)

[New findings](#new-findings) · [Questions and progress](#questions-and-progress)

## New findings

### M06 · A height obstruction for product formulas for skew order polynomials

**Counterexample to conjecture** · [PDF](shift_obstruction.pdf) · [LaTeX](shift_obstruction.tex)

**Conjecture 6.9 (6.7 in v1).** The three-by-three square violates the proposed shift bound. The draft also gives a sharp bound for straight shapes.

### M33 · Prescribed multiplicities of roots of order polynomials in the unit interval

**Proof of Conjecture** · [PDF](order_roots.pdf) · [LaTeX](order_roots.tex)

**Section 8.6.** Disjoint unions of stars realize every finite list of root multiplicities in the open unit interval.

### M34 · Order polynomials of complementary zigzags and two classes of width-two posets

**Partial result** · [PDF](complement_zigzag.pdf) · [LaTeX](complement_zigzag.tex)

**Conjectures 1.5(i) and 7.1.** The argument covers width-two posets whose incomparability graph is a forest and those that split into two chains with one of size at most two.

*Flags describe the claims in the AI-generated manuscripts. No claim of correctness is made.*

## Questions and progress

Public sources checked on 14 December 2026, with an update on 25 December for Conjectures 7.1, 7.9 and 7.10. [How to read the statuses](../../README.md#reading-the-results)

[Open questions and partial results (6)](#open-questions-and-partial-results) · [Public claims (3)](#public-claims) · [Resolved questions (9)](#resolved-questions)

### Open questions and partial results

#### Conjecture 6.9 (v1 and v2 Conjecture 6.7) — Product expansion with shifts bounded by the width

**Open in the public record checked.** Draft [M06](shift_obstruction.pdf) proposes a counterexample using the 3 × 3 square and a sharp bound for straight shapes. The broader question at the end of Section 6 about a Schubert-polynomial approach for skew shapes is separate.

#### Question 8.1 — Real-rootedness of the skew-shape h\*-polynomial

**Open in general.** The weaker expected log-concavity is also unresolved for this family in the sources checked. Failure of real-rootedness of the order polynomial in Section 8.3 is a different assertion.

#### Problem 8.2 — Geometric proof of skew-shape order polynomial positivity

**Open.** Theorem 4.2 supplies the enumerative proof. The requested geometric proof or half-open decomposition remains outstanding.

#### Section 8.3 — Interpret all order polynomial coefficients for skew shapes

**Open in general.** The source gives a Schubert-polynomial formula for straight shapes. Kahane’s general skew-shape interpretation is Conjecture 4.4 of his paper. The fence and circular-fence cases have proofs, as recorded under Problem 5.3. [arXiv:2607.11225v1](https://arxiv.org/abs/2607.11225v1)

#### Section 8.5 (v1 Section 8.4) — Kahn–Saks monotonicity of the normalized order polynomial

**Open in general, proved for skew shapes.** [First source found for skew shapes](https://arxiv.org/abs/2503.16403v1) · Ferroni, Morales and Panova, 2025-03-20, Theorem 4.2 and Section 8.4 of v1.

The nonnegative coefficients imply that $\Omega(P,t)/t^{|P|}$ decreases weakly for positive t. The full conjecture concerns arbitrary finite posets and positive integers t.

#### Section 8.6 (v1 Section 8.5) — Possible numbers of zeros of order polynomials in (0,1)

**Open in the public record checked.** [M33](order_roots.pdf) proposes a construction by disjoint unions of stars that would realize every finite list of positive multiplicities in order, and hence any number of distinct roots.

[Back to questions](#questions-and-progress)

### Public claims

#### Conjecture 1.5(ii) and Conjecture 7.9 (v1 Conjecture 7.6) — Cylindric skew shapes

**Public claim, dependent on the precise boundary convention.** *First source found* · Cinna Davis, 2026-11-24, proof and counterexamples for the cylindric Ehrhart-positivity conjecture, issue 460 and pull request 469. [Issue #460](https://github.com/1337isnot1337/solved-conjectures/issues/460) · [Written proof](https://itsdavis.com/solved-conjectures/results/fmp-cylindric/proof/)

[Proof file in the repository on 2026-11-24](https://github.com/1337isnot1337/solved-conjectures/blob/2080aceda9c9a925d4269e2142ebe02166853841/results/fmp-cylindric/PROOF.md)

The standard periodic partition-boundary case has a written positivity proof. Under the weaker seam inequalities with unpinned entries, a 13-cell example has linear coefficient −1/17160. The formal verification covers the negative examples, while the general positive argument has not been independently checked here.

[Tomás Correia](https://www.tomdco.com/research/width2-shifted-cylindric-order-positivity) also reports positivity under the periodic partition convention and counterexamples for weaker boundary conditions (2026-12-17).

#### Conjecture 1.5(iii) and Conjecture 7.10 (v1 Conjecture 7.7) — Shifted skew shapes

**Public proof claim.** [Tomás Correia](https://www.tomdco.com/research/width2-shifted-cylindric-order-positivity), 2026-12-17, reports a proof for all shifted skew shapes. The general argument has not been independently checked here.

[Marberg, Morales and Yu](https://arxiv.org/abs/2611.19371v1), 2026-11-14, *Bumpless pipe dreams for involutions and shifted plane partitions*, Theorem 6.16, prove the case of an empty inner partition.

#### Following Problem 5.7 — Ehrhart positivity of all positroids (Ferroni–Jochemko–Schröter)

**Public proof claims.** *First source found* · Luis Ferroni (contributor), 2026-11-19, [Hexagon 2611.00653v1](https://hexagonmath.org/2611.00653v1), Ehrhart positivity for polypositroids, Theorem 1.1 and Corollary 1.2.

Li and Shao also prove positivity for integral polypositroids in Theorem 1.1, submitted 2026-11-26. Their reported discovery date precedes the public Hexagon posting. [arXiv:2611.36392v1](https://arxiv.org/abs/2611.36392v1)

[Back to questions](#questions-and-progress)

### Resolved questions

#### Conjecture 1.5(i) and Conjecture 7.1 — Nonnegative order polynomial coefficients for width-two posets

**Disproved.** [First source found](https://www.tomdco.com/research/width2-shifted-cylindric-order-positivity) · Tomás Correia, 2026-12-17, *Order Polynomial Positivity for Width-Two Posets, Shifted Skew Shapes, and Periodic Skew Diagrams*.

Take two chains $a_1<\cdots<a_{21}$ and $b_1<\cdots<b_{22}$ with cross-relations generated by $b_1<a_{16}$ and $b_{15}<a_{17}$. The linear coefficient of $\Omega(P,t)$ is $-3005753/608359048206$. The Ehrhart polynomial of the order polytope is $\Omega(P,t+1)$ and has positive coefficients. The special cases in [M34](complement_zigzag.pdf) remain valid.

#### Section 5.1 — Order polynomial positivity for fences and Ehrhart positivity for zig-zags

**Proved in the source paper.** [First source found](https://arxiv.org/abs/2503.16403v1) · Ferroni, Morales and Panova, 2025-03-20, Theorem 4.2 and Corollaries 5.1–5.2.

This answers the question raised at the 2022 AIM workshop. Theorem 4.2 applies to every ordinary skew shape.

#### Section 5.1 — Morier-Genoud–Ovsienko rank unimodality for fence posets

**Proved.** [First source found](https://arxiv.org/abs/2112.00518v1) · Kantarcı Oğuz and Ravichandran, 2021-12-01, Rank Polynomials of Fence Posets are Unimodal, Theorem 1.2.

This concerns the rank polynomial of the lattice of ideals.

#### Problem 5.3 — A permutation statistic for the normalized zig-zag order polynomial

**Answered.** *First source found* · Yakob Kahane, 2026-07-13, [arXiv:2607.11225v1](https://arxiv.org/abs/2607.11225v1), Theorem 3.8, proved in Section 7.

The greedy block statistic works for all fences. Huang subsequently gave a record interpretation and proved the circular-fence extension in Corollary 4.6. [arXiv:2607.22767v1](https://arxiv.org/abs/2607.22767v1)

#### Problem 5.7 — Ehrhart positivity of series-parallel matroids

**Proved.** [First source found](https://arxiv.org/abs/2610.03122v1) · Yao Li and Sihong Shao, 2026-10-02, Series-parallel extensions and Ehrhart positivity, Theorem 1.1.

This direct proof predates the general result for positroids.

#### Section 8.3 — Does real-rootedness of the order polynomial extend from hooks to all skew shapes?

**Disproved in the source paper.** *First source found* · Ferroni, Morales and Panova, 2025-04-11, [arXiv:2503.16403v2](https://arxiv.org/abs/2503.16403v2), Section 8.3, the straight shape (3,3,2).

#### Conjecture 8.3 (Dugan–Hegarty–Morales–Raymond) — Stretched skew plane partitions

**Proved.** [First source found](https://arxiv.org/abs/2604.08394v1) · Jochemko and Menon, 2026-04-09, Ehrhart positivity for marked order polytopes, Theorem 3.2.

This is the result on generalized Pitman–Stanley polytopes. Conjecture 8.3 appears in the second and third versions of the source paper.

#### Remark 8.4 (Alexandersson–Alhajjar, Conjecture 7) — Ehrhart positivity of skew Gelfand–Tsetlin polytopes

**Proved.** [First source found](https://arxiv.org/abs/2604.08394v1) · Jochemko and Menon, 2026-04-09, Ehrhart positivity for marked order polytopes, Theorem 3.5.

#### Sections 1 and 5 — Ehrhart positivity of all matroid polytopes and all integral generalized permutohedra

**Disproved.** [First source found](https://arxiv.org/abs/2105.04465v1) · Ferroni, 2021-05-10, Matroids are not Ehrhart positive, v1 Theorem 2.9.

The same sparse paving example refutes the broad conjectures of De Loera–Haws–Köppe and Castillo–Liu.

[Back to questions](#questions-and-progress)
