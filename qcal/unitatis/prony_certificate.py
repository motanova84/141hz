"""Certify seven visible exponential modes and their weights."""

from fractions import Fraction
from typing import NamedTuple

import numpy as np
from scipy.linalg import eigh


MODES = 7


class ModeInterval(NamedTuple):
    node: tuple[Fraction, Fraction]
    weight: tuple[Fraction, Fraction]


def _moment_inputs(samples, sample_error):
    samples = [Fraction(value) for value in samples]
    delta = Fraction(sample_error)
    if len(samples) != 2 * MODES or delta < 0:
        raise ValueError("fourteen samples and a nonnegative error are required")
    return samples, delta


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
    return _certify_nodes(*_moment_inputs(samples, sample_error))


def _certify_nodes(samples, delta, *, refine=False):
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
    if refine:
        for index, (lower, upper) in enumerate(intervals):
            intervals[index] = (
                _refine_endpoint(h0, h1, matrix_error, index, lower, upper),
                _refine_endpoint(h0, h1, matrix_error, index + 1, upper, lower),
            )
    return intervals


def _refine_endpoint(h0, h1, matrix_error, count, certified, opposite):
    for _ in range(12):
        middle = (certified + opposite) / 2
        if _endpoint_count(h0, h1, middle, matrix_error) == count:
            certified = middle
        else:
            opposite = middle
    return certified


def _lagrange_polynomial(centers, index):
    """Return the coefficients, roots and divisor of a cardinal polynomial."""
    roots = centers[:index] + centers[index + 1:]
    divisor = Fraction(1)
    coefficients = [Fraction(1)]
    for root in roots:
        divisor *= centers[index] - root
        product = [Fraction(0)] * (len(coefficients) + 1)
        for degree, coefficient in enumerate(coefficients):
            product[degree] -= root * coefficient
            product[degree + 1] += coefficient
        coefficients = product
    return [value / divisor for value in coefficients], roots, divisor


def _polynomial_range(interval, roots, divisor):
    """Enclose the polynomial on interval by its factored form."""
    lower = upper = Fraction(1)
    left, right = interval
    for root in roots:
        products = (lower * (left - root), lower * (right - root),
                    upper * (left - root), upper * (right - root))
        lower, upper = min(products), max(products)
    values = lower / divisor, upper / divisor
    return min(values), max(values)


def certify_modes(samples, sample_error):
    """Return paired rational node and weight intervals, or None.

    Assumptions are those of certify_nodes. A weight interval containing
    zero gives no strictly positive numerical lower bound for that weight.
    """
    samples, delta = _moment_inputs(samples, sample_error)
    nodes = _certify_nodes(samples, delta, refine=True)
    if nodes is None:
        return None

    nodes = [(max(Fraction(0), lo), min(Fraction(1), hi)) for lo, hi in nodes]
    mass_upper = samples[0] + delta
    if mass_upper <= 0 or any(lo > hi for lo, hi in nodes):
        return None
    centers = [(lo + hi) / 2 for lo, hi in nodes]
    modes = []
    for index, node in enumerate(nodes):
        coefficients, roots, divisor = _lagrange_polynomial(centers, index)
        integral = sum(a * y for a, y in zip(coefficients, samples))
        measurement_error = delta * sum(map(abs, coefficients))

        # Bound p_i(z_j) - p_i(center_j) across the certified node intervals.
        lower_error = upper_error = Fraction(0)
        for j, interval in enumerate(nodes):
            lo, hi = _polynomial_range(interval, roots, divisor)
            lower_error = min(lower_error, lo - (j == index))
            upper_error = max(upper_error, hi - (j == index))

        lower = max(Fraction(0), integral - measurement_error - mass_upper * upper_error)
        upper = min(mass_upper, integral + measurement_error - mass_upper * lower_error)
        if lower > upper:
            return None
        modes.append(ModeInterval(node, (lower, upper)))
    return modes


def main():
    nodes = [Fraction(k, 7) for k in range(1, 8)]
    moments = [sum(node**k for node in nodes) for k in range(14)]
    delta = Fraction(1, 10**13)
    noisy = [value + (-1)**k * delta for k, value in enumerate(moments)]

    for label, samples, error in [
        ("Exacto", moments, Fraction(0)),
        ("Ruido acotado", noisy, delta),
    ]:
        modes = certify_modes(samples, error)
        if modes is None or any(
            not (mode.node[0] <= node <= mode.node[1] and
                 0 < mode.weight[0] <= 1 <= mode.weight[1])
            for mode, node in zip(modes, nodes)
        ):
            raise RuntimeError(f"{label}: deben quedar certificados siete nodos y pesos")
        node_width = max(hi - lo for (lo, hi), _ in modes)
        weight_width = max(hi - lo for _, (lo, hi) in modes)
        print(f"{label}: 7/7 nodos y 7/7 pesos certificados")
        print(f"  Ancho máximo: nodos {float(node_width):.6g}, pesos {float(weight_width):.6g}")

    flat = [1 + 6 * Fraction(1, 2)**k for k in range(14)]
    if certify_modes(flat, Fraction(0)) is not None:
        raise RuntimeError("Una traza con dos exponentes no permite certificar siete")
    if certify_modes(noisy, Fraction(1, 10**6)) is not None:
        raise RuntimeError("El certificado debe abstenerse con esa cota de ruido")
    print("Espectro degenerado y cota de ruido amplia: abstención correcta")


if __name__ == "__main__":
    main()
