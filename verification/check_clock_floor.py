"""Check the unsigned one-gate protocol directly on the clock and a Bell pair."""

from math import comb, pi, sqrt

import numpy as np


def measure_and_rotate(n, m, offset, theta):
    """Return each Bell output after averaging the actual clock outcomes."""
    k = np.arange(n + 1)
    phi = offset + 2 * pi * np.arange(m) / m
    vectors = np.exp(1j * np.outer(k, phi)) / sqrt(m)
    assert np.allclose(vectors @ vectors.conj().T, np.eye(n + 1), atol=1e-12)
    amplitudes = np.array([sqrt(comb(n, x) / 2**n) for x in k])
    clocks = amplitudes[:, None] * np.exp(1j * np.outer(k, theta))
    probabilities = abs(vectors.conj().T @ clocks) ** 2
    assert np.max(abs(probabilities.sum(axis=0) - 1)) < 1e-12
    # Only |00> and |11> carry weight in this phase-rotation construction.
    states = np.column_stack((np.ones(m), np.exp(1j * phi))) / sqrt(2)
    return np.einsum("jt,ja,jb->tab", probabilities, states, states.conj())


def bell_distance(outputs, theta):
    v = np.column_stack((np.ones(len(theta)), np.exp(1j * theta))) / sqrt(2)
    target = np.einsum("ta,tb->tab", v, v.conj())
    return abs(np.linalg.eigvalsh(outputs - target)).sum(axis=1) / 2


def check():
    for n in range(1, 17):
        m = n + 1
        theta = np.linspace(0, 2 * pi, 16 * m, endpoint=False)
        b = sum(sqrt(comb(n, k) * comb(n, k + 1)) for k in range(n)) / 2**n
        floor = (1 - b) / 2
        left = measure_and_rotate(n, m, 0, theta)
        right = measure_and_rotate(n, m, pi / m, theta)
        larger = measure_and_rotate(n, m + 1, 0, theta)
        alias = 2.0**(-n) * np.exp(-1j * n * theta)
        for matrix, sign in ((left, 1), (right, -1), (larger, 0)):
            observed = 2 * matrix[:, 1, 0]
            assert max(abs(observed - b * np.exp(1j * theta) - sign * alias)) < 2e-12
        mixed = bell_distance((left + right) / 2, theta)
        assert max(abs(mixed - floor)) < 2e-12
        assert max(abs(bell_distance(larger, theta) - floor)) < 2e-12
        # Wrong model: average distances after the seed has been revealed.
        revealed = (bell_distance(left, theta) + bell_distance(right, theta)) / 2
        assert max(revealed) > floor + 1e-11
        if n == 1:
            assert abs(max(bell_distance(left, theta)) - 0.5) < 2e-12
            assert abs(max(mixed) - 0.25) < 2e-12
    print("PASS: one clock gives 1/2 and 1/4. Opposite aliases cancel for N = 1 through 16.")


if __name__ == "__main__":
    check()
