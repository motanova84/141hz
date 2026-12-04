"""Certify seven visible exponential modes from fourteen scalar samples."""

from fractions import Fraction

import numpy as np
from scipy.linalg import eigh


MODES = 7


def _hankel(samples, offset):
    return [
        [samples[i + j + offset] for j in range(MODES)]
        for i in range(MODES)
    ]


def _negative_pivots(matrix, diagonal_shift=Fraction(0)):
    """Count negative eigenvalues through exact rational LDLᵀ elimination."""
    matrix = [row.copy() for row in matrix]
    negatives = 0
    for i in range(MODES):
        matrix[i][i] += diagonal_shift
    for i in range(MODES):
        pivot = matrix[i][i]
        if pivot == 0:
            return None
        negatives += pivot < 0
        for j in range(i + 1, MODES):
            for k in range(j, MODES):
                matrix[k][j] -= matrix[k][i] * matrix[j][i] / pivot
    return negatives


def _endpoint_count(h0, h1, endpoint, matrix_error):
    pencil = [
        [b - endpoint * a for a, b in zip(row0, row1)]
        for row0, row1 in zip(h0, h1)
    ]
    error = matrix_error * (1 + abs(endpoint))
    lower = _negative_pivots(pencil, -error)
    upper = _negative_pivots(pencil, error)
    return lower if lower == upper else None


def certify_nodes(samples, sample_error):
    """Return seven ordered rational intervals, or None if certification fails.

    The exact trace must be a positive mixture of at most seven sampled
    exponentials with nodes in (0, 1]. Each supplied value has absolute error
    at most sample_error. Use decimal strings or Fraction for exact input.
    """
    samples = [Fraction(value) for value in samples]
    delta = Fraction(sample_error)
    if len(samples) != 2 * MODES or delta < 0:
        raise ValueError("fourteen samples and a nonnegative error are required")

    h0 = _hankel(samples, 0)
    h1 = _hankel(samples, 1)
    matrix_error = MODES * delta
    if _negative_pivots(h0, -matrix_error) != 0:
        return None

    # Floating point only proposes intervals. Rational inertia certifies them.
    try:
        approximate_h0 = np.asarray(h0, dtype=float)
        approximate_h1 = np.asarray(h1, dtype=float)
        smallest = np.linalg.eigvalsh(approximate_h0)[0]
        if smallest <= 0:
            return None
        roots = eigh(approximate_h1, approximate_h0, eigvals_only=True)
    except (ValueError, OverflowError, np.linalg.LinAlgError):
        return None

    radius = 4 * float(matrix_error) / smallest + 1e-6
    if not np.isfinite(radius) or not np.isfinite(roots).all():
        return None

    half_width = Fraction(radius)
    intervals = []
    for index, value in enumerate(roots):
        center = Fraction(float(value))
        lower, upper = center - half_width, center + half_width
        if intervals and lower <= intervals[-1][1]:
            return None
        if (_endpoint_count(h0, h1, lower, matrix_error) != index
                or _endpoint_count(h0, h1, upper, matrix_error) != index + 1):
            return None
        intervals.append((lower, upper))
    return intervals


def main():
    nodes = [Fraction(k, 7) for k in range(1, 8)]
    moments = [sum(node**k for node in nodes) for k in range(14)]
    delta = Fraction(1, 10**13)
    noisy = [value + (-1)**k * delta for k, value in enumerate(moments)]

    for label, samples, error in [
        ("Exacto", moments, Fraction(0)),
        ("Ruido acotado", noisy, delta),
    ]:
        intervals = certify_nodes(samples, error)
        if intervals is None or any(
            not lo < node < hi for (lo, hi), node in zip(intervals, nodes)
        ):
            raise RuntimeError(f"{label}: los siete nodos deben quedar certificados")
        width = max(hi - lo for lo, hi in intervals)
        print(f"{label}: 7/7 nodos certificados, ancho máximo {float(width):.6g}")

    flat = [1 + 6 * Fraction(1, 2)**k for k in range(14)]
    if certify_nodes(flat, Fraction(0)) is not None:
        raise RuntimeError("Una traza con dos exponentes no permite certificar siete")
    if certify_nodes(noisy, Fraction(1, 10**6)) is not None:
        raise RuntimeError("El certificado debe abstenerse con esa cota de ruido")
    print("Espectro degenerado y cota de ruido amplia: abstención correcta")


if __name__ == "__main__":
    main()
