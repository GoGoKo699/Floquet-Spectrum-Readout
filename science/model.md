# How many periods reveal level repulsion in a Floquet spectrum?

A drive has one-period propagator U on a d-dimensional Hilbert space. In units of one full turn, write its eigenphases as $`x_j\in[0,1)`$. Consider two equally likely preparations.

- **Independent phases.** Sample d independent uniform points on the circle and a Haar distributed orthonormal eigenbasis independently.
- **Circular unitary ensemble (CUE).** Sample U from Haar measure on the unitary group. Equivalently, use the same independent Haar basis construction with the following joint density of labeled phases with respect to uniform volume.

```math
 f(x_1,\ldots,x_d)=\frac{1}{d!}\prod_{j\lt k}\left|e^{2\pi i x_j}-e^{2\pi i x_k}\right|^2 .
```

The CUE density suppresses close pairs. Both laws have uniform one-point density, so the mean quasienergy histogram alone does not separate them. The drive is drawn **once**. All experiments use that same U.

## Resources

A shot may start with an arbitrary known state including auxiliary systems. It may use arbitrary known controls, intermediate measurements and feedback. One use of U or its adjoint costs one period. Even a coherent choice among forward, backward and idle in a single slot can be granted for the lower bound. The proposed experiment needs only ordinary forward and backward calls. Implementing a power by repetition costs its full length.

Only a classical record passes between shots. At the start of a shot, choose its charged length t from 1 to L based on the record and any fresh classical randomness. Unused slots still count. The decision to stop may depend on all previous outcomes. Total charged length must be at most Q on every path. We count periods, with ideal state preparation, controls and readout free.

## Result

For mean success probability at least two thirds, the minimum Q satisfies

```math
 Q_*(d,L)=\Theta\!\left(\max\{\sqrt d,d/L\}\right)
```

as d tends to infinity, uniformly over positive integer L. In fact the upper bound can achieve error below one tenth under each law for sufficiently large d. The risk averages over the single draw as well as measurement randomness.

For example, with $`d=2^n`$, one-period shots cost order $`2^n`$ total periods. Coherence over $`2^{n/4}`$ periods reduces this to order $`2^{3n/4}`$. The improvement stops at the scale of $`2^{n/2}`$ coherent periods.

These are two specified statistical models. The conclusion does not assign a universal test of chaos to arbitrary local drives. It gives no uniform guarantee for each individual spectrum. In dimension one the laws coincide.

[Proof and interpretation](result.md) · [Sources](../references/README.md)
