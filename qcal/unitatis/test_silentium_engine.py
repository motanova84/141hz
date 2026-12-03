"""Deterministic regression tests for the finite model (not physical validation)."""
import numpy as np
import pytest
from silentium_engine import (geometry, phase_matrix, horizontal, magnetic_laplacian,
    uniform_circulation, ground_projector, memory, reconstruct_generator,
    holonomies, memory_error_bound, memory_jacobian_origin)


def test_geometry():
    _, B, C, g = geometry()
    assert np.array_equal(C @ B.T, np.zeros((15,7)))
    assert np.linalg.matrix_rank(B) == 6
    np.testing.assert_allclose(np.linalg.eigvalsh(g), [1/7]*5+[1]*10)


def test_horizontal():
    edges,B,C,_ = geometry()
    theta = np.linspace(-.4,.4,15)
    a = horizontal(theta)
    v = np.array([a[i,j] for i,j in edges])
    np.testing.assert_allclose(B@v,0,atol=1e-14)
    np.testing.assert_allclose(C@v,theta,atol=1e-14)
    np.testing.assert_allclose(holonomies(magnetic_laplacian(a)),np.exp(1j*theta))


def test_gauge():
    a = horizontal(np.linspace(-.5,.5,15))
    gamma = np.linspace(-.8,.9,7)
    L = magnetic_laplacian(a)
    Lp = magnetic_laplacian(a+gamma[None,:]-gamma[:,None])
    G = np.diag(np.exp(1j*gamma))
    np.testing.assert_allclose(Lp,G.conj().T@L@G,atol=1e-14)
    np.testing.assert_allclose(holonomies(Lp),holonomies(L),atol=1e-14)


def test_silent_cycle():
    e,P = ground_projector(magnetic_laplacian(uniform_circulation(.3)))
    assert abs(e-(2-2*np.cos(.3))) < 1e-12
    np.testing.assert_allclose(P,np.ones((7,7))/7,atol=1e-13)


@pytest.mark.parametrize('t',[.05,.1,1/7,.2,.5,1.])
def test_memory_roundtrip(t):
    L = magnetic_laplacian(uniform_circulation(.3))
    np.testing.assert_allclose(reconstruct_generator(memory(L,t),t),L,atol=1e-10)


def test_noise_bound():
    L = magnetic_laplacian(horizontal(np.linspace(-.2,.3,15)))
    rng = np.random.default_rng(1417)
    A = rng.normal(size=(7,7))+1j*rng.normal(size=(7,7))
    N = A+A.conj().T
    delta = 1e-5
    N *= delta/np.linalg.norm(N,2)
    t = 1/7
    actual = np.linalg.norm(reconstruct_generator(memory(L,t)+N,t)-L,2)
    assert actual <= memory_error_bound(t,np.linalg.eigvalsh(L)[-1],delta)


def test_origin_jacobian():
    t = 1/7
    s = np.linalg.svd(memory_jacobian_origin(t),compute_uv=False)
    np.testing.assert_allclose(s,np.sqrt(2)*t*np.exp(-7*t),atol=1e-13)
    assert len(s)==15


def test_invalid_inputs():
    with pytest.raises(ValueError):
        reconstruct_generator(np.diag([1.,0.]),1.)
    with pytest.raises(ValueError):
        memory(np.eye(7),0.)
    with pytest.raises(ValueError):
        magnetic_laplacian(np.ones((7,7)))
    with pytest.raises(ValueError):
        memory_error_bound(1.,7.,.1)
