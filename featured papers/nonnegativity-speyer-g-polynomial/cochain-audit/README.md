# Audit of *Nonnegativity of Speyer’s polynomial via weighted simplicial cochains*

**14 December 2026** · [LaTeX](../Speyer_cochains.tex) · [PDF](../Speyer_cochains.pdf) · [Reproduce the checks](#reproduce-the-checks) · [Back to the featured manuscripts](../../../README.md#featured-manuscripts)

This AI-generated review dates from 14 December 2026. The line references follow the 15 December revision, which retains the same theorem statements and proofs.

**Verdict.** No counterexample or fatal gap emerged in Theorems 1.1–1.3. The audit found a false equivalence in a cited source, verified the needed statement by a separate argument, and identified a few places where the draft should spell out a step. The general argument most worth checking by hand is [Proposition 3.1](../Speyer_cochains.tex#L412-L667). In particular, its conclusion depends on carrying equalities across a sequence of different maximal flags. No finite computation here establishes that assertion for arbitrary rank or degree.

| Claim | Decisive step | What was checked |
| --- | --- | --- |
| [Proposition 2.1](../Speyer_cochains.tex#L234-L297) | Convert $g$ to an ordinary relative Euler characteristic | The external $K$-theory specialization, signs and orbit weights, with 1,446 exact comparisons |
| [Lemmas 2.2–2.3](../Speyer_cochains.tex#L299-L410) | Preserve the filtration and obtain weight one on the next slice | Closure, genericity, lattice saturation and the transverse divisor |
| [Proposition 3.1](../Speyer_cochains.tex#L431-L438) | Exclude a nonzero family of forms annihilated by all $df_e\wedge$ | The flux, rank calculation and cycle argument, plus direct linear systems on four two-dimensional slices |
| [Lemma 4.1](../Speyer_cochains.tex#L766-L855) | Equality in the index inequality forces an ambient linear function | The rank-three form, fan refinements, inertia and radical, including a failure with a non-strict height |
| [Lemmas 5.1–5.2](../Speyer_cochains.tex#L970-L1076) | A harmonic cochain produces compatible forms on the original facets | Lattice scaling, incidence signs and the simultaneous wall lift |
| [Theorem 6.1 and §7](../Speyer_cochains.tex#L1079-L1299) | The same energy must be positive and nonpositive | Translation, filling, the mixed term, induction and relative groups, with direct homology tests independent of the energy argument |

## Corrections and suggested insertions

**1. Disambiguate the activity citation in [§7.1](../Speyer_cochains.tex#L1315-L1356).** [Ferroni, Proposition 2.2, journal p. 7](https://escholarship.org/content/qt4n0207rm/qt4n0207rm.pdf?v=lg#page=8) gives a correct shared-edge description, followed by two false set-intersection formulas. The [preprint, p. 6](https://arxiv.org/pdf/2311.01397#page=6) has the same issue. For $U_{2,4}$ take $U=\{1,2\}$, $L=\{3,4\}$ and $B=\{2,4\}$. Both basis elements can be exchanged for a smaller element outside $B$. Only $1$ is externally active. Thus $(i(B),e(B))=(0,1)$, whereas $(\lvert B\cap U\rvert,4-\lvert B\cap L\rvert)=(1,3)$.

The draft uses the correct characterization. It can bypass the problematic equivalence entirely by inserting the following argument.

> For a Schubert basis $b_1<\cdots<b_r$ with $b_j\ge u_j$, the activity numbers are $i(B)=\#\{j:b_j=u_j\}$ and $e(B)=b_1-1$. Indeed, if $b_j=u_j$, a downward exchange at $b_j$ violates the $j$th inequality. If $b_j>u_j$, let $b_i,\ldots,b_j$ be the longest consecutive run ending at $b_j$. Every entry of this run is strictly above its bound. Replacing $b_j$ by $b_i-1$ is therefore legal. An absent element larger than $b_1$ can replace $b_1$, and an absent element below it has no smaller basis element to replace.

After removing the initial east and north steps, the eligible north–east pairs are disjoint. Expanding each diagonal back to a pair identifies the first eligible pair unambiguously. Leaving this one uncompressed gives $\binom{\alpha(B)-1}{k-1}$ choices for the reduced Betti number when $\alpha(B)>0$. The unique term with $\alpha=0$ follows from $g(-1)=-1$ and the [activity expansion, Theorem 4.3](https://arxiv.org/pdf/2311.01397#page=13).

**2. Explain the specialization at $z=-1$ in [§2](../Speyer_cochains.tex#L245-L267).** An exterior-power series of an arbitrary virtual class need not truncate. [Berget–Eur–Spink–Tseng (BEST), Proposition 3.13](https://arxiv.org/pdf/2103.08021#page=16) gives a homomorphism respecting exterior powers from the Grassmannian, so the two series here truncate in degrees $r$ and $n-r$. This justifies evaluation before forgetting equivariance.

**3. Specify relative interiors in [Lemma 5.2](../Speyer_cochains.tex#L1068-L1075) and [Lemma 6.3](../Speyer_cochains.tex#L1154-L1165).** A closed refined wall need not lie entirely in the relative interior of the old one. For example, both halves of a bisected segment touch an endpoint. Pick a point of the required open piece outside the refined $(d-2)$-skeleton and take its carrier $H'$. The needed inclusion is $\operatorname{relint}H'\subseteq\operatorname{relint}H$. Every original incident facet has a refined maximal cell containing the point and hence containing $H'$ by the face property. This supplies one lift for all original incident facets. The same choice on the open bend of the translated cut detects a positive divisor weight.

## Euler characteristic and geometry of the slices

**[Equation (5) and Appendix A](../Speyer_cochains.tex#L1384-L1494).** In the [proof of BEST Theorem 10.12](https://arxiv.org/pdf/2103.08021#page=53) set $x=s,y=0$. The two exterior-power parameters are $s-1,-1$. [BEST Lemma 10.10](https://arxiv.org/pdf/2103.08021#page=49) transfers the Euler characteristic to the permutohedral variety. The sign of $g_k$ on the left is $(-1)^{c+k}=(-1)^{k-c}$. This is an external input. The audit checked the specialization and did not reprove the full Fink–Speyer or BEST results.

For (29), the orbit filtration and Koszul resolutions reduce the identity to line bundles. The vanishing $(1-[H])^{m+1}=0$ gives a recurrence with unit constant coefficient, so positive twists suffice. The mixed cell has the stated codimension because the two tangent spaces are in direct sum. The two sets of tree differences together form a forest and hence span a saturated lattice. This last assertion is essential for multiplying lattice-point counts. A simultaneous nonzero supporting direction is exactly a recession direction of the translated intersection. The relative link identity thus supplies the bounded-cell sign.

For the other calculation, use [BEST Theorem 10.2(a)](https://arxiv.org/pdf/2103.08021#page=46). After removing loops and coloops from the respective numerators, the two possible growth terms are controlled by the preceding and the following denominator factor. A nonloop is selected when first and a noncoloop is omitted when last. The remaining Laurent coefficients are bounded at zero and infinity in each variable and therefore constant. Homogeneity kills each positive exterior degree. Restriction to blocks now gives (6), consistent with [Wang, Theorem 1.2 and Corollary 9.1](https://arxiv.org/pdf/2605.09762#page=34). The signed count computes ordinary Euler characteristic because truncating an unbounded pointed cell pairs each unbounded face with a cap face one dimension lower. Compactly supported Euler characteristic would give the wrong count.

**[Retraction and local model](../Speyer_cochains.tex#L305-L403).** At every threshold the superlevel set of $p(z)$ is the closure of the corresponding set for $z$ in the dual. This makes $p$ continuous by its finite max–min formula and minimal above $z$. The strict coordinates are the loops of the initial dual, hence the original coloops. The homotopy stays above $-u$, fixes each old equality and uses intersections of flats. It therefore preserves all filtration levels simultaneously, including the pairs used in §7.

At a point with minimizers $I$, any cycle in the bipartite block graph, even two parallel edges, imposes an alternating relation on $w|_I$ that survives passage modulo constants. On a forest, propagation from a root solves the edge equations integrally. The common linear factor left in the flag span has dimension $\dim P-|I|+1$. The remaining flag-minor directions can be lifted inside the kernel by subtracting the integral section. At a generic point of the next slice the transverse factor is $\mathcal B(U_{2,s})$, including the two-ray line when $s=2$. In zero-sum coordinates the $s$ slopes are $1/s$. The change of representative adds a linear function and the sum is one. An integral-slope representative is obtained by adding any one of the affine functions $f_e+w_e$ to $h$.

**Why genericity matters.** For $M=U_{2,4}$ at $w=0$, the origin has no initial coloop and the open rays each have one. Thus $D_0$ contains the origin and $D_1$ is the whole contractible fan. For generic $w$, $D_1$ has two points. This invalidates an extension to arbitrary translations.

## The step most exposed to a gap

[Proposition 3.1](../Speyer_cochains.tex#L412-L667) is the only step that has to rule out forms invisible to the addition map. The following checks are especially important because endpoint positivity of $g$ gives no control over such forms.

**[The cuts and the flux sign](../Speyer_cochains.tex#L445-L515).** A nonzero $p$-form can be completed to a nonzero $(d-1)$-form by wedging with rational covectors. Fix the active component throughout. On an active facet the kernel is a line. Each recession vector of the cut facet annihilates both the original form and the added covectors, so it is in this line. Pointedness then leaves at most a ray. A transverse wall has no recession direction. The newly cut walls are inactive because one wedged factor restricts to zero.

With the inward normal first, $\iota_{u_P}\nu_P=\Omega$ gives $u_P=c_F n_P$ modulo the wall. Testing the sum of these vectors against any ambient covector and using the common lift and balancing gives $\sum_P u_P=0$. Thus the total outward flux density is $e^{-\phi}c_F^2\operatorname{div}(\phi)(F)$. For an unbounded facet write $u_P=\alpha v$ with $v$ pointing to infinity. On a transverse cap with defining functional $L$ increasing along $v$, the sign is that of $-\alpha^2 d\phi_P(v)L(v)$, nonpositive because $\phi$ is bounded below. The sum of the nonnegative volume integrals is therefore nonpositive. This checks both the sign and the absence of an extra lattice index in Lemma 3.2.

**[Lemma 3.3, the case $a_I=0$](../Speyer_cochains.tex#L545-L610).** The corrected raising directions are primitive because a difference between two merged-block coordinates still evaluates to one. The corrections lie in the common unsliced span where the loss functions agree, and cancel in the divisor. Equation (12) reads $a_I+b_I-2$. When $a_I=0$ the expression can be positive, so this case cannot be dismissed by submodularity alone.

1. Choose $I'$ minimal in $M/F$ spanning the interval. Any dependent element could be discarded. For $J_i=I'\setminus\{i\}$, minimality and a one-element rank change give $0<a_{J_i}\le a_{I'}+1=1$. The induction hypothesis forces $b_{J_i}=1$.
2. The classes $D(i)$ cannot all coincide. A nonloop outside $I'$ in all deletion closures would have a fundamental circuit avoiding every member of $I'$. A member of $I'$ cannot lie in its own deletion closure.
3. Choose distinct $D(i),D(j)$. Their corresponding deletions have intersection $H$ spanning no class. Applying the induction hypothesis again gives $a_H=2$. In the refinement raising $D(i)$, adjoining $j$ to $H$ removes the first increment and adjoining $i$ removes the second. By (11) and the equality defining the equivalence class, their level differentials agree on the kernel line. This contradicts transversality at the active wall.

This argument uses the result for smaller independent sets only. It also explains why the rank calculation must be done after contracting $F$.

**[Transport of the marked cycle](../Speyer_cochains.tex#L612-L667).** The degree bound for each class is $\lvert S\rvert+1$ by connectedness. All vertices on a marked cycle share one functional on the current line. The two merging blocks have different functionals there, so at most one is on that cycle. If one disappears, the rest of the cycle still joins its two neighboring classes, even for a four-cycle. Each neighbor marks exactly one replacement by invariance of the total rank drop. The surviving path forces equal class functionals on the new line, and the two replacements have distinct functionals. Both neighbors therefore mark the same replacement. A path through the active component suffices. No global, path-independent choice of replacement block is required.

**Why connectedness matters.** Let $M=U_{1,2}\oplus U_{1,2}$. The dual is the same. Both fans consist of vectors constant on each of the two pairs. For generic $w$ the minimum in each pair has a unique label. On $T_2$ the two minima must tie, so their equality fixes the difference between the two block values of $x+y$. The slice is an affine line along which $f$ is constant. The constant $0$-form $1$ satisfies all the vertical and end conditions and violates the conclusion of Proposition 3.1 if connectedness is dropped. Also $T_1$ is empty.

## Index, cochains and vanishing

**[Lemma 4.1](../Speyer_cochains.tex#L725-L855).** The projected mark has length $\mu(Fj)/\mu(F)$ in primitive units. Hence the marked weight is the ordinary tropical weight divided by $\mu$, and a star inherits a common factor $1/\mu(F)$. In dimension two the point–line form has one positive square and negative squares indexed by lines. Its radical consists exactly of the linear forms. Inserting a ray adds one negative square in the new independent coordinate. A common refinement compares any two fan structures on the same two-dimensional support.

In higher dimension let $R_{ii}=(Qa)_i/a_i$ after the permissible linear shift of $a$. The star inequality gives $Q\preceq QR^{-1}Q$. By congruence, each eigenvalue of $R^{-1/2}QR^{-1/2}$ satisfies $\lambda\le\lambda^2$. Connectedness of the ray graph and Perron–Frobenius after a scalar shift make $1$ the simple largest eigenvalue. Congruence preserves inertia. For $Qb=0$, equality on all stars gives local linearity off the origin. On each fine cone the linear formulas agree on its span wherever their relative neighborhoods overlap. Continuity extends them to its faces. Evaluating at flats and then summing the rank-two flat relations through one point gives $\sum_i s_i=0$. This last argument identifies the radical, a stronger requirement than the signature bound. Compare [Brändén–Leake, Lemma 2.8](https://arxiv.org/pdf/2304.13203#page=8) for the spectral argument.

**Stress test for strictness.** In the simplex fan with rays $e_1,e_2,e_3,-\mathbf1$, insert $v_5=(1,2,3)$ in the positive orthant. The three new top multiplicities in marked coordinates are $1,1/2,1/3$. With $a=(1,1,1,1,q)$, the slope rule gives

$$
Q=4uu^t-\frac{6-q}{6}vv^t,\qquad
u=(1,1,1,1,0)^t,\quad v=(1,2,3,0,-1)^t.
$$

At $q=5$ the kernel is three-dimensional. At $q=6$ the height is linear across the subdivision of that orthant and the kernel has dimension four. Mere convexity would invalidate the equality case. The manuscript applies it to the strictly convex auxiliary height $a$, using only convexity for $h,h'$.

**[Subdivision and local matrices](../Speyer_cochains.tex#L860-L968).** There are finitely many original facets and index pairs, so the translated cuts can all be prescribed before choosing the triangulation. Projectivity gives one height for all slices. Scaling the recession coordinates is compatible on common faces. Killing $(u_0,1)$ sends $(x,t)$ to $x-tu_0$ in the affine tangent lattice. A refined cell in the relative interior of a flag/minimum stratum has tangent space inside the split factor $\operatorname{span}(P_{\rm flags})\cap\ker\pi_I$. Its saturated lattice is a direct summand there. Quotienting therefore retains matroidal support. The determinant ratio above gives the ordinary divisor weight divided by $\mu(F)$ without a factorial. Commutation propagates (17) to all smaller dimensions using only faces containing a finite generator.

**[Lemmas 5.1–5.2](../Speyer_cochains.tex#L981-L1076).** For distinct incident bounded $p$-faces the opposite sign in (21) is the boundary-squared identity. In the diagonal term the last coordinate of balancing counts exactly the finite extensions. Orthogonality to coboundaries makes each local vector primitive, and the sum of nonpositive local values vanishes. The equality case of Lemma 4.1 makes every vector linear.

The wall lift then uses more than agreement on the common face. For each basis wedge of $p-1$ wall directions, a recession direction forces zero. Otherwise the linear functional on the star of its anchored simplex $F$ works on all incident facets, with sign $(-1)^p$ from appending the last vertex. These assignments agree on tangential arguments. With a fixed complement of the wall one can set coefficients having at least two complementary arguments to zero, since an incident facet adds only one direction. Interior subdivision walls therefore identify the forms on a whole original facet.

**[Lemmas 6.2–6.4](../Speyer_cochains.tex#L1099-L1226).** For a finite vertex hat, the lift from (20) kills infinite extensions. Each bounded simplex $S$ contributes once for each facet other than $R=S\setminus v$. The incidence signs and closedness give exactly $m_Z(S)c_R^2$ in (22). Thus translation preserves energy. If $c\ne0$, Proposition 3.1 and $\sum_j df_j=0$ give a pair with $d(f_e-f_j)\wedge\omega\ne0$. At the chosen translated bend, the restriction is nonzero and annihilates recession directions. In the independent basis (16), some wedge of bounded edge differences must detect it. The positive divisor weight propagates to that bounded face by strict convexity of $a$.

For the other inequality, (23) is exactly what makes (24) well-defined on $\operatorname{im}\delta$. Its representing vector $b$ is exact, hence closed. Since $p+1\le d<\dim W$, (21) applies to $b$ without any harmonicity requirement. Changing $h^F$ by linear values adds a kernel vector. Equation (25) shows that the mixed term, before multiplication by $-2$, is $(b|_Y,\delta c)_Y$. It vanishes by closedness. The surviving sum is $E_Y(c,h)\le0$.

**[Induction and relative homology](../Speyer_cochains.tex#L1228-L1299).** Nonemptiness first follows by applying strict positivity to the constant cochain on the larger slice. In positive degrees below the new top degree, closed cochains upstairs restrict to exact ones by induction. In degree zero use the weighted mean-zero representative against constants. There is no lower degree to check for a zero-dimensional slice. The case $n=2$ starts and ends at a point. The reduced exact sequence gives $q_k+q_{k-1}=g_k$, with ordinary $H_0(D_1,\varnothing)$ contributing $1+q_1$. Contractibility at $k=r$ closes the augmented complex, including the rank-one augmentation isomorphism. Direct sums and the loop, coloop and empty cases then give Theorem 1.1.

The proof uses neither the vanishing theorem of Adiprasito–Björner nor the comparison theorem of Amini–Piquerez. The rank coefficient identity for $\omega$ follows from the same exact sequence. The [graphic and cographic comparison](../Speyer_cochains.tex#L1302-L1313) follows from [Panzer, Theorem 1.8](https://arxiv.org/pdf/2506.18788#page=4) since $Q(-1)=g'(-1)=1$ in the connected case. The background survey is not a verification of every result it lists.

## Reproduce the checks

Run these commands in this directory with Python 3.10 or later and assertions enabled. Only [the weighted-cochain check](check_vanishing.py) requires SymPy, tested with 1.14.0. The first two scripts use [matroid_helpers.py](matroid_helpers.py) in this directory for enumeration and exact arithmetic.

```sh
python3 check_filtration.py
python3 check_euler.py
python3 check_vamos_poset.py
python3 check_forms.py
python3 check_vanishing.py
python3 check_schubert.py
```

**[Absolute and relative homology](check_filtration.py).** The script constructs $D_k$ directly, without using the tropical product, the energy inequalities or an inference of Betti numbers from Euler characteristics. In the gauge $\min x_i=0$, truncate each flag cone at $\max x_i\le R$ and cut by every equality $w_i+x_i=w_j+x_j$. The truncation is exact for homology. At any vertex of the untruncated complex, the active coordinate differences connect all blocks, since otherwise the point moves. Each difference is bounded in absolute value by the range of $w$, so the range of $x$ is at most $(n-1)\operatorname{range}(w)$. The script uses $R=n\operatorname{range}(w)+1$. Every nonempty intersection of closed cells is a pointed polyhedron with a vertex. Truncation thus preserves the nerve of the convex cell cover at each level, and the inclusion induces isomorphisms on homology. Naturality and the long exact sequence give the same conclusion for pairs.

The script intersects all maximizing bases at an interior point of each cell to count coloops, verifies the subcomplex property, builds oriented cellular boundary matrices and computes their ranks over $\mathbb Q$. Orientations propagate around ridges, with consistency checked on every incidence. Rational ranks agree with real ranks. Expected values come separately from [Ferroni–Schröter, Propositions 9.16–9.17 and Theorem 9.18](https://arxiv.org/pdf/2208.04893#page=54). On up to six elements, duality and simplification reduce the connected cases to rank one, uniform or paving. The six larger examples are sparse paving.

| Coverage | Result |
| --- | --- |
| One generic translation for every connected labelled matroid on two through six elements | $1+2+9+74+1{,}145=1{,}231$ filtrations |
| Three translations each for Fano, non-Fano, dual Fano, non-Pappus, Vámos and $U_{4,8}$ | 18 additional filtrations |
| Total through rank, including the final contractible level | 1,249 filtrations, 3,705 levels, 3,100,107 cells counted across the runs. All absolute and relative groups agreed. |

**[Euler identity](check_euler.py).** A separate enumeration of feasible pairs of flags uses integer difference constraints and excludes common recession rays. It compares the signed count with the constant term of fixed-point localization at $T_i=1+(i+1)u$. All 1,444 loopless coloopless labelled matroids on two through six elements passed, including 213 disconnected ones. The two additional seven-element tests gave signed coefficients $(0,10,-12,3)$ for $U_{3,7}$ and $(0,3,-5,3)$ for Fano. This test alone would miss cancellations between adjacent homology groups.

**[Vámos without truncation](check_vamos_poset.py).** The script retains the unbounded cells, enumerates strict flags for $x$ and $w+x$, and computes simplicial homology on the order complex of the face poset. Its cover by principal lower ideals of maximal cells has the same nerve as the geometric cover by maximal cells. Each nonempty intersection has a greatest element. For two different translations the order complexes of $D_3$ have different face vectors, $(7555,22773,15220)$ and $(7797,23507,15712)$. Both give the following reduced Betti numbers.

| Space | Degree 0 | Degree 1 | Degree 2 |
| --- | ---: | ---: | ---: |
| $D_1$ | 14 | 0 | 0 |
| $D_2$ | 0 | 11 | 0 |
| $D_3$ | 0 | 0 | 1 |

Thus $Q=1+14t+11t^2+t^3$ and $g=15t+25t^2+12t^3+t^4$, agreeing with the correction of $5t(1+t)$ to the uniform value.

**[Vertical forms](check_forms.py).** For $T_3$, $p=1$ and $w_e=100^e$ with zero-based labels, solve for facet forms and eliminate an independent ambient covector at each wall. The last three columns count remaining free parameters after successive constraints. This tests Proposition 3.1 without using the flux identity or marked cycles.

| Matroid | Facets | Walls | Verticality | Also ends | Also wall lifts |
| --- | ---: | ---: | ---: | ---: | ---: |
| $U_{3,6}$ | 419 | 444 | 128 | 56 | 0 |
| $M(K_4)$ | 207 | 204 | 67 | 17 | 0 |
| Fano | 643 | 695 | 242 | 112 | 0 |
| Vámos | 3,790 | 4,570 | 1,353 | 781 | 0 |

**[Cochain identities with nonzero input](check_vanishing.py).** Testing only genuine slices risks testing Lemma 6.2 on the zero harmonic cochain. The script instead uses an auxiliary balanced tropical curve with a triangular cycle, crossed with a line and then a second line. It checks full quadratic matrices, lattice volumes $1,3,5,15$, and the cut identity on 111 proper faces for each of two divisors. Moving a bend from $-1$ to $4$ leaves energy $1$ for a winding cochain and $156$ for the constant cochain. All six finite vertex hats contribute zero in both degrees. Oppositely signed closed cochains on the two components of a cut give nonzero exact fillings and zero mixed term. A deliberately nonclosed, orthogonal cochain in a further test gives *positive* energy and a nonzero mixed term. Thus closedness in Lemma 6.4 cannot simply be dropped from that calculation.

**[Schubert comparison](check_schubert.py).** Exchange tests on 149,225 bases across 1,023 presentations through eleven elements verified the corrected activities. An independent recursion generated 96,109 admissible Delannoy paths. Both the diagonal count for $g$ and the first-pair rule for $Q$ agreed.
