# fuzzyml/membership.py

import numpy as np

def triangular(x, a, b, c):
    """
    Triangular membership function.
    
    Parameters
    ----------
    x : float or array-like
        Input value(s).
    a : float
        Left foot of the triangle.
    b : float
        Peak of the triangle.
    c : float
        Right foot of the triangle.
    
    Returns
    -------
    float or ndarray
        Membership degree in [0, 1].
    """
    x = np.asarray(x)
    mu = np.where(
        (x >= a) & (x <= b),
        (x - a) / (b - a),
        np.where(
            (x > b) & (x <= c),
            (c - x) / (c - b),
            0.0
        )
    )
    return mu


def trapezoidal(x, a, b, c, d):
    """
    Trapezoidal membership function.
    
    Parameters
    ----------
    x : float or array-like
        Input value(s).
    a, b, c, d : float
        Parameters defining the trapezoid (a <= b <= c <= d).
    
    Returns
    -------
    float or ndarray
        Membership degree in [0, 1].
    """
    x = np.asarray(x)
    mu = np.where(
        (x >= a) & (x < b),
        (x - a) / (b - a),
        np.where(
            (x >= b) & (x <= c),
            1.0,
            np.where(
                (x > c) & (x <= d),
                (d - x) / (d - c),
                0.0
            )
        )
    )
    return mu


def gaussian(x, mean, sigma):
    """
    Gaussian membership function.
    
    Parameters
    ----------
    x : float or array-like
        Input value(s).
    mean : float
        Center of the Gaussian curve.
    sigma : float
        Standard deviation (width).
    
    Returns
    -------
    float or ndarray
        Membership degree in [0, 1].
    """
    return np.exp(-0.5 * ((x - mean) / sigma) ** 2)