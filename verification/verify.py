import numpy as np

# A maximally entangled input and a drive with a nontrivial eigenbasis.
for d in (2, 3, 7):
    j = np.arange(d)
    basis = np.exp(2j * np.pi * np.outer(j, j) / d) / np.sqrt(d)
    U = (basis * np.exp(1j * (0.17 + j**2))) @ basis.conj().T
    phi = np.eye(d).reshape(-1) / np.sqrt(d)
    A = np.kron(U, np.eye(d))
    S = np.eye(d*d) - 2 * np.outer(phi, phi)
    state = A @ phi
    angle = np.arcsin(abs(np.trace(U)) / d)
    for m in (1, 3, 5, 7, 9):
        observed = abs(np.vdot(phi, state))**2
        expected = np.sin(m * angle)**2
        assert abs(observed - expected) < 1e-11
        print('dimension, periods, return', d, m, observed)
        state = -A @ (S @ (A.conj().T @ (S @ state)))

# At d=2 the integrands are trigonometric polynomials of degree at most two.
# The uniform 64-point sum integrates them exactly up to roundoff.
z = np.exp(2j * np.pi * np.arange(64) / 64)
weight = abs(1-z)**2 / 2
p = abs(1+z)**2 / 4
assert np.isclose(weight.mean(), 1)
assert np.isclose(p.mean(), 1/2)
assert np.isclose((p * weight).mean(), 1/4)
fixed = ((1-p)**2).mean()
redrawn = (1-p.mean())**2
assert np.isclose(fixed, 3/8)
assert np.isclose(redrawn, 1/4)
print('two misses, fixed and redrawn', fixed, redrawn)
print('OK')
