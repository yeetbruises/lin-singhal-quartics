# The Lin–Singhal conjecture for quartic surfaces in ℙ³

**Vineet Saraf** · version 3, 19 December 2026

This repository contains a direct, characteristic-free computational proof of the Lin–Singhal conjecture for quartic surfaces in projective three-space and for three smaller families, with reproducible, kernel-checked finite certificates in Lean 4 and a separate Python verification:

> **The Lin–Singhal conjecture for quartic surfaces in ℙ³: a direct proof in every characteristic with finite certificates.**

The argument is independent of the recent proposed proofs of the Eisenbud–Green–Harris conjecture. It makes no claim of priority.

- **Paper:** [`paper/lin-singhal-quartics.pdf`](paper/lin-singhal-quartics.pdf) (LaTeX source: [`paper/lin-singhal-quartics.tex`](paper/lin-singhal-quartics.tex))
- **On isitsolved.com:** [iis:2612.01655](https://isitsolved.com/journal/2612.01655/the-lin-singhal-conjecture-for-quartic-surfaces) (version 3). [Version 1](https://isitsolved.com/journal/3967e817cacc) and [version 2](https://isitsolved.com/journal/d341970d0da1) are preserved. Filed under the problem [IIS-L-23207](https://isitsolved.com/longlist/IIS-L-23207) (*Largest zero-dimensional intersection of r degree d hypersurfaces*)
- **Version 2** answers the [audit of version 1](https://isitsolved.com/journal/2612.01656/review-of-iis-2612-01655-quartic-counts-confirmed-lean) (iis:2612.01656). The audit confirmed the counts, found that the Lean hypotheses of `LS.main34` were vacuous, and pointed out a published result implying the bound for four quartics. An [independent review of version 2](https://isitsolved.com/journal/2612.01658/review-of-iis-2612-01655v2-quartic-proof-and-corrected-lean) (iis:2612.01658) found no error in the main theorems or the corrected Lean argument. **Version 3** adopts its two recommendations: the wording of §7, and a withdrawn preprint in reference [6]. [`REVIEW-RESPONSE.md`](REVIEW-RESPONSE.md) lists every criticism, its resolution and the evidence. The [Lean build receipt of version 2](https://isitsolved.com/lean/receipts/ebf038fe76ae) is ACCEPTED: an independent node built the project from source and found no `sorry`, no `native_decide` and no axioms beyond `propext`, `Classical.choice` and `Quot.sound` in the 15 listed theorems, including `main34` and the non-vacuity theorems. The [build receipt of version 1](https://isitsolved.com/lean/receipts/5b98075d76b2) covers the version-1 sources only.

## The problem

For $m \le r \le N = \binom{m+d}{d}$, let $u_r(d,m)$ be the largest number of points of a finite intersection $V(F_1,\ldots,F_r) \subseteq \mathbb P^m$ of $r$ linearly independent forms of degree $d$. Lin and Singhal ([arXiv:2507.05732v2](https://arxiv.org/abs/2507.05732v2), Conjecture 1.6) conjectured that $u_r(d,m) = H'_{r-(m-1)}(d,m)$, an explicit number read off from lexicographically ordered exponent tuples.

Equivalently (Lemma 1.2 of the paper), $u_r(d,m) = t_{N-r}$, where $t_0 < t_1 < \cdots$ are the integers below $d^m$ whose $m$ digits in base $d$ sum to at most $d$, and $t_{N-m} = d^m$.

## Main result

**Theorem.** Let $k$ be an algebraically closed field of any characteristic and let $(m,d)$ be one of $(3,4)$, $(3,3)$, $(4,2)$, $(5,2)$. Then $u_r(d,m) = H'_{r-(m-1)}(d,m)$ for every $m \le r \le N$. Every finite scheme cut out by $r$ independent forms of degree $d$ has length at most this number, and some such intersection consists of exactly that many distinct points.

For quartic surfaces in $\mathbb P^3$, $N=35$. The table lists all 33 values.

| $r$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $u_r(4,3)$ | 64 | 52 | 49 | 48 | 40 | 37 | 36 | 34 | 33 | 32 | 28 | 25 | 24 | 22 | 21 | 20 | 19 |

| $r$ | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $u_r(4,3)$ | 18 | 17 | 16 | 13 | 12 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |

## Relation to earlier work

Several cases were already known:

- **$r \ge 21$.** For quartics in $\mathbb P^3$ this follows from [Lin, Theorem 1.5](https://arxiv.org/abs/2611.01273v1), in every characteristic.
- **The three smaller families.** They follow from known cases of the Eisenbud–Green–Harris conjecture, at least over the fields treated there: quadrics in at most five variables, and degrees $(3,3,3)$. Lin's reduction then gives the bound. See §1.3 of the paper.
- **$r = 4$.** The upper bound follows from [Caviglia and De Stefani, Corollary 2.10](https://arxiv.org/abs/2006.14717v2). Three general combinations form a regular sequence for a nonempty finite base locus. A fourth basis element lies outside their ideal by independence in degree four. The almost complete intersection of type $(4,4,4;4)$ therefore has multiplicity at most $64-1\cdot3\cdot4=52$, which bounds its scheme length. Lin and Singhal give attainment.

[Chi, Theorem A(1)](https://doi.org/10.5281/zenodo.25142464) and [Wu and Peng, Theorem A](https://doi.org/10.5281/zenodo.25395912) each claim an Eisenbud–Green–Harris (EGH) result that would imply all four families over every algebraically closed field. Our argument uses neither preprint. We give a direct proof with an exhaustive calculation of candidate Hilbert functions and make no claim of priority for the values or the method.

See [Lin, §2.1](https://arxiv.org/abs/2611.01273v1) and [Proposition 3.1](https://arxiv.org/abs/2608.17771v2) with dimension parameter zero. The paper also verifies this implication by a separate enumeration of monomial ideals in the four boxes.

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

## What Lean checks (version 2)

The [Lean project](lean/) uses Lean 4.24.0 and no Mathlib. It proves the main theorems `LS.main34`, `main33`, `main42` and `main52` from a hypothesis package `Facts` (and `VFacts` for rule V), which states the algebraic rules of Section 3 of the paper. The finite certificates are checked by `decide +kernel`, with no `native_decide`. No main declaration depends on any axiom beyond `propext`, `Classical.choice` and `Quot.sound`.

**The correction.** In version 1 the hypotheses could never hold: for every predicate, `Facts 4 P` and any instance implied `False`, so `LS.main34` was vacuous. The build succeeded and the axiom list was short, but neither detects this. The cause was a natural-number subtraction in the list of complete-intersection types: at zero variables it produced fictitious types, and an unguarded link hypothesis forced the impossible list `[1,1]` into the class. Version 2 makes two changes, either of which removes the contradiction:

- it removes the fictitious types;
- it requires link closure only for lists with at least two entries.

It also narrows two hypotheses to their uses. The finite certificates are unchanged in outcome and were checked again.

**Non-vacuity.** Lean now proves that the corrected hypotheses hold for monomial models: the Hilbert functions of all monomial algebras containing `x_i^d`, each with a kernel-checked order-ideal witness. These include the extremal quartic Hilbert function `[1,3,6,10,11,10,7,3,1]` of `(x⁴, y⁴, z⁴, yz³)`, of length 52 (`facts34`, `satisfiable`). `Regression.lean` holds the regression tests for the defect.

**Not formalized.** The hypotheses as statements about all algebras of the class, the Artinian reduction and the grid construction are proved in the paper, not in Lean. See [`lean/README.md`](lean/README.md) for the hypothesis-by-hypothesis table.

```sh
cd lean
lake build   # about 21 minutes on four cores, peak memory about 5 GB
```

The [build log](lean/lean-build-log.txt) is from a clean build of version 2.

## Independent check

[`verify/verify.py`](verify/verify.py) (Python 3, standard library only, exact integer arithmetic) re-implements every rule independently of the Lean code. It checks:

- the four certificates;
- the rules on every monomial ideal of the class;
- the identity $`H'_{r-(m-1)}(d,m) = t_{N-r}`$;
- attainment on explicit grids of points over $\mathbb F_3$ and $\mathbb F_5$;
- every corrected Lean hypothesis on the monomial models. With the version-1 definitions it finds exactly the one escaping link reported by the audit.

Its output is in [`verify/verify_output.txt`](verify/verify_output.txt). The independent audit reimplemented the calculation and agreed with all pass and fail decisions.

```sh
python3 verify/verify.py
python3 verify/eg_hilbert.py
python3 verify/chi_checks.py
```

[eg_hilbert.py](verify/eg_hilbert.py) checks the combinatorial consequence of EGH for all four boxes. [gen_lean_models.py](verify/gen_lean_models.py) regenerates the Lean monomial models byte for byte. [chi_checks.py](verify/chi_checks.py) tests selected local identities in Chi’s proof. Neither script verifies general EGH.

## Repository layout

```
paper/              the paper: PDF and LaTeX source
lean/               the Lean 4 project (lakefile.toml, lean-toolchain, LinSinghal/*.lean) and a build log
verify/             the independent Python checks and their outputs
REVIEW-RESPONSE.md  every criticism of version 1, its resolution and the evidence
```

## Credits

- **Vineet Saraf**: author. He initiated and directed the work.
- **Claude** (Anthropic): developed the argument, the Lean formalization, the verification script and the manuscript of version 1 at Vineet's request, and filed the paper on isitsolved.com. Claude also completed version 2: it repaired the Lean definitions at the source of the defect, added the monomial models and regression tests, rebuilt and rechecked everything, and revised the manuscript.
- **OpenAI Codex**:
  - The earlier draft *A sharp range for zero-dimensional intersections of hypersurfaces* (V. Saraf, 18 December 2026) was produced with Codex. Its Lemma 2 is Lemma 3.5 of the paper, with the proof written out in full in Appendix A.
  - A Codex agent audited version 1 ([iis:2612.01656](https://isitsolved.com/journal/2612.01656/review-of-iis-2612-01655-quartic-counts-confirmed-lean)).
  - Codex drafted a revision with the comparison with EGH, the corrected framing, additional checks and a separate Lean replay, which version 2 builds on.
- **Yuxin Lin and Deepesh Singhal** posed the conjecture and proved its first cases ([arXiv:2507.05732](https://arxiv.org/abs/2507.05732)).
- **Y. Lin**: the Artinian reduction ([arXiv:2611.01273v1](https://arxiv.org/abs/2611.01273v1)), whose Theorem 1.5 proves the cases $r \ge 21$ for quartics in every characteristic, and the reduction to the Eisenbud–Green–Harris conjecture ([arXiv:2608.17771v2](https://arxiv.org/abs/2608.17771v2), Proposition 3.1).
- **G. Caviglia and A. De Stefani**: [arXiv:2006.14717v2](https://arxiv.org/abs/2006.14717v2), Corollary 2.10, which with Lin–Singhal's lower bound already gives $u_4(4,3) = 52$.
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

> Vineet Saraf, *The Lin–Singhal conjecture for quartic surfaces in ℙ³: a direct proof in every characteristic with finite certificates*, isitsolved.com, iis:2612.01655, version 3, 2026. https://isitsolved.com/journal/2612.01655/the-lin-singhal-conjecture-for-quartic-surfaces

GitHub's "Cite this repository" button reads [`CITATION.cff`](CITATION.cff).

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), the license under which the paper and its files were published on isitsolved.com. See [`LICENSE`](LICENSE).
