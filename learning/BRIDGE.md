# From the source to the experiment

[Brassard, Høyer, Mosca and Tapp, *Quantum Amplitude Amplification and Estimation*, v1](https://arxiv.org/abs/quant-ph/0005055v1), section 2, derives the two-reflection rotation. Read Lemma 1 and the success probability following it.

Replace the preparation in amplitude amplification by one Floquet period on half an entangled pair. The good subspace is the initial pair itself. Derive the return angle for one fixed drive before averaging over the phase law. Then ask whether any different observable could use fewer periods.

## Work through the argument

Begin with the [model](../science/model.md) and the background part of the [map](MILESTONES.md). Count all charged slots along each complete record. In the [derivation](../science/result.md), recover the odd multiple of the angle and count the calls. Then reproduce the [small case](../verification/README.md).

Two random Floquet systems have the same mean density of quasienergies and the same law of eigenvectors. One has independent phases, the other circular-unitary correlations. If a coherent experiment can use at most L forward or backward periods, identifying the law of one fixed system costs order max(√d, d/L) periods in dimension d. A single return probability suffices.
