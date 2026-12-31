# How many periods reveal level repulsion in a Floquet spectrum?

Two random Floquet systems have the same mean density of quasienergies and the same law of eigenvectors. One has independent phases, the other circular-unitary correlations. If a coherent experiment can use at most L forward or backward periods, identifying the law of one fixed system costs order max(√d, d/L) periods in dimension d. A single return probability suffices.

[Physical setting and result](science/model.md) · [Derivation](science/result.md) · [Related work](references/README.md)

## [Two forward layers on a fixed drive](science/two-layer-spectrum.md)

Every forward protocol needs at least (d + 1)/3 calls for success 2/3, even with unrestricted depth. One parallel layer of d Bell probes reaches limiting success 3/4. The [joint analysis](science/two-layer-spectrum.md) connects this model with [Quantum-Recurrence-Query-Depth](https://github.com/GoGoKo699/Quantum-Recurrence-Query-Depth).

## How to study the result

Replace the preparation in amplitude amplification by one Floquet period on half an entangled pair. The good subspace is the initial pair itself. Derive the return angle for one fixed drive before averaging over the phase law. Then ask whether any different observable could use fewer periods.

Follow the [source guide](learning/BRIDGE.md) and the [thirty milestones](learning/MILESTONES.md). The [retrieval guide](llms.txt) identifies the authoritative pages.

## Check a finite case

Run `python3 verification/verify.py` from the repository root with NumPy installed. The script checks the odd-call rotation by direct matrix multiplication and integrates the two-level phase gap to compare a fixed drive with repeated draws. See the [verification notes](verification/README.md) for the scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
