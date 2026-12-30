# A return experiment and a converse for arbitrary shot protocols

## One period already contains the signal

Prepare a system and a reference in the maximally entangled state

```math
 |\Phi\rangle=d^{-1/2}\sum_{j=1}^d|j\rangle|j\rangle,\qquad A=U\otimes I .
```

Projecting $`A|\Phi\rangle`$ back onto the input has success probability $`p=|\mathrm{Tr}\,U|^2/d^2`$, the normalized spectral form factor at one period. For independent phases the mean of the squared trace is d by cancellation of cross terms. Under CUE the mean is one. Indeed independent row phases cancel cross terms in the Haar average, and each diagonal entry has mean squared modulus $`1/d`$.

For fixed U write $`\sin\theta=\sqrt p`$ with $`0\le\theta\le\pi/2`$. Let $`S=I-2|\Phi\rangle\langle\Phi|`$. Starting from $`A|\Phi\rangle`$, apply $`-ASA^\dagger S`$ a total of $`(m-1)/2`$ times, for odd m. Each iteration uses one backward and one forward period. In coordinates along the projected and orthogonal components, with phases absorbed into the basis, the initial vector is $`(\sin\theta,\cos\theta)`$. The two reflections advance its angle by $`2\theta`$. Thus the return probability after m calls is

```math
 p_m(U)=\sin^2(m\theta).
```

The endpoint cases follow directly. This is amplitude amplification with a known initial state and a known success projector.

## Repetitions on the same drive

A mean return probability alone would leave open the possibility that a few drives account for almost all returns. For independent phases, the real and imaginary parts of a unit phasor have zero means and covariance matrix $`I_2/2`$. The two-dimensional central limit theorem implies that $`|\mathrm{Tr}\,U|^2/d`$ converges in law to an exponential variable of mean one. With $`a=1/10`$ and $`b=3`$, the event

```math
 a\sqrt d\le|\mathrm{Tr}\,U|\le b\sqrt d
```

has limiting probability $`e^{-a^2}-e^{-b^2}>0.98`$. Its probability therefore exceeds 0.97 for all sufficiently large d.

Take the largest odd integer $`m\le\min\{L,\sqrt d/(4b)\}`$. For sufficiently large d this is of order $`\min\{L,\sqrt d\}`$ uniformly in L. On the event above, $`\arcsin u\le 2u`$ for $`u=|\mathrm{Tr}\,U|/d\le1/2`$, so $`m\theta\le1/2`$. This avoids rotating past the signal. The chord bound on sine gives

```math
 p_m(U)\ge \frac{4a^2m^2}{\pi^2 d}.
```

Use $`R=\lceil C d/m^2\rceil`$ fresh shots on this drive and report independent phases if any return occurs. Conditional on U the shots are independent. The probability of missing the independent law is at most

```math
 \mathbb E_{\mathrm{ind}}[(1-p_m(U))^R]\le 0.03+\exp(-4a^2 C/\pi^2).
```

Under CUE the inequality $`|\sin(m\theta)|\le m\sin\theta`$ and the trace moment yield a false alarm probability at most $`R m^2/d^2=O(1/d)`$. For example, $`C=1000`$ works asymptotically. The total cost is $`Rm=O(\max\{\sqrt d,d/L\})`$.

In dimension two with one period per shot, the phase gap is uniform for the independent law. The return probability is the squared cosine of half that gap in radians. The probability of two misses is $`3/8`$ for one fixed drive averaged over draws, compared with $`1/4`$ if the drive were redrawn between shots. Averaging at the correct stage matters even in this small example.

## Matching two spectra

For the converse we need a joint draw $`(U,V)`$ with the two specified marginal laws and small expected squared distance in operator norm. Sort each list of phase fractions relative to the same cut at zero. If F is the empirical distribution function and

```math
 K=\sup_{0\le x\le1}|F(x)-x|,
```

then $`|x_{(j)}-j/d|\le K`$ for $`1\le j\le d`$ almost surely, since there are no ties. For the independent list, the Dvoretzky–Kiefer–Wolfowitz inequality gives $`\Pr(K>s)\le 2e^{-2ds^2}`$. Integrating the tail gives $`\mathbb E K^2\le 1/d`$.

The CUE list is more rigid. Here is the count estimate in the normalization of the model. For an interval I let $`N_I`$ count its phases and define

```math
 M_{jk}=\int_I e^{2\pi i(j-k)x}\,dx,\qquad 0\le j,k\lt d .
```

M is a positive contraction by Fourier orthogonality on the full circle. In the squared Vandermonde determinant, multiply the weight of each point x by $`1+(z-1)\mathbf 1_I(x)`$. Expand the two determinants into permutations and integrate point by point. Fixing the first permutation leaves a determinant of the weighted inner products after row reordering. The d! choices cancel the normalization, giving

```math
 \mathbb E z^{N_I}=\det(I_d+(z-1)M)=\prod_{j=1}^d(1-\lambda_j+z\lambda_j)
```

for the eigenvalues $`\lambda_j`$ of M. Thus the count for each fixed interval has the law of a sum of independent Bernoulli variables. Counts for different intervals can be dependent.

The mean is $`d|I|`$. By Parseval, subtracting the in-band Fourier sum from the full one gives

```math
 \begin{aligned}
 \mathrm{Var}(N_I)
 &=\mathrm{Tr}(M-M^2)\\
 &=\sum_{j=0}^{d-1}\sum_{k\in\mathbb Z\setminus\{0,\ldots,d-1\}}
       \left|\int_I e^{2\pi i(j-k)x}\,dx\right|^2\\
 &\le \frac{2}{\pi^2}\sum_{h=1}^{\infty}\frac{\min(h,d)}{h^2}
 = O(\log d).
 \end{aligned}
```

At a given positive separation h, at most $`\min(h,d)`$ indices cross each end of the band. Bernstein's inequality for bounded independent summands gives a tail at deviation u of at most

```math
 2\exp\left(-\frac{u^2}{2(\mathrm{Var}(N_I)+u/3)}\right).
```

For $`u=C_0\log d`$ with a sufficiently large absolute constant, this is at most $`d^{-4}`$ for large d. Apply a union bound at the $`d+1`$ grid points for intervals $`[0,j/d]`$. Monotonicity fills each intervening cell at the expense of one count. Outside a set of probability $`O(d^{-3})`$ we have $`K\le(u+1)/d`$. Since $`K\le1`$, the CUE mean square is $`O((\log d)^2/d^2)`$.

Now give the two sorted lists the **same** independent Haar basis. Sorting is legitimate because permuting the columns of that basis preserves its law. Each marginal has precisely the required distribution. The matrices are simultaneously diagonal in this coupling, so the chord length bound gives

```math
 \delta=\|U-V\|_{\mathrm{op}}\le 2\pi(K_{\mathrm{ind}}+K_{\mathrm{CUE}}),
 \qquad \mathbb E\delta^2\le C_1/d.
```

The experiment receives only one matrix. The matching is a device for comparing its two possible output distributions.

## Classical records between coherent shots

Fix a coupled pair and a common history. For a t-slot shot the Euclidean distance of purified final vectors is at most $`t\delta`$. Indeed, defer measurements, store outcomes coherently for feedback and replace one slot at a time. The norm of the difference for an adjoint is again $`\delta`$, and for a controlled selection it is bounded by the largest block difference. Initial states and controls agree at a common history.

For laws P and R write their affinity as $`\rho(P,R)=\int\sqrt{dP\,dR}`$, using densities relative to any common dominating measure. Cauchy–Schwarz on each output component bounds the affinity of the two shot records below by the real part of the inner product of the purified vectors. Hence

```math
 1-\rho_{\mathrm{shot}}\le t^2\delta^2/2 .
```

Let $`B=\min(Q,L)`$. At any common history with b charged periods remaining, the affinity deficit of the entire continuation is at most $`Bb\delta^2/2`$. To prove this, stopping has zero deficit. For a chosen length t, let p and q denote the next outcome densities and $`\rho_y`$ the continuation affinity after outcome y. Factoring the record densities gives

```math
 \begin{aligned}
 1-\rho_{\mathrm{tree}}
 &=1-\rho_{\mathrm{shot}}+\int\sqrt{p(y)q(y)}(1-\rho_y)\,dy\\
 &\le (t^2+B(b-t))\delta^2/2\\
 &\le Bb\delta^2/2.
 \end{aligned}
```

This is induction on the remaining budget, using $`t\le B`$. Randomized length choices can be included in the record before the shot since their conditional distribution is common. This step uses the absence of surviving quantum memory.

Finally total variation is at most $`\sqrt{2(1-\rho)}`$ by Cauchy–Schwarz. Average the fixed-pair bounds over the coupling, using convexity of total variation and then Cauchy–Schwarz once more. For the two full transcript laws this gives

```math
 \mathrm{TV}(P_{\mathrm{ind}},P_{\mathrm{CUE}})
 \le \mathbb E[\sqrt{BQ}\,\delta]
 \le \sqrt{C_1 BQ/d}.
```

Success at least two thirds for equal priors requires total variation at least one third. Thus $`Q\min(Q,L)\ge d/(9C_1)`$, which gives both lower bounds. In this model longer coherent experiments help exactly up to the scale at which one amplified return can already carry constant evidence.

[Assumptions and claim](model.md) · [Finite tests](../verification/README.md) · [Sources](../references/README.md)
