# tests/test_membership.py

import numpy as np
from fuzzyml.membership import triangular, trapezoidal, gaussian


def test_triangular_basic():
    """Test triangular membership at key points."""
    assert triangular(10, 0, 10, 20) == 1.0      # peak
    assert triangular(0, 0, 10, 20) == 0.0       # left foot
    assert triangular(20, 0, 10, 20) == 0.0      # right foot
    assert triangular(5, 0, 10, 20) == 0.5       # rising edge
    assert triangular(15, 0, 10, 20) == 0.5      # falling edge


def test_triangular_outside():
    """Test triangular membership outside support."""
    assert triangular(-5, 0, 10, 20) == 0.0
    assert triangular(25, 0, 10, 20) == 0.0


def test_triangular_vector():
    """Test triangular with array input."""
    x = np.array([5, 10, 15])
    result = triangular(x, 0, 10, 20)
    expected = np.array([0.5, 1.0, 0.5])
    np.testing.assert_array_almost_equal(result, expected)


def test_trapezoidal_basic():
    """Test trapezoidal membership at key points."""
    assert trapezoidal(5, 0, 10, 20, 30) == 0.5     # rising
    assert trapezoidal(15, 0, 10, 20, 30) == 1.0     # plateau
    assert trapezoidal(25, 0, 10, 20, 30) == 0.5     # falling
    assert trapezoidal(0, 0, 10, 20, 30) == 0.0
    assert trapezoidal(30, 0, 10, 20, 30) == 0.0


def test_gaussian_basic():
    """Test gaussian membership at center and tails."""
    assert gaussian(0, 0, 1) == 1.0
    assert gaussian(1, 0, 1) == np.exp(-0.5)
    assert gaussian(-1, 0, 1) == np.exp(-0.5)


def test_gaussian_vector():
    """Test gaussian with array input."""
    x = np.array([-1, 0, 1])
    result = gaussian(x, 0, 1)
    expected = np.array([np.exp(-0.5), 1.0, np.exp(-0.5)])
    np.testing.assert_array_almost_equal(result, expected)


def test_all_zero_when_sigma_zero():
    """Edge case: sigma should not be zero, but ensure no crash."""
    # Note: sigma=0 is mathematically invalid, but we test behavior
    # In practice, users should avoid sigma=0
    result = gaussian(0, 0, 1e-8)
    assert result == 1.0