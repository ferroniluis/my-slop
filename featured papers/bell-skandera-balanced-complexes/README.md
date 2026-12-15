[All manuscripts](../../README.md) / [Preprint 5](../../preprints/05-matroid-analogues-of-gals-conjecture/)

# Real-rooted integer polynomials and balanced face vectors

**Proof of Conjecture** · [PDF](Bell_Skandera.pdf) · [LaTeX](Bell_Skandera.tex)

[**Bell and Skandera, Question 5.1**](https://www.lehigh.edu/~mas906/papers/logc.pdf) asks whether every real-rooted polynomial with positive integer coefficients and constant term one is the face polynomial of a balanced simplicial complex. The draft proposes an affirmative answer. This also implies their Conjecture 4.1, which asks for an ordinary simplicial complex. The manuscript credits [an earlier argument for the ordinary case](https://itsdavis.com/solved-conjectures/results/bell-skandera/proof/) for a shadow estimate used in Section 4.

[Coron, Ferroni and Li](https://arxiv.org/abs/2604.04550v1) discuss this question after Question 9.4. Corollary 1.2 applies the proposed theorem to the $\gamma$-polynomial of a real-rooted palindromic polynomial with nonnegative integer coefficients and constant term one.

*Flags describe the claims in the AI-generated manuscripts. No claim of correctness is made.*

## Verification

Run both commands from this directory with Python 3.10 or later and assertions enabled. The scripts use only the standard library.

```sh
python3 near.py
python3 middle.py
```

[near.py](near.py) checks the last interval below the Turán bound for edge deficits less than 196 in degrees 3 through 391. [middle.py](middle.py) imports the colored shadow functions from [near.py](near.py), checks the large-degree table and verifies the remaining intervals in degrees 3 through 99. All decisions use exact comparisons. The scripts correct any floating-point starting guesses using integer arithmetic.

| Computation | Expected row |
| --- | --- |
| Last interval | `total 9059892 484436 4392515 3272` |
| Large-degree table | `large-degree table 98 1688 3264` |
| Remaining intervals | `total 4753 57847 487902 52196 38` |

Both programs accept an optional inclusive range of degrees. For example, `python3 middle.py 3 10` checks degrees 3 through 10 and the large-degree table. The table runs when the first degree is 3.

## Constructing the complex

[realize.py](realize.py) takes coefficients in ascending order, lists the faces in colored colexicographic order within each rank and checks closure under taking subsets. It is intended for small examples and assumes real-rootedness. To reproduce the final example, $1+5t+6t^2+t^3$, run

```sh
python3 realize.py 1 5 6 1
```
