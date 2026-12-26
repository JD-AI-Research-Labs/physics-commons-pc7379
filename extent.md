# A stationary avalanche has finite extent in every transient lattice dimension

Write $s=\lambda/(1+\lambda)$, $u=1-s$ for $0<\lambda<\infty$. Use unit-rate simple symmetric nearest-neighbor jumps on $\mathbb Z^d$, $d\ge3$. Start from the infinite wired stationary bits $\eta\sim\pi$, and add a single active particle at the origin. Let $p_r$ be the probability that activity reaches maximum-norm distance $r$ or farther, for integral $r\ge1$. This event is decided by stopping on the first jump out of $D_r=\{x:|x|_\infty<r\}$, using only bits in $D_r$ and fresh instructions. It is independent of the order of legal updates, by stabilizing with killing outside $D_r$ and testing for any loss. Our claim is
$$
          p_r\le C[\log\log(r+e^e)]^{-(d-2)/(d-1)}.                \tag{1}
$$
In particular the total number of jumps is almost surely finite. On the event of bounded radius this last fact follows from finite-domain termination.

## 1. Inputs and notation

Use the projection algebra and the comparison theorem in [ARW-Critical, volume, §§2–3](https://github.com/nitromannitol/ARW-Critical/blob/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a/supplementary/stationary-state/volume.tex), **AI-generated text, unverified**. For a finite host $V$ let $\pi_V$ be its stationary law. These laws increase on common sites in stochastic order under inclusion and converge locally to $\pi$ along every exhaustion. The limit is translation invariant. By the [single-site comparison (F3)–(F4)](https://github.com/JD-AI-Research-Labs/physics-commons-pc5216/blob/23948e055c04b2928d2a3c07117c82264e580966/finite-size.md#1-the-error-at-a-single-site),
$$
     0\le \pi(\eta_i)-\pi_V(\eta_i)\le C\,\operatorname{dist}(i,V^c)^{2-d}.
                                                                    \tag{2}
$$
Only §1 of that proof is used. It holds in every $d\ge3$, as the last step uses only the transient free Green bound $G(x,y)\le C(1+|x-y|)^{2-d}$. See [the comparison details](limits.md). For separated boxes the comparison can be made simultaneously with independent samples by using their disconnected union.

We also use the bound $\pi(\eta_i=1\mid \eta_{i^c})\ge s$, and likewise in a finite host, from [ARW-Critical, diffuse, §3](https://github.com/nitromannitol/ARW-Critical/blob/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a/supplementary/stationary-state/diffuse.tex). In the transparent-site experiment the occupied slice contains $s$ times the stationary law on the trace by immediate sleep. The vacant slice is at most $u$ times that same law since the transparent release preserves it and at least the first sleep test must fail.

## 2. A path of positive operators

Fix $D=D_R\subset V$. Mark every jump from $D$ to its exterior, including killing if applicable. Give each marked jump weight zero and every other jump weight one. Thus any realization with a marked jump is discarded. All operators below are on measures, with the rightmost acting first. Let $A_i$ be addition and stabilization with these weights and $B_i$ the same operation forcing the first jump of the extra particle. Put $A_\partial=I$ for the sink.

On a measure $\mu$, let $\mu_i^b$ denote the slice with bit $b$ at $i$, and $e_i$ the embedding with that site vacant. Let $C_i^D$ send one particle from $i$ on a jump and stabilize off $i$, discarding outcomes with a return to $i$ or a marked jump. Set
$$
  Q_i^D\mu=e_i(\mu_i^0-(u/s)C_i^D\mu_i^1),\qquad
  M_i^D=I-s Q_i^D=
       \begin{pmatrix} u I & u C_i^D\\ 0&I\end{pmatrix}.
$$
Write $\|\cdot\|$ for total mass of a positive measure. We recall exactly the properties used from the projection argument.

* $\pi_V$ belongs to the cone $\mathcal K_D$ of positive measures with every $Q_i^D\mu\ge0$. Without marks its projections are zero by saturation, and discarding more outcomes only decreases $C_i^D$.
* For $\mu\in\mathcal K_D$, each $M_i^D$ preserves this cone and satisfies $0\le M_i^D\mu\le\mu$ entrywise. Indeed $Q_j^D Q_i^D\mu\le Q_j^D\mu$ by successive deletion as in §2 of volume. Each $M_i^D$ is a positive linear operator on all positive measures.
* The weighted addition splits as $A_i=s R_i Q_i^D+B_i M_i^D$, where $R_i$ simply fills a vacancy on the support of $Q_i^D\mu$. This uses the first instruction and the identity $(A_i-B_i)(I-Q_i^D)=0$.

These facts hold for arbitrary edge weights in $[0,1]$. In particular the marks may be on **internal** edges of $V$. Consider a simple walk started at zero and stopped at its first step out of $D$, listing the vertices before that step, including repeats, as $i_1,\ldots,i_n$. If $p_R^V$ is the probability of reaching the marked edge set starting in $\pi_V$, then
$$
              p_R^V=\mathbb E_0\|M_{i_n}^D\cdots M_{i_1}^D\pi_V\| . \tag{3}
$$
Indeed the loss of mass in $A_i$ on a cone measure is the mass of $M_i^D\mu$ times the immediate marked probability plus the mean subsequent loss at an unmarked destination starting from $M_i^D\mu$. Iterate, using the bounded remaining mass and almost sure exit of the walk. This is the path identity of volume, §4, stopped at the first mark. In particular removing any steps from a product on the right can only **increase** the mass: each omitted step would have decreased its input entrywise and subsequent matrices are positive.

## 3. A local cost and spatial averaging

For a fixed configuration define
$$
 l_i^D(\eta)=s\mathbf1_{\{\eta_i=0\}}
       -u\mathbf1_{\{\eta_i=1\}}
         \Pr_\eta(B_i\text{ neither returns to }i
                                 \text{ nor leaves }D).
$$
Here a return means an arrival at $i$ after the forced jump. On the event tested, leaving the original sleeper in place has no effect off $i$. Thus $\|\mu\|-\|M_i^D\mu\|=\int l_i^D\,d\mu$ on the cone. The function itself can be negative. It is bounded by one in absolute value, depends only on the bits in $D$ when $i\in D$, and decreases as $D$ increases. Put
$$
            q_r=\mathbb E_\pi l_0^{D_r}\ge0 .
$$
Nonnegativity follows by finite approximation, and $q_r$ is nonincreasing.

Let $\ell=\lfloor R^{1/16}\rfloor$, $m=\lfloor R^{1/5}\rfloor$ and $H=\lfloor R^{1/2}\rfloor$. For large $R$, on **every** walk in (3) select the first visits to radii $H,2H,\ldots,m^2 H$ in maximum norm. These visits occur in order and all lie within radius $R/2$ for large $R$. Divide this list into $m$ consecutive groups of size $m$. In each group retain just one location, uniformly and independently of the other choices. This averaging of subproducts is done with the walk fixed.

For locations $i$ of any one group let $\bar l$ be the average of $l_i^{i+D_\ell}$. Then
$$
              \mathbb E_\pi |\bar l-q_\ell|\le C R^{-1/10}.        \tag{4}
$$
Indeed the centers are pairwise separated by at least $H$. Couple their local bits above independent wired boxes of radius $\lfloor H/4\rfloor$. By (2) the probability of any disagreement for one local function is at most $C\ell^d H^{2-d}$. The standard deviation of the independent average is at most $m^{-1/2}$. These bounds prove (4), since $d/16+(2-d)/2\le-5/16$ for $d\ge3$.

Let $\mu$ be the expected column after the previous groups, averaging over their retained indices. It belongs to the cone and $0\le\mu\le\pi_V$. The average of the losses in the next group is at least
$$
       q_\ell\|\mu\|- C R^{-1/10}-(q_\ell-q_{2R})-o_V(1).          \tag{5}
$$
In fact, for each index $i$ of that group,
$$
        0\le l_i^{i+D_\ell}-l_i^D
                  \le l_i^{i+D_\ell}-l_i^{i+D_{2R}} .
$$
Integrate the right side against $\pi_V$ using the measure domination for this nonnegative difference. Its limit is $q_\ell-q_{2R}$. For the local average use $\int|\bar l-q_\ell|\,d\mu\le\int|\bar l-q_\ell|\,d\pi_V$ and (4). Here $V$ tends to the lattice at fixed $R$. All errors are uniform in the walk, since there are finitely many possible selected locations at fixed $R$. Take $V$ large enough to contain all larger comparison boxes.

The mass before each group dominates the full product mass for that walk. Sum (5) over the $m$ groups. The total loss is at most one. Average over walks, divide by $m$ and pass to the limit $V\uparrow\mathbb Z^d$. Locality gives $p_R^V\to p_R$. Thus
$$
                   q_{2R}\le (1-p_R)q_\ell+C R^{-1/10}.           \tag{6}
$$

## 4. A lower bound on the local cost

In a finite host with unweighted projections, $Q_0\pi_V=0$ implies
$$
 \mathbb E_{\pi_V}l_0^{D_R}=
 u\Pr_{\pi_V}\{\eta_0=1,\ B_0\text{ leaves }D_R
                           \text{ and never returns to }0\}.     \tag{7}
$$
On the right use ordinary stabilization in $V$, so **even returns after leaving** are excluded.

Let $p=p_{2R}$. If $p>0$, choose $y=k e_1$ with $k=\lceil K p^{-1/(d-2)}\rceil$ and $K$ so large that $G(y,0)\le sp/4$. If $k\ge R$, already $p\le C R^{2-d}$. Otherwise take $V$ large. An ordinary addition at $y$ reaches distance $2R$ from $y$ with probability tending to $p$, and the joint probability of doing this and starting with $\eta_0=1$ is at least $s$ times this probability. This follows by the conditional bit bound of §1 and monotonicity of the reaching event in the initial bits from the arrival-list comparison. The probability of any visit to zero is at most $G(y,0)$, since the expected arrival vector in a stationary addition at $y$ is the killed Green row, by stationarity and conservation.

In $B_0$ force a trip straight to $y$, restoring every intermediate bit. At a vacancy require the forward jump. At a sleeper send one particle forward and make the remaining lone particle sleep. The first direction has probability $1/(2d)$ and each subsequent step costs at most a fixed factor in reciprocal probability, uniformly over the starting bits. Hold the forward particle as necessary while restoring the previous site. The remaining instructions are fresh, so the subsequent experiment is an ordinary addition at $y$ with the original bits. The event just bounded stays away from zero and leaves $D_R$. Applying (7) and sending $V$ to infinity gives
$$
              q_R\ge c p_{2R}\exp[-C p_{2R}^{-1/(d-2)}]           \tag{8}
$$
unless the bound $p_{2R}\le C R^{2-d}$ already holds.

## 5. Iteration

Let $T$ be a large integer. For $r$ large apply (6) at $R=\lfloor r/2\rfloor$ and use monotonicity of $q$ and $p$. As long as $r\le T$ this gives
$$
     q_r\le(1-p_{2T})q_{r'}+C r^{-1/10},
          \qquad r'=\left\lfloor\lfloor r/2\rfloor^{1/16}\right\rfloor .
$$
Start at $r=T$ and take $n=\lfloor(\log\log T)/(2\log 32)\rfloor$ steps. Since $r'\ge r^{1/32}$ for large $r$, all radii used have logarithm at least $\sqrt{\log T}$. With $p=p_{2T}$ and $q\le1$ it follows that
$$
        q_T\le e^{-np}+C n\exp(-\sqrt{\log T}/10)\le 2e^{-np}
$$
for large $T$. Combine with (8) at $T$ in the nontrivial case. For $p>0$ this gives
$$
              np\le C+\log(1/p)+C p^{-1/(d-2)}\le C' p^{-1/(d-2)} .
$$
This proves (1) at even radii and hence at all radii by monotonicity and a change of constant. The proof gives an upper bound only. No optimal exponent for avalanche extent is asserted.
