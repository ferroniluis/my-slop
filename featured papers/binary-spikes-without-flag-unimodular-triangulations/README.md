[All manuscripts](../../README.md) / [Preprint 10](../../preprints/10-there-are-matroid-toric-ideals-without-quadratic-grobner-bases/)

# Matroid polytopes without flag unimodular triangulations

**Counterexample to conjecture** · [PDF](spike_triangulations.pdf) · [LaTeX](spike_triangulations.tex)

**Conjecture 6.2** of [De Loera, Ferroni, Morales and Rambau](https://arxiv.org/abs/2606.11014) asks whether every polymatroid base polytope admits a flag unimodular triangulation. The draft gives counterexamples among tipless binary spikes of sufficiently large rank.

The key calculation concerns the four faces obtained by choosing three of the four legs of a rank-four spike. A flag unimodular triangulation cannot induce the same labeled graph on all four faces when the legs are identified in increasing order. In a sufficiently large spike, Ramsey’s theorem forces exactly this agreement. The calculation leaves open whether the rank-four spike itself admits a flag unimodular triangulation.

*Flags describe the claims in the AI-generated manuscripts. No claim of correctness is made.*

## Verification

Run the following command in this directory with Python 3 and a C++17 compiler available as `c++`. The Python programs use only the standard library.

```sh
python3 reproduce.py
```

[The driver](reproduce.py) compiles [the proof generator](derive.cpp), generates twelve compressed resolution traces in `proof/` and runs [the checker](check_certificate.py). The traces occupy about 102 MiB. To run four searches in parallel, use `python3 reproduce.py --jobs 4`.

The checker regenerates the formula from [the binary representation](spike_cnf.py) and checks that the two disjunctions used to split the problem into cases occur among the clauses. It then uses [the resolution verifier](resolution.py) to derive the empty clause in each of the twelve cases. To replay the saved traces independently, run

```sh
python3 check_certificate.py
```

To export the common formula in DIMACS format before adding the two unit clauses for each case, run

```sh
python3 spike_cnf.py spike.cnf
```

The formula has 14,214 variables and 86,524 clauses.

## Trace format

Each XZ file from `case_01.xz` through `case_12.xz` records one case. Clauses are numbered from one, beginning with the common formula in DIMACS order, followed by the two positive unit clauses for that case and then the derived clauses in order.

Each inference gives a premise count followed by that many clause numbers. Starting from the first premise, the verifier resolves against each subsequent premise in turn. Each pair must have exactly one complementary variable. All premises must already be available, and the last derived clause must be empty.

Integers use little-endian base-128 encoding with the high bit indicating continuation. Clause numbers are stored as differences from the previous number, starting at zero for each inference. A difference $d$ is encoded as $2d$ for $d\geq 0$ and $-2d-1$ otherwise.
