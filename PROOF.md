# Restricting a pairwise balanced design by a vanishing fraction

**elcontemplador · 29 December 2026 · Research draft**

[Erdős problem 734](https://erdosproblemaday.com/problem/734) asks for designs with few repetitions of each block size. This note gives a transfer result. It leaves the construction problem open.

A design $D$ on $v$ points consists of blocks of sizes between $2$ and $v-1$, with every pair of distinct points in exactly one block. Write $m_s$ for the number of blocks of size $s$, $M=M(D)=\max_s m_s$, and $f(v)=\min_D M(D)$. To restrict to $S$, intersect the blocks with $S$ and discard intersections of size below two. We will retain three noncollinear points to keep the design nontrivial.

**Theorem.** There are absolute constants $c,C>0$ such that for every sufficiently large $v$, every such design and every integer $1\le d\le c v$, one can keep exactly $v-d$ points with
$$
 M(D|_S)\le \big(1+C(d/v)^{1/8}\big)M(D). \tag{1}
$$
In particular the multiplier tends to one uniformly for $d=o(v)$. The exponent is chosen for convenience.

**Consequence.** If $v_j$ is strictly increasing with $v_{j+1}/v_j\to1$ and $\limsup_j f(v_j)/\sqrt{v_j}\le A<\infty$, then $\limsup_{n\to\infty} f(n)/\sqrt n\le A$. Take the first $v_j\ge n$ and apply (1) when $v_j>n$. The same implication holds with any fixed power in place of the square root.

The [restriction argument of Cinna Davis and OpenAI Codex](https://itsdavis.com/solved-conjectures/results/erdos-block-size-multiplicity/restriction/) proves $f(n)\le C_\eta f(v)$ for $\eta v\le n\le(1-\eta)v$ and fixed $\eta>0$. See also their [averaging criterion](https://itsdavis.com/solved-conjectures/results/erdos-block-size-multiplicity/windows/). We use the idea of exposing shared points in a factorial moment. To handle small deletion fractions with a leading factor of one we protect high incidences within short intervals of original sizes, then use a martingale for the sizes with few expected deletions. The starting design is arbitrary.

## 1. Two elementary bounds

Write $b$ for the number of blocks. Every point has degree at least two by nontriviality. If $N$ is the incidence matrix with points as rows, $NN^\top$ is the all-ones matrix plus a positive diagonal. Hence $b\ge v$. Pair counting gives
$$
 \sum_{s\ge2}s(s-1)m_s=v(v-1). \tag{2}
$$
At most $v/4$ blocks have size above $\lceil 2\sqrt v\rceil$, so $M\gg\sqrt v$. Splitting (2) at $T=(v^2/M)^{1/3}$ gives $b\ll MT+v^2/T^2$, whence
$$
 b\ll M^{2/3}v^{2/3},\qquad b/M\ll\sqrt v.
$$

Let $r_s(x)$ count blocks of size $s$ through a point $x$. Two blocks meet at most once. Thus
$$
 \sum_x r_s(x)(r_s(x)-1)\le m_s(m_s-1). \tag{3}
$$
We will also use this inequality for an arbitrary collection of blocks, with its cardinality in place of $m_s$.

## 2. Protecting points

Put
$$
 \delta=d/v,\qquad \varepsilon=\delta^{1/8},\qquad L=\log(1/\varepsilon),\qquad
 U=\lceil \varepsilon^{-12}L^4\rceil,\qquad W=\lceil \min(\varepsilon^{-2},\sqrt d)L^3\rceil .
$$
All implicit constants are absolute. It suffices to work for sufficiently small $\varepsilon$. In particular $v\ge \varepsilon^{-8}$ and $M\gg \varepsilon^{-4}$.

Keep a fixed noncollinear triple. Such a triple exists by taking two points of a block and one outside. Split the integer sizes from $2$ through $2U$ into consecutive intervals of $W$ sizes, shortening the last interval if necessary. Let $n_i$ count all blocks with size in interval $i$. In each interval mark the points incident with at least $T_0=M\varepsilon/L^3$ blocks in that interval. Let $H$ consist of all marked points together with our triple.

Fix an interval $i$. Write $q_i$ for the number of points marked in it and $I_i$ for their incidences with its blocks. By pair counting and Cauchy–Schwarz,
$$
 T_0 q_i\le I_i,\qquad
 I_i^2\le n_i\sum_{B\text{ in interval }i}|B\cap H_i|^2
       \le n_i(I_i+q_i^2),
$$
where $H_i$ denotes just the $q_i$ points marked in interval $i$. Indeed any pair of these points appears together at most once. Since $n_i\le WM$,
$$
 \frac{n_i}{T_0^2}\le\frac{WL^6}{M\varepsilon^2}
       \ll \frac{\sqrt d\,L^9}{\sqrt v\,\varepsilon^2}
       =\varepsilon^2 L^9=o(1).
$$
Hence $I_i\le2n_i$ and $q_i\le2n_i/T_0$. Using $\sum n_i\le\min(2UM,b)$ and §1 gives
$$
 |H|\ll \varepsilon^{-1}L^3\min(U,\sqrt v).
$$
In particular $|H|/v\ll \varepsilon^3 L^3$. Delete a uniformly random $d$-set among the other $V=v-|H|$ points. Denote the deletion probability by $\rho=d/V$ and the retention probability by $p=1-\rho$. Then $\delta\le\rho\le2\delta$.

Set aside the following blocks for now.

* Those larger than $v^{5/6}$. There are $O(v^{1/3})$ by (2).
* Those with $h_B=|B\cap H|>D_0=\varepsilon/\rho$.

To count the second group write $m$ for its size and $I$ for the number of its incidences with $H$. This time use the fact that any two blocks meet in at most one point. By Cauchy–Schwarz over the points of $H$ and (3),
$$
 D_0 m\le I,\qquad
 I^2\le |H|(I+m^2)\le |H|I+\frac{|H|}{D_0^2}I^2.
$$
Since $|H|/D_0^2\ll \varepsilon^{13}L^3 U\ll \varepsilon L^7=o(1)$, we get $I\le 2|H|$. Using now the other bound on $|H|$ gives
$$
 m\le 2|H|/D_0\ll \varepsilon^{6}L^3\sqrt v.
$$

Together they cost $o(\varepsilon M)$, even if they all finish at one size. Call all other blocks ordinary. For them
$$
 p^{-h_B}\le\exp(2\rho h_B)\le \exp(2\varepsilon). \tag{4}
$$

## 3. Probability tools

For independent deletion with probability $\rho$ on the $V$ points, conditioning on exactly $d$ deletions gives our model. Any event determined by $u$ of these points has probability under this conditioning at most
$$
 \frac{V+1}{V-u+1}
$$
times its independent probability. To see this, write $b_m(j)$ for the binomial mass at $j$ in $m$ trials with a fixed success probability $a\in(0,1)$, extended by zero off its support, and $B_m=\max_j b_m(j)$. At a mode $j$,
$$
 B_m=\frac{m+1-j}{(m+1)(1-a)}\,b_{m+1}(j)
     =\frac{j+1}{(m+1)a}\,b_{m+1}(j+1).
$$
The smaller of the two prefactors is at most $(m+2)/(m+1)$ by taking their weighted mean. Iterate and use the fact that $d$ is a mode when $a=\rho,m=V$. Given the $u$ bits, the probability of the required remaining count is at most $B_{V-u}$.

For the rest of the proof $b_m(j)$ uses success probability $p$. We need
$$
 \sum_{m\ge0} b_m(j)=1/p,\qquad
 \sum_{m\ge0}|b_m(j)-b_m(j-1)|\ll \frac1{\sqrt{j\rho}}\quad (j\ge1). \tag{5}
$$
The first identity for $j\ge0$ follows from the negative binomial series. For the second, $b_{m+1}(j)-b_m(j)=p(b_m(j-1)-b_m(j))$. The sequence $b_m(j)$ in $m$ is unimodal by its successive ratio, starting and ending at zero for $j\ge1$. Its maximum is $O(1/\sqrt{j\rho})$, since $m\ge j$ on its support and a binomial mass is $O(1/\sqrt{mp(1-p)})$. The last bound also follows by integrating the modulus of $(1-p+p\exp(iu))^m$ on $[-\pi,\pi]$, bounded by $\exp(-2mp(1-p)u^2/\pi^2)$. This proves (5).

## 4. Sizes $t>U$

Let $X_t$ count ordinary blocks ending at size $t$. It is enough to consider $t\le v^{5/6}$. Put $h=\lceil 20 \varepsilon^{-1}\log t\rceil$, so $h<t/2$, $h v^{5/6}=o(v)$ and $h=o(\varepsilon M)$ uniformly. Use $\varepsilon^{-1}<t^{1/12}$ for the first bound and $\varepsilon^{-1}\le v^{1/8}$ for the other two.

Consider an ordered tuple of $h$ distinct ordinary blocks, all of original size at least $t$. First work under independent deletion. Expose all unprotected points shared between tuple members. In each block $B$ expose enough further unprotected points to total $h$ exposed unprotected points there. This is possible since at most $h-1$ of its points are shared and $h_B\le \varepsilon/\rho\le \varepsilon^{-7}$, whereas $t>U$. The remaining random parts are disjoint.

If $a$ of the $h$ exposed points of $B$ are kept, its conditional probability of ending at $t$ is
$$
 b_{s-h-h_B}(t-a-h_B)\le p^{-h_B} b_{s-h}(t-a),\qquad s=|B|.
$$
Indeed, the term on the right before division by $p^{h_B}$ includes the possibility of keeping $h_B$ additional independent points. By (4) we may use the envelope
$$
 w_s=\exp(2\varepsilon)\max_{0\le a\le h}b_{s-h}(t-a).
$$
The joint probability is at most the product of these envelopes, even after averaging over the exposed bits. Exact-size conditioning costs at most a factor two by §3 since the tuple involves at most $h v^{5/6}$ points.

For the sum over original sizes, dominate the maximum by the term at $a=0$ plus the sum of absolute consecutive differences. Equation (5) gives
$$
 \sum_{s\ge t} w_s
 \le \exp(2\varepsilon)\left(\frac1p+O\left(\frac{h}{\sqrt{t\rho}}\right)\right)
 \le 1+4\varepsilon .
$$
Here $h/\sqrt{t\rho}=O(\varepsilon/L)=o(\varepsilon)$ since $\log t/\sqrt t$ decreases in this range. Writing $(x)_h=x(x-1)\cdots(x-h+1)$, expand over the tuples and allow repetitions in the upper sum. Then
$$
 \mathbb E (X_t)_h\le 2\big((1+4\varepsilon)M\big)^h.
$$
If $X_t\ge(1+8\varepsilon)M$, each factor on the left before taking expectation is at least $(1+7\varepsilon)M$. The probability is at most $2\exp(-\varepsilon h)\le2t^{-20}$ for small $\varepsilon$. Its sum over these sizes tends to zero.

## 5. Sizes $2\le t\le U$

First discard two unlikely contributions simultaneously for all these sizes. For a block of size $s$ write $T_B$ for its size after deletion, including sizes zero and one in this notation. Under independent deletion the loss $s-T_B$ on an ordinary block is binomial of mean $\mu_B=\rho(s-h_B)$. We count as errors

* any ordinary block of size $s>2U$ with $T_B\le U$,
* any ordinary block of size $s\le2U$ with $|T_B-ps|>W$.

The first event requires a loss of at least $s/2$ and has probability at most $\exp(-c_1s)$. For the second,
$$
 \mu_B \le \min(2U\rho,d) \le 5 L^4\min(\varepsilon^{-4},d),\qquad
 |\mathbb E T_B-ps|=\rho h_B\le\varepsilon.
$$
The second event therefore requires a deviation from the mean of at least $W/2$. Since $W\ge L^3$ and $\mu_B\le 5 W^2/L^2$, its probability is at most $2\exp(-c_1 L^2)$, with an absolute $c_1>0$. For both estimates one may use
$$
 \Pr(|X-\mu|\ge u)\le 2\exp(-u^2/(4(\mu+u)))
$$
for a binomial of mean $\mu$. Indeed, for $|a|\le1$ the centered exponential moment at $a$ is at most $\exp(\mu(\exp(a)-1-a))\le\exp(\mu a^2)$. Take $a=\pm u/(2(\mu+u))$ and use Markov's inequality. Decrease $c_1$ to absorb a constant factor in the first estimate.

Conditioning costs at most two per block. The expected number of errors is
$$
 O\left(M\sum_{s>2U}\exp(-c_1s)+MU\exp(-c_1 L^2)\right)=o(\varepsilon M).
$$
With probability tending to one the total number is at most $\varepsilon M$.

For a fixed $t$ we need now count only ordinary blocks of sizes
$$
 t\le s\le 2U,\qquad |p s-t|\le W.
$$
Denote this count of blocks ending at $t$ by $Y_t$. For each of these blocks its independent probability is at most $p^{-h_B}b_s(t)$ by the argument of §4. The conditioning factor for a single block is $1+O(v^{-1/6})$. Hence (4) and (5) give
$$
 \mathbb E Y_t\le (1+O(v^{-1/6}))\exp(2\varepsilon)M/p\le (1+4\varepsilon)M .
$$

Before sampling, let $a_x$ count all ordinary blocks in this range of original sizes that contain an unprotected point $x$. Put $A=\max_{x\notin H}a_x$ and $J=\sum_{x\notin H}a_x^2$. The range has at most $5W$ sizes, so it meets at most six intervals of §2. The protection rule and (3) give
$$
 A\le 6M\varepsilon/L^3,\qquad
 J\le (5WM)^2+\sum_{x\notin H}a_x\le (5WM)^2+\sqrt{vJ}.
$$
By $\sqrt{vJ}\le (v+J)/2$ this gives $J\le 2(5WM)^2+v$. Thus
$$
 \delta J/M^2=O(\delta W^2)=O(\varepsilon^4 L^6). \tag{6}
$$

Expose the $d$ deleted points in random order and use the Doob martingale for $Y_t$. At a given step write $g(x)$ for the conditional expectation if the next deleted point is $x$. For two available choices $x,y$, couple the completions by transposing $x,y$. Only blocks incident to one of them can change their indicator, so $|g(x)-g(y)|\le a_x+a_y$. Each martingale increment has absolute value at most $2A$. Its conditional variance is at most $4J/v$ since there are at least $v/2$ choices and the variance is half the mean squared difference for two independent choices.

Take $\theta=L^2/(\varepsilon M)$. For any increment $Z$, $|\theta Z|=O(1/L)\le1$. Using $\exp(u)\le1+u+u^2$ on $[-1,1]$ and conditional mean zero, the conditional exponential moment is at most $\exp(4\theta^2 J/v)$. Iterating and applying (6) gives
$$
 \Pr(Y_t-\mathbb E Y_t\ge \varepsilon M)
 \le\exp(-L^2+4\theta^2\delta J)
 \le\exp(-L^2+O(\varepsilon^2 L^{10})).
$$
Since $\log U=O(L)$, the sum over $t\le U$ is $o(1)$.

## 6. Conclusion

The same exact-size restriction has all the above bounds with probability tending to one as $\delta\to0$. For small sizes add the error count once. For all sizes add back at most $o(\varepsilon M)$ blocks from §2. Thus, for example, $(1+10\varepsilon)M$ suffices for sufficiently small $\delta$. Two original blocks cannot yield the same intersection of size at least two. Every retained pair lies in exactly one of them. The protected triple prevents a block on all the remaining points. This proves (1).

## 7. A deterministic estimate for very few deletions

For $v\ge12$ and $1\le d\le v/2$ there is also a short bound. Let $H_d=\sum_{j=1}^d 1/j$ and $R=1+2\sqrt{Mb/v}$. By (3), summed over the sizes, fewer than $v/4$ points have $r_s(x)>R$ for some $s$. Delete any $d$ of the other points outside a fixed noncollinear triple. An original block that moves from $t+j$ to $t$ uses $j$ deletions, each one on at most $R$ blocks of that original size. Consequently the restricted multiplicity is at most
$$
 M+d R H_d\ \le\ M\left(1+O\left(\frac{d\log(2d)}{(Mv)^{1/6}}\right)\right).
$$
Indeed $b\ll M^{2/3}v^{2/3}$ by splitting at $(v^2/M)^{1/3}$ in (2), and $M\gg\sqrt v$. In particular the relative error for one deletion is $O(v^{-1/4})$.

## 8. Why the choice of points matters

For arbitrarily large orders, deleting one **specified** point can increase the maximum multiplicity by a factor $3/2$. Here is a family found during adversarial review.

Take $v=5^{2^k}$, $k\ge1$, and distinguish a point $x$. Start with an affine plane of order $\sqrt v$. Keep all its lines missing $x$. On each line through $x$ of size exceeding five replace that line by an affine plane on its points, keeping its lines missing $x$ and repeating on the others. All required orders are powers of five, so the planes can be taken over the corresponding finite fields. Replacement preserves unique pair coverage.

At each stage the point sets of the planes of order $q$ partition the points other than $x$ once their common point $x$ is removed. Thus there are $(v-1)/(q^2-1)$ planes of this order. Each contributes $q^2-1$ lines missing $x$, of size $q$. The resulting sizes $q$ range from $\sqrt v$ down to five, each with multiplicity $v-1$.

There remain $(v-1)/4$ five-point lines through $x$. In each $\{x,a,b,c,d\}$ take the triples $\{x,a,b\}$ and $\{x,c,d\}$ together with the four pairs between $\{a,b\}$ and $\{c,d\}$. Now $m_2=v-1$, $m_3=(v-1)/2$ and $M=v-1$. Deleting $x$ changes every triple to a new pair and leaves the other blocks untouched. The new multiplicity at size two is $3(v-1)/2$. For sufficiently large $v$, the protection in §2 includes $x$ even when $d=1$.

This example addresses arbitrary deletions. The theorem chooses which points to delete. Run [audit.py](audit.py) to check the cases $v=25$ and $625$ by enumerating every pair and all possible single deletions.

## 9. A consequence for averages

If $\sum_{n=3}^N f(n)=(B+o(1))N^{3/2}$ for some finite $B$, then $f(N)=(3B/2+o(1))\sqrt N$. To see this, fix $0<\lambda<c$ and write $K=1+C\lambda^{1/8}$. On $[(1-\lambda)N,N]$ we have $f(n)\le K f(N)$, by (1) at $v=N$. On $[N,(1+\lambda)N]$ we have $f(n)\ge f(N)/K$, by (1) at $v=n$. Average on each of the two integer intervals. The assumed summatory formula gives
$$
 \frac{B(1-(1-\lambda)^{3/2})}{\lambda K}
 \le \liminf \frac{f(N)}{\sqrt N}
 \le \limsup \frac{f(N)}{\sqrt N}
 \le \frac{KB((1+\lambda)^{3/2}-1)}{\lambda}.
$$
Take $\lambda\downarrow0$. The converse follows by summation. Thus proving a leading asymptotic for the summatory function suffices for the pointwise one. Neither asymptotic is assumed in (1).
