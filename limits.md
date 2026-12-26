# Wired limits and the stationary addition process

Let $d\ge1$ and fix a finite positive sleep rate $\lambda$. Write $P_D$ for the matrix of simple symmetric walk on the lattice killed on leaving a finite set $D$, and $\pi_D$ for the law on stable bits sampled by starting one active per site and stabilizing. By [Levine and Liang](https://arxiv.org/abs/2110.14008) this is stationary for every single-site addition followed by stabilization. We use matrices acting on measures on the left.

## 1. Static comparison

We recall the mechanism of [ARW-Critical, volume, §2](https://github.com/nitromannitol/ARW-Critical/blob/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a/supplementary/stationary-state/volume.tex), **AI-generated text, unverified**. It already resolves the original qualitative local-limit question. Increasing internal transition probabilities at the expense of killing increases the stationary law in stochastic order. In that proof the derivative in one such direction is the difference of the reward-weighted saturation measure with and without a further addition at the new destination, in that order. The reward counts uses of the outgoing sink edge divided by its probability. This measure belongs to the addition cone, so the derivative is nonnegative on increasing functions. This uses the finite comparison theorem including self-loops on traced networks.

For $U\subset V$ cut all transitions across the boundary of $U$, redirecting those steps to the sink. The two components have product law. In particular $\pi_U$ is stochastically below $\pi_V$ on $U$. On any finite window the probabilities of having ones on specified subsets increase to their suprema over finite domains along **every** exhaustion. Inclusion-exclusion determines the probability of each exact word. The consistent laws give the translation-invariant limit $\pi$.

Here is the quantitative form we use for $d\ge3$. At a single $i\in U\subset V$,
$$
 0\le \pi_V(\eta_i)-\pi_U(\eta_i)
       \le G_V(i,i)-G_U(i,i),\qquad G_D=(I-P_D)^{-1}.              \tag{9}
$$
This is (F3) of [our finite-size argument](https://github.com/JD-AI-Research-Labs/physics-commons-pc5216/blob/23948e055c04b2928d2a3c07117c82264e580966/finite-size.md#1-the-error-at-a-single-site). For clarity, the proof of (9) does not require $d>4$. In both saturations hold one active at $i$ and route every excess arrival there onward. Couple the resulting states off $i$ in order by comparing the traced networks. Use common fresh instructions for the release, first imagining $i$ stays transparent. The number of returns $n$ has mean $G_D(i,i)-1$ because this release is a single jump followed by a stationary trace addition or loss. Stabilize away from $i$ with returns held back, and let $F(k)$ count the returns from the first $k$ outgoing jumps. These numbers increase under the coupling, simultaneously for all $k$, by the arrival representation. Before the transparent release terminates we have $F(k)\ge k$, and the available lone sleep tests for the actual release occur exactly at $0\le k\le n$ with equality. Increasing $F$ cannot create a test at any old index. Thus the growth in conditional occupation probability is at most the growth in $n$. This proves (9).

If $G$ is the free Green kernel, the strong Markov property gives
$$
      0\le G(x,i)-G_U(x,i)
            \le C\,\operatorname{dist}(i,U^c)^{2-d}               \tag{10}
$$
for $x,i\in U$ by [the transient Green estimate](https://www.math.uchicago.edu/~lawler/srwbook.pdf), Theorem 4.3.1. In an ordered coupling the probability of any disagreement in a window $W\subset U$ is therefore at most
$$
                   C\sum_{i\in W}\operatorname{dist}(i,U^c)^{2-d}. \tag{11}
$$
This bounds total variation as well. If the windows have total size $o(r^{d-2})$ and depth at least $r\to\infty$ they may grow or move. With mutually separated hosts the same argument gives a simultaneous comparison to independent windows.

## 2. Finite additions and their local histories

Now take $d\ge3$. By [the extent estimate](extent.md), a single stationary addition on the full lattice terminates almost surely after finitely many jumps. Its output has law $\pi$. Indeed couple $\pi_U$ below $\pi$ and use the same instructions on the two samples. For any fixed large ball about the input site, the bits on this ball and any fixed output window agree with probability tending to one by (11). If the infinite experiment stays inside the ball the two evolutions then agree there, and both are unchanged elsewhere. Increase the ball after passing to the domain limit and use stationarity on $U$. Iteration proves almost sure termination for every finite list, with law $\pi$ after each step. This applies also to countably many successive steps, taking the intersection of the probability-one statements. For independent choices of the input list condition on that list first.

We give a quantitative bound including arrivals and departures in prescribed windows. Use the same stream of per-arrival sleep bits and per-departure directions throughout a list. A stream is read only when needed. After $k>0$ arrivals at $j$, the departure count is $k+\eta_j-\beta_j(k)$ with $\beta_j(k)$ the last sleep bit. It is zero at $k=0$. This is the arrival representation from volume, §2. Both the count and the delivered inputs at every site are monotone in starting bits and domain, for fixed cumulative external inputs. Apply this to each successive prefix. Fresh independent suffixes implement the next operation. In particular a simultaneous stabilization and any ordering of the same additions agree on the final state, by finite abelianness on a containing box once the finite list has terminated.

For a prescribed list of $m$ inputs $x_1,\dots,x_m$ lying in $U$, in the finite process the expected cumulative arrivals and departures at $i$ through step $k$ are both $\sum_{j\le k}G_U(x_j,i)$. This follows from preservation of the initial law in expectation and independent next jump directions. In the infinite experiment the same formula holds with $G$. For the last assertion couple an increasing exhaustion and its limit in order using successive finite monotone couplings, and share the streams. Every finite window of bits eventually agrees almost surely. By the finite extent already proved, so does the entire evolution of a fixed finite list on its visited sites. Monotone convergence gives the expectations. In particular the total number of jumps in one infinite addition has **infinite mean**, since $\sum_i G(x,i)=\infty$.

In the coupling of $U$ with the full lattice, the probability of unequal arrivals or departures at $i$ after prefix $k$ is bounded by the expected sum of the two differences. Combining the preceding identity, (10) and the initial bit comparison yields
$$
 \Pr(\text{any disagreement on }W\text{ through step }m)
       \le C(1+m^2)\sum_{i\in W}\operatorname{dist}(i,U^c)^{2-d}.   \tag{12}
$$
Here we compare all settled bits and cumulative counts on $W$ at each prefix, including the initial bits. The final bit is determined by mass balance at the site. This estimate concerns stabilization histories, with no assertion about equality at a common clock time during activity.

## 3. Two sides for finite-volume avalanche radii

For any finite $U$ containing the origin the probability that a single stationary addition there reaches distance $r$ before killing is at most $p_r$. This follows from the same monotone comparison with the full lattice. A killed outgoing jump to a site at distance $r$ can be counted as reaching that distance. For a lower bound take $D_r\subset U$ and count an exit step from $D_r$ as success. In the standalone $D_r$ let $J$ count losses during a stationary addition at zero. Then
$$
                 \mathbb E J=1,\qquad \mathbb E J^2\le C r^2.
$$
Indeed $J=1+S-S'$ with the initial and final counts identically distributed. Hence $\mathbb E J^2=1+2\operatorname{Cov}(S,J)$. By [the response identities (C1)–(C2)](https://github.com/JD-AI-Research-Labs/physics-commons-pc5216/blob/23948e055c04b2928d2a3c07117c82264e580966/clt.md#1-response-to-a-bounded-derivative) with $q=\mathbf1$ and the identity count test, this covariance is bounded by $\sum_j G_{D_r}(0,j)\le C r^2$ by the exit-time estimate. Those finite identities precede the high-dimensional estimates and use no transience of the free walk. By Cauchy–Schwarz and monotonicity,
$$
       c r^{-2}\le\Pr_{\pi_U}(\text{reach distance }r)
            \le p_r\le C[\log\log(r+e^e)]^{-(d-2)/(d-1)} .
$$
If the convention requires visiting a live site at distance $r$, take $D_{r+1}\subset U$ for the lower bound. The upper bound and the moment statements on the infinite lattice concern $d\ge3$.
