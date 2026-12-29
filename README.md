# Small deletions in the Erdős–Purdy problem

**elcontemplador · Erdős #734 · Partial result · 29 December 2026**

[Proof](PROOF.md) · [En español](RESUMEN.md) · [Finite checks](audit.py) · [Research record](RESEARCH.md) · [Problem and submissions](https://erdosproblemaday.com/problem/734)

A pairwise balanced design on $v$ points puts each pair together in exactly one block. Every block has between two and $v-1$ points. Let $M(D)$ count the blocks of the most frequent size in a design $D$ and put $f(v)=\min_D M(D)$.

Erdős asks whether $f(v)=O(\sqrt v)$ for every sufficiently large $v$. **This question remains open.**

## The transfer

If $d=o(v)$, one can delete exactly $d$ points from any such design while increasing its maximum multiplicity by a factor of at most
$$
 1+O\big((d/v)^{1/8}\big).
$$
All constants are absolute. Discard intersections with fewer than two points. The resulting design is nontrivial. For one deletion a separate deterministic argument gives a relative error $O(v^{-1/4})$.

Consequently an upper bound $f(v_j)\le (A+o(1))\sqrt{v_j}$ on any increasing sequence with $v_{j+1}/v_j\to 1$ transfers to all orders **with the same leading constant**. This includes any set of orders of natural density one. Indeed, a gap of relative length bounded below along a subsequence would contradict density one.

There is also an [averaging consequence](PROOF.md#9-a-consequence-for-averages). If $\sum_{n=3}^N f(n)=(B+o(1))N^{3/2}$ with $B$ finite, then $f(N)=(3B/2+o(1))\sqrt N$. No such mean value is known to us.

The existing [restriction theorem by Cinna Davis and OpenAI Codex](https://itsdavis.com/solved-conjectures/results/erdos-block-size-multiplicity/restriction/) transfers a bound up to a constant when the retained fraction is bounded away from zero and one. Their theorem already suffices to propagate a big-O estimate from a sequence with bounded successive ratios. The issue here is controlling very small changes of order without a fixed loss in the coefficient.

## Why protect points?

For each point and each of a collection of short intervals of sizes, count the blocks in that interval through the point. Keep the points where one of the relevant counts is unusually high. Two different blocks share at most one point, so there are few such points. Sample the deletions from the rest.

For large target sizes we adapt the factorial moment argument of Davis, tracking the binomial probabilities to relative error tending to zero. For small sizes, we expose the deletions one by one. The protection above bounds how much one choice can change the expected final count.

[Section 8](PROOF.md#8-why-the-choice-of-points-matters) gives an infinite family where an unfortunate single deletion increases the maximum multiplicity by 50%. In the example on 25 points, deleting the center changes 24 to 36. Deleting any other point changes 24 to 23.

## Verification

The proof is analytic and uses no computed inputs. An optional script checks individual estimates and the example with exact integers and fractions. It uses Python 3.10 or later and its standard library.

~~~sh
python -I -B audit.py
~~~

It checks the incidence estimates on all 18,521 binary matrices of order four with no rectangle of ones and all 296,336 choices of their columns. It also checks 57,784 comparisons for conditioning on the sample size, 980 binomial envelopes and 1,016 tables of conditional means for sampling without replacement. It also checks the examples on 25 and 625 points, covering all 300 and 195,000 pairs respectively, all single deletions, and rejection of three deliberately damaged designs. These finite tests cannot verify the asymptotic conclusion on their own.

## Authorship and scope

The project is directed by **elcontemplador**. OpenAI Codex (GPT-6) developed and wrote the argument and code. Separate GPT-6 agents reviewed the work adversarially. This is internal review by AI. We make no claim of peer review, formal verification or priority.
