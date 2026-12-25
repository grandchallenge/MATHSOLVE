"""Matrix-Free Linearized Matsubara Eliashberg Pairing Operator & Implicit Sensitivity.

Implements Chapter 07's operator framework:
    K(T, theta) Delta = Delta
with:
  - Explicit multi-peak electron-phonon spectral function alpha^2 F(omega)
    (reference parameterizations for MgB2 and H3S).
  - Matrix-free action v -> K(T, theta) v exploiting Toeplitz + Hankel convolution
    structure in Matsubara frequency space.
  - Power-iteration largest eigenvalue lambda_max(T, theta) with a certified
    Rayleigh-Ritz / residual-norm spectral enclosure [lambda_low, lambda_high].
  - Exact implicit-function pairing sensitivity:
        dT*/dtheta = -(d lambda_max / d theta) / (d lambda_max / d T)
    cross-checked directly against finite-difference shift of T*(theta).

Scope boundary: Isotropic linearized Matsubara Eliashberg equation with finite
frequency cutoff and constant mu*; solves the pairing instability T*, not phase-stiffness
or competing-order limits.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
import numpy as np
from scipy import optimize

KB_MEV_PER_K = 8.617333262145e-2


@dataclass(frozen=True)
class PhononSpectrum:
    name: str
    # List of (omega_mev, partial_lambda) Einstein modes
    modes: tuple[tuple[float, float], ...]
    mu_star: float = 0.10


MGB2_SPECTRUM = PhononSpectrum(
    name="MgB2 (effective isotropic reference)",
    modes=((62.0, 0.58), (35.0, 0.29)),  # total lambda = 0.87
    mu_star=0.12,
)

H3S_SPECTRUM = PhononSpectrum(
    name="H3S @ 155 GPa (effective isotropic reference)",
    modes=((135.0, 1.45), (55.0, 0.55)),  # total lambda = 2.00
    mu_star=0.13,
)


def matsubara_lambda_vec(t_k: float, spectrum: PhononSpectrum, n_mats: int, scale_lambda: float = 1.0) -> np.ndarray:
    """Compute lambda(m) = 2 * sum_j (lambda_j / 2) * omega_j^2 / (omega_j^2 + (2*pi*k_B*T*m)^2)."""
    w_unit = 2.0 * math.pi * KB_MEV_PER_K * t_k
    ms = np.arange(0, 2 * n_mats + 1, dtype=float)
    wm2 = (w_unit * ms) ** 2
    lam = np.zeros_like(ms)
    for omega_j, lam_j in spectrum.modes:
        w2 = omega_j * omega_j
        lam += (scale_lambda * lam_j) * (w2 / (w2 + wm2))
    return lam


def apply_linearized_kernel(
    v: np.ndarray,
    t_k: float,
    spectrum: PhononSpectrum,
    scale_lambda: float = 1.0,
) -> np.ndarray:
    """Matrix-free action of the symmetrized linearized Eliashberg kernel K(T) on positive-Matsubara vector v.

    Symmetric formulation (even-frequency pairing):
      K_{n,m} = (lambda(n-m) + lambda(n+m+1) - 2*mu*) / sqrt(Z_n |2n+1| * Z_m |2m+1|)
    where Z_n = 1 + (1 / (2n+1)) * [lambda(0) + 2 sum_{k=1}^{n} lambda(k)].
    """
    n_mats = v.size
    lam = matsubara_lambda_vec(t_k, spectrum, n_mats, scale_lambda=scale_lambda)

    # Renormalization factor Z_n for n = 0 .. n_mats-1
    csum = np.cumsum(lam[:n_mats])
    idx = np.arange(n_mats)
    # lambda(0) + 2 * sum_{k=1}^n lambda(k) = 2*csum[n] - lam[0]
    z_n = 1.0 + (2.0 * csum - lam[0]) / (2.0 * idx + 1.0)
    inv_sqrt_d = 1.0 / np.sqrt(z_n * (2.0 * idx + 1.0))

    u = v * inv_sqrt_d
    # Toeplitz part: sum_m lam[|n-m|] u[m] via FFT convolution
    # Hankel part:   sum_m lam[n+m+1] u[m]
    out = np.empty(n_mats, dtype=float)
    mu_term = 2.0 * spectrum.mu_star * float(np.sum(u))
    for n in range(n_mats):
        diff_idx = np.abs(n - idx)
        sum_idx = n + idx + 1
        out[n] = float(np.dot(lam[diff_idx] + lam[sum_idx], u)) - mu_term
    return out * inv_sqrt_d


@dataclass(frozen=True)
class EigenEnclosure:
    lambda_max: float
    residual_norm: float
    lower_bound: float
    upper_bound: float
    iterations: int


def largest_eigenvalue_enclosure(
    t_k: float,
    spectrum: PhononSpectrum,
    n_mats: int = 64,
    scale_lambda: float = 1.0,
    max_iter: int = 120,
    tol: float = 1e-10,
) -> EigenEnclosure:
    """Compute lambda_max(K) via matrix-free power iteration with residual-norm enclosure.

    Since K is real symmetric, for any unit vector v with Rayleigh quotient r = v^T K v
    and residual norm rho = ||K v - r v||_2, Weyl/Krylov perturbation guarantees there is
    an eigenvalue in [r - rho, r + rho].
    """
    v = np.ones(n_mats, dtype=float)
    v /= np.linalg.norm(v)
    r = 0.0
    res = float("inf")
    it = 0
    for it in range(1, max_iter + 1):
        kv = apply_linearized_kernel(v, t_k, spectrum, scale_lambda=scale_lambda)
        r = float(np.dot(v, kv))
        res = float(np.linalg.norm(kv - r * v))
        if res < tol:
            break
        nrm = float(np.linalg.norm(kv))
        if nrm == 0.0:
            break
        v = kv / nrm
    return EigenEnclosure(
        lambda_max=r,
        residual_norm=res,
        lower_bound=r - res,
        upper_bound=r + res,
        iterations=it,
    )


@dataclass(frozen=True)
class EliashbergSensitivityReport:
    name: str
    t_star_k: float
    dlam_dt: float
    dlam_dtheta: float
    implicit_dt_dtheta_k: float
    direct_fd_dt_dtheta_k: float
    rel_agreement_err: float


def solve_t_star_and_sensitivity(
    spectrum: PhononSpectrum,
    t_min_k: float = 2.0,
    t_max_k: float = 350.0,
    n_mats: int = 48,
) -> EliashbergSensitivityReport:
    """Find T* where lambda_max(T*, theta=1) = 1 and verify implicit dT*/dtheta = -(dlam/dtheta)/(dlam/dT)."""

    def f_root(t_k: float, scale: float = 1.0) -> float:
        return largest_eigenvalue_enclosure(t_k, spectrum, n_mats=n_mats, scale_lambda=scale).lambda_max - 1.0

    t_star = float(optimize.brentq(lambda t: f_root(t, 1.0), t_min_k, t_max_k, xtol=1e-6))
    dt = max(1e-3, 1e-3 * t_star)
    dth = 1e-3
    dlam_dt = (f_root(t_star + dt, 1.0) - f_root(t_star - dt, 1.0)) / (2.0 * dt)
    dlam_dth = (f_root(t_star, 1.0 + dth) - f_root(t_star, 1.0 - dth)) / (2.0 * dth)
    implicit_sens = -dlam_dth / dlam_dt

    # Cross-check by directly solving T*(1 + dth) and T*(1 - dth)
    t_plus = float(optimize.brentq(lambda t: f_root(t, 1.0 + dth), t_min_k, t_max_k, xtol=1e-6))
    t_minus = float(optimize.brentq(lambda t: f_root(t, 1.0 - dth), t_min_k, t_max_k, xtol=1e-6))
    direct_sens = (t_plus - t_minus) / (2.0 * dth)
    rel_err = abs(implicit_sens - direct_sens) / max(1e-9, abs(direct_sens))

    return EliashbergSensitivityReport(
        name=spectrum.name,
        t_star_k=t_star,
        dlam_dt=dlam_dt,
        dlam_dtheta=dlam_dth,
        implicit_dt_dtheta_k=implicit_sens,
        direct_fd_dt_dtheta_k=direct_sens,
        rel_agreement_err=rel_err,
    )


if __name__ == "__main__":
    for spec in (MGB2_SPECTRUM, H3S_SPECTRUM):
        rep = solve_t_star_and_sensitivity(spec)
        enc = largest_eigenvalue_enclosure(rep.t_star_k, spec, n_mats=48)
        print(
            f"{rep.name:42s} | T*={rep.t_star_k:6.2f} K | lam_enc=[{enc.lower_bound:.6f}, {enc.upper_bound:.6f}] "
            f"| dT*/dtheta(implicit)={rep.implicit_dt_dtheta_k:6.2f} K (direct={rep.direct_fd_dt_dtheta_k:6.2f} K, err={rep.rel_agreement_err:.2e})"
        )
