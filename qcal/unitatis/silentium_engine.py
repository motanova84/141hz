"""Principia Unitatis | Silentium & Nexus Geometry Engine v0.1.
Finite, unit-weight K_n model; f0 and PSI_TARGET are reference metadata only.
"""
import numpy as np
from scipy.linalg import expm, expm_frechet

F0 = 141.700100
PSI_TARGET = 0.999999


def geometry(n=7):
    """Oriented incidence, rooted triangle cycles, quotient metric."""
    if n < 3:
        raise ValueError('n must be at least 3')
    edges = [(i, j) for i in range(n) for j in range(i+1, n)]
    idx = {e: k for k, e in enumerate(edges)}
    B = np.zeros((n, len(edges)), dtype=int)
    for k, (i, j) in enumerate(edges):
        B[i, k], B[j, k] = -1, 1
    C = np.zeros(((n-1)*(n-2)//2, len(edges)), dtype=int)
    for k, (i, j) in enumerate(e for e in edges if e[0] != 0):
        C[k, idx[0, i]] = 1
        C[k, idx[i, j]] = 1
        C[k, idx[0, j]] = -1
    g = np.linalg.solve(C @ C.T, np.eye(len(C)))
    return edges, B, C, g


def phase_matrix(edges, values, n=7):
    values = np.asarray(values, dtype=float)
    if values.shape != (len(edges),) or not np.isfinite(values).all():
        raise ValueError('invalid edge phases')
    a = np.zeros((n, n))
    for (i, j), v in zip(edges, values):
        a[i, j], a[j, i] = v, -v
    return a


def magnetic_laplacian(phases):
    a = np.asarray(phases, dtype=float)
    if (a.ndim != 2 or a.shape[0] != a.shape[1] or a.shape[0] < 2
            or not np.isfinite(a).all() or not np.allclose(a, -a.T, atol=1e-12, rtol=0)):
        raise ValueError('finite square antisymmetric phases required')
    U = np.exp(1j * a)
    np.fill_diagonal(U, 0)
    return (len(a)-1)*np.eye(len(a)) - U


def horizontal(theta, n=7):
    edges, _, C, g = geometry(n)
    theta = np.asarray(theta, dtype=float)
    if theta.shape != (len(C),):
        raise ValueError('invalid holonomy coordinates')
    return phase_matrix(edges, C.T @ g @ theta, n)


def uniform_circulation(alpha, n=7):
    if n < 3:
        raise ValueError('n must be at least 3')
    a = np.zeros((n, n))
    for i in range(n):
        j = (i+1) % n
        a[i, j], a[j, i] = alpha, -alpha
    return a


def _hermitian(A):
    A = np.asarray(A, dtype=complex)
    if (A.ndim != 2 or A.shape[0] != A.shape[1] or len(A) == 0
            or not np.isfinite(A).all() or not np.allclose(A, A.conj().T, atol=1e-12, rtol=0)):
        raise ValueError('finite Hermitian matrix required')
    return (A+A.conj().T)/2


def ground_projector(L, tol=1e-10):
    e, V = np.linalg.eigh(_hermitian(L))
    if len(e) < 2 or e[1]-e[0] <= tol:
        raise ValueError('ground eigenvalue is not simple and isolated')
    return float(e[0]), np.outer(V[:, 0], V[:, 0].conj())


def memory(L, t):
    if not np.isfinite(t) or t <= 0:
        raise ValueError('positive finite time required')
    return expm(-t*_hermitian(L))


def reconstruct_generator(M, t):
    if not np.isfinite(t) or t <= 0:
        raise ValueError('positive finite time required')
    e, V = np.linalg.eigh(_hermitian(M))
    if np.min(e) <= 0:
        raise ValueError('positive definite memory required')
    return (V*(-np.log(e)/t)) @ V.conj().T


def memory_error_bound(t, spectral_upper, delta):
    """Operator-norm bound, assuming Hermitian noise of norm <= delta."""
    if not all(np.isfinite([t, spectral_upper, delta])) or t <= 0 or spectral_upper < 0 or delta < 0:
        raise ValueError('invalid bound parameters')
    m = np.exp(-t*spectral_upper)-delta
    if m <= 0:
        raise ValueError('positivity is not guaranteed by this bound')
    return delta/(t*m)


def holonomies(L):
    """Rooted triangle products, invariant under diagonal unitary gauge."""
    L = _hermitian(L)
    return np.array([-L[0,i]*L[i,j]*L[j,0]
                     for i in range(1,len(L)) for j in range(i+1,len(L))])


def memory_jacobian_origin(t, n=7):
    """Realified Frechet derivative in orthonormal horizontal edge coordinates."""
    edges, _, C, _ = geometry(n)
    Q, _ = np.linalg.qr(C.T, mode='reduced')
    L0 = n*np.eye(n)-np.ones((n,n))
    cols = []
    for v in Q.T:
        dL = -1j*phase_matrix(edges, v, n)
        dM = expm_frechet(-t*L0, -t*dL, compute_expm=False)
        cols.append(np.r_[dM.real.ravel(), dM.imag.ravel()])
    return np.column_stack(cols)


def experiment():
    """No fitted parameters. The circulation amplitude is fixed in advance."""
    L0 = magnetic_laplacian(np.zeros((7,7)))
    L = magnetic_laplacian(uniform_circulation(0.3))
    e0,P0 = ground_projector(L0)
    e,P = ground_projector(L)
    _,B,C,g = geometry()
    t = 1/7
    singular = np.linalg.svd(memory_jacobian_origin(t), compute_uv=False)
    return {
        'reference_frequency_hz': F0, 'target_coherence': PSI_TARGET,
        'cycle_dimension': int(len(C)), 'incidence_rank': int(np.linalg.matrix_rank(B)),
        'metric_eigenvalues': np.linalg.eigvalsh(g).tolist(),
        'ground_energy': e, 'projector_distance': float(np.linalg.norm(P-P0)),
        'operator_distance': float(np.linalg.norm(L-L0)),
        'observation_time': t, 'memory_jacobian_singular_values': singular.tolist(),
        'predicted_singular_value': float(np.sqrt(2)*t*np.exp(-7*t)),
        'memory_results': [dict(t=s, distance=float(np.linalg.norm(memory(L,s)-memory(L0,s))),
                                reconstruction_error=float(np.linalg.norm(reconstruct_generator(memory(L,s),s)-L)))
                           for s in (0.05,0.1,t,0.2,0.5,1.0)]
    }


if __name__ == '__main__':
    import json
    print(json.dumps(experiment(), indent=2))
