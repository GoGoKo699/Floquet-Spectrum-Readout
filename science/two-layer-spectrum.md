# Forward access to one random spectrum needs linearly many calls

Draw $`U=V\,\mathrm{diag}(z_1,\ldots,z_d)V^\dagger`$ once. The eigenbasis $`V`$ is independent Haar. With equal prior probabilities the labeled eigenvalues are either independent uniform points on the unit circle or have the circular unitary ensemble (CUE) density
$`\prod_{i\lt j}|z_i-z_j|^2/d!`$
relative to that product measure. All queries use this same draw.

**Theorem.** Any protocol using at most $`k\le d`$ ordinary forward queries on every branch has mean success at most

```math
\frac12+\frac{k}{2(d+1)} .
```

The bound allows arbitrary intermediate quantum memory, processing, measurements and feedback, at **any** depth. In particular two parallel layers need at least $`(d+1)/3`$ calls for success $`2/3`$. A single layer of $`d`$ Bell probes achieves limiting success $`3/4`$. This settles the order $`\Theta(d)`$ for forward queries.

The key distinction is the sign of the powers appearing in a probability **amplitude**. Sending a register back through the drive produces squares of eigenvalues, still nonnegative powers. An inverse query breaks this constraint.

## First checks with Bell contractions

In an invariant one-layer probe, let $`a_{ij}`$ be the input Bell weight for query port $`i`$ and reference port $`j`$. Here the state is invariant under common rotations on the queries and conjugate rotations on the references, as in the [parallel recurrence argument](https://github.com/GoGoKo699/Quantum-Recurrence-Query-Depth/blob/130d2c8dde89aaf50fb3a7c19fa2908c6f1d8e77/science/parallel-lower.md). Each such marginal is isotropic, so the output Bell weight at fixed $`U`$ is

```math
a_{ij}p+(1-a_{ij})\frac{1-p}{d^2-1},
\qquad p=|\mathrm{Tr}\,U|^2/d^2 .
```

For each $`i`$, the sum of its $`k`$ Bell projectors has norm at most $`1+(k-1)/d`$. Indeed the Gram operator of their range inclusions has identity diagonal and off-diagonal blocks of norm $`1/d`$ by direct Bell contraction. Bound its quadratic form by Cauchy–Schwarz. Hence $`\sum_{ij}a_{ij}\le k(1+(k-1)/d)`$. Since $`\mathbb E p`$ is $`1/d`$ or $`1/d^2`$, the expected sum of output weights is $`O(k/d+k^2/d^2)`$ for either law.

A serial two-call return tests $`|\mathrm{Tr}\,U^2|^2/d^2`$, of mean $`1/d`$ or $`2/d^2`$ for $`d\ge2`$. For the CUE moments, multiply the Vandermonde determinant with exponents $`0,\ldots,d-1`$ by $`\sum_i z_i^a`$ for $`a=1,2`$. This sums determinants with one exponent raised by $`a`$. Only the last $`a`$ choices survive repeated exponents. They are orthogonal and each has squared norm $`d!`$ in product measure. Independent phases give the moment $`d`$ by direct integration. These checks leave arbitrary wiring between layers to be controlled.

## A comparison for analytic polynomials

Write $`\mu`$ for product uniform measure and $`\nu`$ for CUE on the **labeled** torus. For every polynomial $`f`$ in $`z_1,\ldots,z_d`$ of total degree at most $`k\le d`$, with no conjugates or negative powers, we claim

```math
\int |f|^2\,d\nu\le \frac{d+1}{d+1-k}\int |f|^2\,d\mu .
```

No symmetry of the coefficients is assumed. This is important even if the experiment ultimately averages over a hidden basis.

### Step 1. A kernel larger than the monomial kernel

Work first on homogeneous degree $`m\le k`$. Use the degree $`(m,m)`$ part in $`z,\bar w`$ of the nonsymmetric Cauchy kernel at Jack parameter one,

```math
\Omega(z,w)=\prod_i(1-z_i\bar w_i)^{-1}
              \prod_{i,j}(1-z_i\bar w_j)^{-1}.
```

These are formal series with finite coefficient matrices in each degree. The first factor gives the identity coefficient matrix in the monomial basis, whose norm is the product-measure norm. The second has constant term one and positive semidefinite coefficient matrices in every degree. Indeed it is the exponential of
$`\sum_{a\ge1}p_a(z)\overline{p_a(w)}/a`$
with $`p_a(z)=\sum_i z_i^a`$. Products of sums of outer products remain sums of outer products by multiplying the polynomials. Thus the coefficient matrix of $`\Omega`$ dominates the identity. Its inverse is the Gram matrix of the inner product having this reproducing kernel, so

```math
\|f\|_\Omega^2\le\|f\|_\mu^2.
```

### Step 2. Compare with the circular norm

We spell out the normalization of the classical Jack identities used here. In [Sahi, *A new scalar product for nonsymmetric Jack polynomials*](https://arxiv.org/pdf/q-alg/9608013), use $`\alpha=1`$ and $`d`$ variables. The nonsymmetric Jack polynomials $`F_\eta`$ indexed by weak compositions of $`m`$ form a common orthogonal basis for the torus norm and the kernel norm above (introduction, Theorems 1.1–1.2 and Section 3). Dividing the torus measure by $`d!`$ leaves orthogonality unchanged. Write $`f_\eta=\|F_\eta\|_\Omega^2`$.

The ratio $`\|F_\eta\|_\nu^2/f_\eta`$ depends only on the decreasing rearrangement $`\lambda`$ of $`\eta`$. Indeed the positive operator representing the circular form in the kernel inner product is diagonal on these polynomials. It commutes with every permutation of variables by invariance of both forms. Swapping neighboring unequal parts mixes the two corresponding basis vectors with a nonzero off-diagonal coefficient, by Sahi's Proposition 2.1 applied before rescaling. Hence their eigenvalues coincide. Successive swaps connect the whole orbit.

To evaluate this common ratio, use one symmetric vector in the orbit. Sahi's Theorems 1.3–1.4 give

```math
J_\lambda/j_\lambda=\sum_{\eta^+=\lambda} F_\eta/f_\eta,
\quad F_\eta(1^d)=e_\lambda=\prod_{(i,j)\in\lambda}(d+j-i+1),
\quad J_\lambda(1^d)=b_\lambda=\prod_{(i,j)\in\lambda}(d+j-i).
```

The products use one-based row and column indices. The first evaluation is invariant under rearrangement because the leg colength in Sahi's formula is the zero-based row rank after sorting with ties broken by original order. At parameter one the integral-form symmetric Jack polynomial $`J_\lambda`$ is the Schur polynomial times the hook product, and $`j_\lambda`$ is the squared hook product. Thus $`\|J_\lambda/j_\lambda\|_\nu^2=1/j_\lambda`$ by Schur orthogonality. Directly, the Schur alternant formula cancels the Vandermonde, leaving a determinant with distinct exponents of product-measure squared norm $`d!`$.

In the kernel norm the same vector has squared norm $`\sum 1/f_\eta=b_\lambda/(j_\lambda e_\lambda)`$ by orthogonality and evaluation at all ones. Dividing gives

```math
\frac{\|F_\eta\|_\nu^2}{\|F_\eta\|_\Omega^2}
=\frac{e_\lambda}{b_\lambda}
=\prod_{(i,j)\in\lambda}\left(1+\frac{1}{d+j-i}\right)
\le\prod_{r=1}^m\left(1+\frac1{d+1-r}\right)
=\frac{d+1}{d+1-m}.
```

The $`r`$th box in row order has $`i\le r`$ and $`j\ge1`$. The torus norms can alternatively be checked with [Baker and Forrester, Section 2, Lemmas 2.1–2.3 and equations (2.6)–(2.7)](https://arxiv.org/pdf/q-alg/9612003). Summing the orthogonal components and using Step 1 proves the claim in degree $`m`$. Different total degrees are orthogonal under both probability measures by common-phase invariance. The largest factor through degree $`k`$ is the one stated.

## From polynomials to unrestricted forward protocols

Fix the eigenbasis. Each matrix entry of a forward call is linear in the same labeled variables $`z_i`$. For each fixed instrument record, propagate unnormalized amplitudes, refining Kraus indices if necessary. Known operations act linearly, and each forward query raises total degree by at most one. The probability of any decision is therefore a sum of squared moduli of analytic polynomials of degree at most $`k`$. This argument includes entangled inputs, parallel calls, adaptive choices conditioned on the record and direct wires producing $`U^2`$. The vector-valued version follows by summing over an orthonormal basis. Integrals over classical outcomes obey the same inequality by positivity. No intermediate conditional normalization is required.

For the decision event $`A`$ reporting CUE, the comparison survives averaging over the common eigenbasis law. Consequently

```math
\Pr_\mu(A)\ge \left(1-\frac{k}{d+1}\right)\Pr_\nu(A),
\qquad
\Pr_\nu(A)-\Pr_\mu(A)\le \frac{k}{d+1}.
```

This proves the success bound for equal priors. The argument would even allow revealing the basis independently of the labeled phases. Revealing the order of the phases would be different information.

## Attainment in order and scope

Use $`d`$ independent maximally entangled probes on the same drive and report independent phases if any Bell return occurs. Under CUE the union bound costs at most $`1/d`$. Under independent phases $`dp`$ converges in law to a mean-one exponential variable by the two-dimensional central limit theorem. The probability of no return is $`\mathbb E[(1-p)^d]\to1/2`$, using uniform convergence to the exponential on bounded ranges of $`dp`$ and tightness. Thus success tends to $`3/4`$. Splitting the probes between two layers also works.

The [Floquet return experiment](https://github.com/GoGoKo699/Floquet-Spectrum-Readout/blob/c65007ef09298fe26849980949932cf3377cb85e/science/result.md) uses inverse periods for the faster amplification route. Here forward access alone gives a depth-independent lower bound. [Leone, Oliviero and Hamma](https://arxiv.org/abs/2011.06011) study isospectral twirling and spectral form factors. The polynomial comparison controls the entire forward tester on one draw. It gives no optimal constant in the linear query cost and does not bound experiments with free adjoints.

## Reproducing the example

Run `python3 verification/check_two_layer_spectrum.py` from the repository root. The [check](../verification/check_two_layer_spectrum.py) tests finite identities used above. The proof gives the asymptotic or uniform guarantee.

This derivation combines the [first model](https://github.com/GoGoKo699/Floquet-Spectrum-Readout/tree/c65007ef09298fe26849980949932cf3377cb85e/science) and the [second model](https://github.com/GoGoKo699/Quantum-Recurrence-Query-Depth/tree/130d2c8dde89aaf50fb3a7c19fa2908c6f1d8e77/science). See the [guided application](../learning/MILESTONES.md) and [overview](../README.md).
