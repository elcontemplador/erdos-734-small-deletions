# Research record

**Erdős #734 · 29 December 2026**

## Question and baseline

The [problem page](https://erdosproblemaday.com/problem/734), [community catalogue](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) and [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/734.lean) concern a choice of nontrivial pairwise balanced designs on all large orders. The maximum multiplicity of a size should be bounded by a constant times the square root of the order. The quantifier over all orders matters.

The [July working report](https://erdosproblemaday.com/report/734) identifies a problem with choosing orders for a proposed construction. The general [restriction theorem by Cinna Davis and OpenAI Codex](https://itsdavis.com/solved-conjectures/results/erdos-block-size-multiplicity/restriction/) already addresses the transfer of a big-O bound. We also checked their [square-window result](https://itsdavis.com/solved-conjectures/results/erdos-block-size-multiplicity/windows/), [limiting profiles](https://itsdavis.com/solved-conjectures/results/erdos-block-size-multiplicity/profiles/) and [overview](https://itsdavis.com/solved-conjectures/results/erdos-block-size-multiplicity/proof/). The overview credits Erdős and Purdy for the classical restriction construction. Recent work on [incidence bounds](https://erdosproblemaday.com/submission/56ghf6) and [restricted constructions](https://erdosproblemaday.com/submission/htufq5) addresses different parts of the question.

## Attempts

* A first idea was to transfer an upper bound from a geometrically dense sequence of orders, using short intervals of original block sizes. The two notes by Davis already obtain that conclusion. No claim is made for it here.
* Directly taking their fixed-fraction deletion estimate does not give a factor tending to one. The binomial profile can concentrate on a single size when few points are removed. A point common to many blocks of one size can then move many blocks together. The example in §8 of [the proof](PROOF.md) illustrates this effect at every scale.
* We protected points with large counts, classified the errors by target size, used the factorial moment with a more precise estimate for the largest sizes, and controlled a random deletion sequence at smaller sizes. Initial estimates used an exponent of $1/100$.
* Two internal adversarial readings raised the issue of very small orders in the deterministic bound. It is now stated for $v\ge12$. Further work grouped adjacent sizes before protecting points and centered the window at the expected retained size. The key estimates are the two incidence inequalities in §2. In one direction they limit the number of protected points and in the other they limit the number of blocks with many protected points. The resulting exponent is $1/8$.
* We checked the finite examples, conditional sampling bound, binomial variation calculation and martingale comparison separately using [audit.py](audit.py). The proof itself works without this program.

## Result and next question

For any nontrivial design, the best possible restriction after deleting a vanishing fraction has maximum size multiplicity at most $1+o(1)$ times the original one. The statement concerns the multiplicative upper bound. A restriction can decrease the maximum. Section 9 also shows how an asymptotic for the sum of the minima over all orders would imply the pointwise asymptotic with its constant.

Can one find a family on a sequence of orders whose ratios tend to one and whose multiplicities are $O(\sqrt v)$? Can the power $1/8$ in the transfer be improved? This note neither constructs the needed family nor rules one out.
