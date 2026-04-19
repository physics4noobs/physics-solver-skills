"""Verification helpers for JEE/NEET physics problems.

Set up each problem symbolically with SymPy, solve, then numerically
evaluate once at the end. This avoids floating-point drift on fractions
that should cancel exactly (common in JEE rotation and wave optics).

Usage:
    python3 verify.py          # runs the self-tests below
    from verify import kinematics_1d
    kinematics_1d(u=10, a=-9.8, t=2)
"""

from sympy import (
    Rational, sqrt, sin, cos, tan, pi, symbols, solve, simplify, N,
    exp, log, Eq
)

G_DEFAULT = 10          # m/s^2, Indian coaching convention
G_EXACT = Rational(98, 10)


def kinematics_1d(u=None, v=None, a=None, t=None, s=None):
    """Solve 1D kinematics given any three of (u, v, a, t, s).

    Picks two of the three kinematic equations based on which unknowns
    are present — avoids over-constrained systems that can return empty.
    """
    U, V, A, T, S = symbols('u v a t s', real=True)
    all_eqs = [
        Eq(V, U + A*T),             # eq1: no S
        Eq(S, U*T + A*T**2/2),       # eq2: no V
        Eq(V**2, U**2 + 2*A*S),      # eq3: no T
    ]
    subs = {}
    for sym, val in [(U, u), (V, v), (A, a), (T, t), (S, s)]:
        if val is not None:
            subs[sym] = val
    eqs = [e.subs(subs) for e in all_eqs]
    unknowns = [sym for sym, val in [(U, u), (V, v), (A, a), (T, t), (S, s)] if val is None]
    # Prefer a well-posed subsystem: same number of independent equations
    # as unknowns. Try each subset size from 1 up.
    from itertools import combinations
    for size in range(1, len(eqs) + 1):
        for subset in combinations(eqs, size):
            sols = solve(list(subset), unknowns, dict=True)
            if sols:
                return sols, [{k: N(val, 6) for k, val in sol.items()} for sol in sols]
    return [], []


def projectile_range_and_height(u, theta_deg, g=G_DEFAULT):
    theta = theta_deg * pi / 180
    R = u**2 * sin(2*theta) / g
    H = u**2 * sin(theta)**2 / (2*g)
    T = 2*u*sin(theta) / g
    return {"range": N(R, 6), "max_height": N(H, 6), "time_of_flight": N(T, 6),
            "range_sym": simplify(R), "max_height_sym": simplify(H)}


def incline_deceleration(theta_deg, mu, g=G_DEFAULT, going_up=True):
    theta = theta_deg * pi / 180
    if going_up:
        a = g * (sin(theta) + mu * cos(theta))
    else:
        a = g * (sin(theta) - mu * cos(theta))
    return {"a_exact": simplify(a), "a_numeric": N(a, 6)}


def simple_pendulum(L, g=G_DEFAULT):
    T = 2 * pi * sqrt(L / g)
    return {"period_sym": simplify(T), "period_numeric": N(T, 6)}


def lens_formula(f=None, u=None, v=None):
    """Thin lens: 1/v - 1/u = 1/f (Cartesian sign convention)."""
    F, U, V = symbols('f u v', real=True)
    eq = Eq(1/V - 1/U, 1/F)
    subs = {}
    for sym, val in [(F, f), (U, u), (V, v)]:
        if val is not None:
            subs[sym] = val
    eq = eq.subs(subs)
    unknown = [sym for sym, val in [(F, f), (U, u), (V, v)] if val is None]
    if not unknown:
        return {"check": eq}
    sol = solve(eq, unknown[0])
    return {"solutions": sol, "numeric": [N(s, 6) for s in sol]}


def rc_charging(V, R, C, t):
    Vc = V * (1 - exp(-t / (R*C)))
    return {"Vc_sym": simplify(Vc), "Vc_numeric": N(Vc, 6)}


def bohr_energy(n, Z=1):
    E = Rational(-136, 10) * Z**2 / n**2
    return {"E_eV_sym": E, "E_eV_numeric": N(E, 6)}


def de_broglie_wavelength(m_kg, v_m_s):
    h = Rational(6626, 10**7) * 10**(-27)   # 6.626e-34 J·s
    lam = h / (m_kg * v_m_s)
    return {"wavelength_m": N(lam, 6)}


if __name__ == "__main__":
    # Self-tests
    r = incline_deceleration(theta_deg=30, mu=Rational(1, 5), g=10)
    print("Incline deceleration:", r)
    s = kinematics_1d(u=10, v=0, a=-float(r["a_numeric"]))
    print("Distance up the incline:", s)
    print("Projectile (u=20, 45°):", projectile_range_and_height(20, 45))
    print("Pendulum (L=1m):", simple_pendulum(1))
    print("Lens (f=10, u=-15):", lens_formula(f=10, u=-15))
    print("Bohr n=2, H:", bohr_energy(2))
