# How many periods reveal level repulsion in a Floquet spectrum?

The first 12 steps build the model. Before moving to the proof, answer the question in step 12. **How is total cost defined?** The remaining 18 steps work through the argument and its physical implications.

## Background

Start with the [source guide](BRIDGE.md) and [model](../science/model.md).

1. **What does one period specify?** Express a repeated drive through one unitary propagator.
2. **Where do the phases live?** Scale quasienergies to fractions of a full turn.
3. **Why can a common basis law be imposed?** Separate eigenvectors from the eigenphase density.
4. **What is level repulsion?** Inspect the density when two phases nearly coincide.
5. **What does a histogram miss?** Compare the two mean one-point densities.
6. **Which random object stays fixed?** Describe repeated measurements conditional on one drive.
7. **Why allow a reference?** Compute the reduced state of a maximally entangled pair.
8. **How is an overlap measured?** Express a return as a rank-one projection.
9. **What can a shot contain?** List the allowed controls and the cost of reversal.
10. **What survives a reset?** Distinguish a classical outcome record from quantum memory.
11. **Who chooses the next length?** Describe a length policy on the measurement tree.
12. **How is total cost defined?** Count all charged slots along each complete record.

## From the model to the result

Use the [proof](../science/result.md) and [finite examples](../verification/README.md).

13. **How does a trace appear?** Expand a single entangled return in the computational basis.
14. **Why are the mean signals different?** Cancel off-diagonal trace terms in both averages.
15. **Which reflections implement amplification?** Conjugate the known input reflection by a forward and backward call.
16. **How many periods produce the amplified return?** Recover the odd multiple of the angle and count the calls.
17. **Why control small traces?** Compute the limiting mass near zero for independent phases.
18. **Why control large traces?** Bound the possible overshoot in the rotation.
19. **What does repetition suppress?** Condition on the drive before multiplying miss probabilities.
20. **How small is the false alarm rate?** Use the Haar trace moment and the sine inequality.
21. **Why order the points?** Compare each empirical quantile with a common grid.
22. **What controls independent quantiles?** Integrate the empirical distribution tail.
23. **Where do Bernoulli counts enter?** Expand the squared Vandermonde with an interval weight.
24. **What controls the count variance?** Sum Fourier weights crossing the two band edges.
25. **How is a grid bound extended?** Use monotonicity of the count within each grid cell.
26. **How close can two drives be?** Use a common Haar basis to bound operator distance.
27. **How far can one shot separate them?** Replace one reversible period at a time in a purified experiment.
28. **Why use affinity?** Convert vector distance into a quadratic deficit for one shot.
29. **How does adaptation enter?** Induct on the remaining budget using conditional affinities.
30. **When does increasing coherence stop helping?** Translate the total variation bound into both cost regimes.

## Applying the final milestone to [two forward layers on a fixed drive](../science/two-layer-spectrum.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 7](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) (Cambridge, 2018) for unitary averaging and the symmetric subspace. Distinguish two powers of the same draw from independent samples by testing the return amplitude. Compare your calculation with the [finite check](../verification/check_two_layer_spectrum.py).
