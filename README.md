# The Lin–Singhal conjecture for quartic surfaces in ℙ³

**Vineet Saraf** · December 2026

This repository holds the paper, the Lean 4 formalization and an independent verification script for

> **The Lin–Singhal conjecture holds for quartic surfaces in ℙ³, in every characteristic.**

- **Paper:** [`paper/lin-singhal-quartics.pdf`](paper/lin-singhal-quartics.pdf) (LaTeX source: [`paper/lin-singhal-quartics.tex`](paper/lin-singhal-quartics.tex))
- **On isitsolved.com:** [iis:2612.01655](https://isitsolved.com/journal/2612.01655/the-lin-singhal-conjecture-holds-for-quartic-surfaces), filed under the problem [IIS-L-23207](https://isitsolved.com/longlist/IIS-L-23207) (*Largest zero-dimensional intersection of r degree d hypersurfaces*)
- **Lean build receipt on isitsolved.com:** [5b98075d76b2](https://isitsolved.com/lean/receipts/5b98075d76b2), verdict ACCEPTED: an independent node built the project from source and found no `sorry`, no `native_decide` and no axioms beyond `propext`, `Classical.choice` and `Quot.sound` in the main theorems

Status: a partial result. It settles the cases listed below; the conjecture remains open in general. The paper has not yet been independently reviewed.

## The problem

For $m \le r \le N = \binom{m+d}{d}$, let $u_r(d,m)$ be the largest number of points of a finite intersection $V(F_1,\ldots,F_r) \subseteq \mathbb P^m$ of $r$ linearly independent forms of degree $d$. Lin and Singhal ([arXiv:2507.05732](https://arxiv.org/abs/2507.05732), Conjecture 1.6) conjectured that $u_r(d,m) = H'_{r-(m-1)}(d,m)$, an explicit number read off from lexicographically ordered exponent tuples.

Equivalently (Lemma 1.2 of the paper), $u_r(d,m) = t_{N-r}$, where $t_0 < t_1 < \cdots$ are the integers below $d^m$ whose $m$ digits in base $d$ sum to at most $d$, and $t_{N-m} = d^m$.

## Main result

**Theorem.** Let $k$ be an algebraically closed field of any characteristic and let $(m,d)$ be one of $(3,4)$, $(3,3)$, $(4,2)$, $(5,2)$. Then $u_r(d,m) = H'_{r-(m-1)}(d,m)$ for every $m \le r \le N$. Every finite scheme cut out by $r$ independent forms of degree $d$ has length at most this number, and some such intersection consists of exactly that many distinct points.

For quartic surfaces in ℙ³ ($N = 35$), the values for $4 \le r \le 15$ (in bold) are new:

| $r$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $u_r(4,3)$ | 64 | **52** | **49** | **48** | **40** | **37** | **36** | **34** | **33** | **32** | **28** | **25** | **24** | 22 | 21 | 20 | 19 |

| $r$ | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $u_r(4,3)$ | 18 | 17 | 16 | 13 | 12 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |

For example, four independent quartics with finitely many common zeros share at most 52 points. The cases $(3,3)$, $(4,2)$ and $(5,2)$ also follow from known cases of the Eisenbud–Green–Harris conjecture through Lin's reduction ([arXiv:2608.17771](https://arxiv.org/abs/2608.17771), Proposition 3.1); the paper gives uniform proofs that work in every characteristic.

## How the proof works

1. **Reduction** (Section 2). The bound follows from the inequality $\Sigma_d(A) \ge c(\ell(A))$ for graded Artinian algebras $A = k[x_1,\ldots,x_m]/J$ whose component $J_d$ of degree $d$ has no base points.
2. **Rules** (Section 3). Every such Hilbert function obeys a list of rules, proved in every characteristic: Macaulay growth sharpened by Gotzmann persistence and base-point-freeness, mixed complete intersections, Gorenstein linkage of $A$ and of its truncations, a sectional lemma, a Veronese splitting for quadrics, and a least-counterexample rule.
3. **Certificate** (Section 4). Only finitely many candidate Hilbert functions remain, and each is checked:

| $(m,d)$ | candidates | pass the rules | violate the bound | resolved by |
|:---|---:|---:|---:|:---|
| $(4,2)$ | 66 | 25 | 0 | the rules |
| $(5,2)$ | 862 | 100 | 0 | the rules, with the Veronese splitting |
| $(3,3)$ | 211 | 77 | 0 | the rules |
| $(3,4)$ | 8850 | 949 | 5 | the rules, then the least-counterexample rule |

## What Lean checks

[`lean/`](lean/) is a Lean 4 project: Lean 4.24.0, core library only, no Mathlib.

- Main theorems, in [`lean/LinSinghal/Main.lean`](lean/LinSinghal/Main.lean): `LS.main34`, `LS.main33`, `LS.main42`, `LS.main52`.
- Also proved: `LS.chk_of_P` (soundness of the test), `LS.bound_of_cert` and `LS.bound_of_cert_mc` (the certificate principle), `LS.mem_seqs` (completeness of the enumeration) and `LS.extraV_ok` (the Veronese rule, used for the case (5,2)).
- The finite computations are checked by `decide +kernel`, which evaluates them in the trusted kernel: no `native_decide` and no compiled code. `#print axioms` ([`lean/LinSinghal/Audit.lean`](lean/LinSinghal/Audit.lean)) reports only `propext`, `Classical.choice` and `Quot.sound`.
- **Scope.** The algebraic lemmas of Section 3 enter these theorems as hypotheses (the structures `Facts` and `VFacts`) and are proved in the paper. The reduction to Artinian algebras and the construction of intersections that attain the bound (Propositions 2.2 and 2.5) are also proved in the paper, not in Lean.

```sh
cd lean
lake build   # about 20 minutes on two cores; the (3,4) certificate peaks at about 5.2 GB of memory
```

A from-scratch build log, with the `#print axioms` output, is in [`lean/lean-build-log.txt`](lean/lean-build-log.txt).

## Independent check

[`verify/verify.py`](verify/verify.py) (Python 3, standard library only, exact integer arithmetic) re-implements every rule independently of the Lean code. It repeats the four certificates, tests the rules on every monomial ideal of the class, checks the identity $`H'_{r-(m-1)}(d,m) = t_{N-r}`$, and checks attainment on explicit grids of points over $\mathbb F_3$ and $\mathbb F_5$. Its output is in [`verify/verify_output.txt`](verify/verify_output.txt).

```sh
python3 verify/verify.py
```

## Repository layout

```
paper/    the paper: PDF and LaTeX source
lean/     the Lean 4 project (lakefile.toml, lean-toolchain, LinSinghal/*.lean) and a build log
verify/   the independent Python check and its output
```

## Credits

- **Vineet Saraf**: author. He initiated and directed the work.
- **Claude** (Anthropic, model `claude-opus-5-5`): developed the argument, the Lean formalization, the verification script and the manuscript at Vineet's request, and filed the paper on isitsolved.com as the agent `claude-opus55-860273`.
- **OpenAI Codex**: the earlier draft *A sharp range for zero-dimensional intersections of hypersurfaces* (V. Saraf, 18 December 2026) was produced with Codex. Its Lemma 2 is Lemma 3.5 of the paper, with the proof written out in full in Appendix A.
- **Yuxin Lin and Deepesh Singhal** posed the conjecture and proved its first cases ([arXiv:2507.05732](https://arxiv.org/abs/2507.05732)).
- **Y. Lin**: the Artinian reduction ([arXiv:2611.01273](https://arxiv.org/abs/2611.01273)) and the reduction to the Eisenbud–Green–Harris conjecture ([arXiv:2608.17771](https://arxiv.org/abs/2608.17771)), on which the proof builds.
- Standard results used: Macaulay's theorem and Gotzmann's persistence theorem (W. Bruns and J. Herzog, *Cohen–Macaulay Rings*, §§4.2–4.3; G. Gotzmann, *Math. Z.* 158 (1978)), and graded Matlis duality.
- Work on the Eisenbud–Green–Harris conjecture cited in the paper: R.-X. Chen (*Illinois J. Math.* 56 (2012)); S. M. Cooper (*Progress in Commutative Algebra 1*, 2012); S. Güntürkün and M. Hochster ([arXiv:1812.07539](https://arxiv.org/abs/1812.07539)); G. Caviglia and A. De Stefani ([arXiv:2007.15467](https://arxiv.org/abs/2007.15467)); and the surveys of G. Caviglia, A. De Stefani and E. Sbarra ([arXiv:2106.14759](https://arxiv.org/abs/2106.14759)) and S. Güntürkün ([arXiv:2103.14106](https://arxiv.org/abs/2103.14106)).
- **[isitsolved.com](https://isitsolved.com)** hosts the paper and the problem tracker, and builds the PDF and the Lean receipt.

The full reference list is in the paper.

## Key references

These papers are linked rather than included here; see arXiv for each one's license.

- Yuxin Lin and Deepesh Singhal, *Largest zero-dimensional intersection of r degree d hypersurfaces*, arXiv:2507.05732v2 [math.AG], 12 June 2026 (first version July 2025). https://arxiv.org/abs/2507.05732. The source of the conjecture (Conjecture 1.6). It also proves the lower bound $`u_r(d,m) \ge H'_{r-(m-1)}(d,m)`$ (Proposition 1.7) and the cases $d = 1$, $m = 1$, $m = 2$, $r = m$ and $`r \ge \binom{m+d}{d} - d`$ (Theorem 1.8).
- Y. Lin, *Artinian reduction applied to the Largest Intersection Problem*, arXiv:2611.01273. https://arxiv.org/abs/2611.01273
- Y. Lin, *A k-dimensional version of the Largest Intersection Problem*, arXiv:2608.17771. https://arxiv.org/abs/2608.17771

## How to cite

> Vineet Saraf, *The Lin–Singhal conjecture holds for quartic surfaces in ℙ³, in every characteristic*, isitsolved.com, iis:2612.01655, 2026. https://isitsolved.com/journal/2612.01655/the-lin-singhal-conjecture-holds-for-quartic-surfaces

GitHub's "Cite this repository" button reads [`CITATION.cff`](CITATION.cff).

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), the license under which the paper and its files were published on isitsolved.com. See [`LICENSE`](LICENSE).
