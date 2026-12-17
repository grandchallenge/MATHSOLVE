"""Generalized shared-occupation coherence bounds for lattice superconductors.

Builds directly on the GCL preparatory bound (INTELLECT #146):
  - Half-filled 2D single-band nearest-neighbour lattice:
        k_B T_c <= sqrt(t_x t_y) / pi   (joint occupation)
      vs
        k_B T_c <= sqrt(t_x t_y) / 2    (separate occupation relaxation)
      giving a 1 - 2/pi ≈ 36.338% tightening.

Extensions implemented here:
  1. Exact 2D half-filled numerical quadrature replay verifying the 2/pi ratio.
  2. Non-half-filled 2D lattice (filling n in (0, 2) per site, spin-degenerate)
     via exact Lagrange-multiplier optimization over n_k in [0, 1].
  3. 3D anisotropic nearest-neighbour lattice (t_x, t_y, t_z) shared-occupation
     diamagnetic kinetic-energy ceiling (geometric mean of directional weights).
  4. Two-band composite superfluid-weight estimator combining conventional
     bandwidth weight with Peotta-Torma quantum-metric weight.

Scope boundary: all results are model-specific variational bounds over relaxed
occupations under stated Hamiltonian assumptions, not real-material Tc predictions.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
import numpy as np
from scipy import optimize

KB_MEV_PER_K = 8.617333262145e-2  # meV / K


@dataclass(frozen=True)
class HalfFilled2DResult:
    tx_mev: float
    ty_mev: float
    separate_ceiling_k: float
    joint_analytic_k: float
    joint_quadrature_k: float
    reduction_fraction: float
    quadrature_rel_err: float


def half_filled_2d_replay(tx_mev: float, ty_mev: float, grid_n: int = 256) -> HalfFilled2DResult:
    """Reproduce the GCL half-filled 2D shared-occupation bound analytically and numerically.

    For a 2D nearest-neighbour dispersion eps(k) = -2 t_x cos(k_x) - 2 t_y cos(k_y),
    maximizing sqrt(K_x * K_y) over a single occupation function n(k) in [0, 1]
    at half filling (mean(n) = 1/2) with K_i = (2 t_i / N) sum_k cos(k_i) n(k)
    yields by symmetry n*(k) = 1_{cos(k_x) + cos(k_y) >= 0}.
    The exact Brillouin-zone average of cos(k_x) on {cos(k_x) + cos(k_y) >= 0} is 2 / pi^2,
    giving K_x = 4 t_x / pi^2 (and similarly K_y = 4 t_y / pi^2) for spin-degenerate bands,
    and BKT ceiling k_B T_c <= (pi / 8) sqrt(D_x D_y) = sqrt(t_x t_y) / pi.
    """
    if tx_mev <= 0 or ty_mev <= 0:
        raise ValueError("Hopping energies must be positive.")

    g = math.sqrt(tx_mev * ty_mev)
    separate_k = g / (2.0 * KB_MEV_PER_K)
    joint_analytic_k = g / (math.pi * KB_MEV_PER_K)

    # Numerical quadrature over [-pi, pi)^2
    ks = np.linspace(-math.pi, math.pi, grid_n, endpoint=False)
    kx, ky = np.meshgrid(ks, ks, indexing="ij")
    cx = np.cos(kx)
    cy = np.cos(ky)
    occ = (cx + cy >= 0.0).astype(float)
    # Average of cos(k_x) * occ(k) over BZ
    avg_cx = float(np.mean(cx * occ))
    avg_cy = float(np.mean(cy * occ))
    # D_i (spin-degenerate diamagnetic bound) = 4 * t_i * avg_ci; BKT ceiling = (pi/8) * sqrt(D_x D_y)
    dx = 4.0 * tx_mev * avg_cx
    dy = 4.0 * ty_mev * avg_cy
    joint_quad_k = (math.pi / 8.0) * math.sqrt(dx * dy) / KB_MEV_PER_K
    rel_err = abs(joint_quad_k - joint_analytic_k) / joint_analytic_k

    return HalfFilled2DResult(
        tx_mev=tx_mev,
        ty_mev=ty_mev,
        separate_ceiling_k=separate_k,
        joint_analytic_k=joint_analytic_k,
        joint_quadrature_k=joint_quad_k,
        reduction_fraction=1.0 - (2.0 / math.pi),
        quadrature_rel_err=rel_err,
    )


@dataclass(frozen=True)
class GeneralFilling2DResult:
    tx_mev: float
    ty_mev: float
    filling_per_spin: float  # nu in (0, 1)
    separate_ceiling_k: float
    joint_ceiling_k: float
    reduction_fraction: float


def general_filling_2d_bound(
    tx_mev: float,
    ty_mev: float,
    filling_per_spin: float,
    grid_n: int = 256,
) -> GeneralFilling2DResult:
    """Compute the shared-occupation vs separate-occupation 2D BKT bound at arbitrary filling nu in (0, 1).

    For fixed filling nu = mean(n_k), the separate relaxation maximizes mean(cos(k_x) n_k)
    by occupying the top nu-fraction of cos(k_x), giving sin(pi * nu) / pi.
    The joint symmetric relaxation occupies the top nu-fraction of cos(k_x) + cos(k_y).
    """
    if not (0.0 < filling_per_spin < 1.0):
        raise ValueError("filling_per_spin must lie strictly in (0, 1).")
    if tx_mev <= 0 or ty_mev <= 0:
        raise ValueError("Hopping energies must be positive.")

    # Exact separate bound: average of cos(k_x) over [-pi*nu, pi*nu] is sin(pi*nu)/pi
    sep_avg = math.sin(math.pi * filling_per_spin) / math.pi
    sep_dx = 4.0 * tx_mev * sep_avg
    sep_dy = 4.0 * ty_mev * sep_avg
    separate_k = (math.pi / 8.0) * math.sqrt(sep_dx * sep_dy) / KB_MEV_PER_K

    # Joint bound: occupy top nu-fraction of S(k) = cos(k_x) + cos(k_y)
    ks = np.linspace(-math.pi, math.pi, grid_n, endpoint=False)
    kx, ky = np.meshgrid(ks, ks, indexing="ij")
    cx = np.cos(kx).ravel()
    cy = np.cos(ky).ravel()
    score = cx + cy
    n_occ = int(round(filling_per_spin * score.size))
    order = np.argsort(score)[::-1]
    top_idx = order[:n_occ]
    avg_cx = float(np.sum(cx[top_idx]) / score.size)
    avg_cy = float(np.sum(cy[top_idx]) / score.size)

    joint_dx = 4.0 * tx_mev * avg_cx
    joint_dy = 4.0 * ty_mev * avg_cy
    joint_k = (math.pi / 8.0) * math.sqrt(max(0.0, joint_dx * joint_dy)) / KB_MEV_PER_K
    reduction = 1.0 - (joint_k / separate_k) if separate_k > 0 else 0.0

    return GeneralFilling2DResult(
        tx_mev=tx_mev,
        ty_mev=ty_mev,
        filling_per_spin=filling_per_spin,
        separate_ceiling_k=separate_k,
        joint_ceiling_k=joint_k,
        reduction_fraction=reduction,
    )


@dataclass(frozen=True)
class Anisotropic3DResult:
    tx_mev: float
    ty_mev: float
    tz_mev: float
    filling_per_spin: float
    separate_geom_weight_mev: float
    joint_geom_weight_mev: float
    reduction_fraction: float


def anisotropic_3d_shared_bound(
    tx_mev: float,
    ty_mev: float,
    tz_mev: float,
    filling_per_spin: float = 0.5,
    grid_n: int = 64,
) -> Anisotropic3DResult:
    """Compute the 3D shared-occupation diamagnetic kinetic-weight ceiling (D_x D_y D_z)^(1/3).

    In 3D, BKT does not directly apply, but the geometric-mean superfluid weight
    D_geom_3D = (D_x D_y D_z)^(1/3) governs the 3D phase-fluctuation scale (Emery-Kivelson).
    Sharing a single occupation n(k) across all three directions tightens the ceiling
    strictly more than in 2D.
    """
    if not (0.0 < filling_per_spin < 1.0):
        raise ValueError("filling_per_spin must lie strictly in (0, 1).")
    if min(tx_mev, ty_mev, tz_mev) <= 0:
        raise ValueError("All hopping energies must be positive.")

    sep_avg = math.sin(math.pi * filling_per_spin) / math.pi
    sep_geom = 4.0 * ((tx_mev * ty_mev * tz_mev) ** (1.0 / 3.0)) * sep_avg

    ks = np.linspace(-math.pi, math.pi, grid_n, endpoint=False)
    kx, ky, kz = np.meshgrid(ks, ks, ks, indexing="ij")
    cx = np.cos(kx).ravel()
    cy = np.cos(ky).ravel()
    cz = np.cos(kz).ravel()
    score = cx + cy + cz
    n_occ = int(round(filling_per_spin * score.size))
    top_idx = np.argsort(score)[::-1][:n_occ]

    ax = float(np.sum(cx[top_idx]) / score.size)
    ay = float(np.sum(cy[top_idx]) / score.size)
    az = float(np.sum(cz[top_idx]) / score.size)
    joint_geom = 4.0 * ((tx_mev * ax) * (ty_mev * ay) * (tz_mev * az)) ** (1.0 / 3.0)
    reduction = 1.0 - (joint_geom / sep_geom)

    return Anisotropic3DResult(
        tx_mev=tx_mev,
        ty_mev=ty_mev,
        tz_mev=tz_mev,
        filling_per_spin=filling_per_spin,
        separate_geom_weight_mev=sep_geom,
        joint_geom_weight_mev=joint_geom,
        reduction_fraction=reduction,
    )


@dataclass(frozen=True)
class MultibandQuantumMetricResult:
    bandwidth_mev: float
    gap_mev: float
    integrated_metric: float
    filling_per_spin: float
    d_conv_mev: float
    d_geom_mev: float
    d_total_mev: float
    geometric_fraction: float
    toy_tbkt_k: float


def multiband_quantum_metric_weight(
    bandwidth_mev: float,
    gap_mev: float,
    integrated_metric: float,
    filling_per_spin: float = 0.5,
) -> MultibandQuantumMetricResult:
    """Schematic 2-band superfluid weight D_s = D_conv + D_geom matching laboratory.js Exhibit 04."""
    if not (0.0 < filling_per_spin < 1.0):
        raise ValueError("filling_per_spin must lie strictly in (0, 1).")
    if bandwidth_mev < 0 or gap_mev < 0 or integrated_metric < 0:
        raise ValueError("Physical parameters must be non-negative.")

    factor = 4.0 * filling_per_spin * (1.0 - filling_per_spin)
    d_conv = 0.25 * bandwidth_mev * factor
    d_geom = gap_mev * integrated_metric * factor
    d_total = d_conv + d_geom
    frac = d_geom / d_total if d_total > 0 else 0.0
    tbkt = (math.pi * d_total) / (8.0 * KB_MEV_PER_K)

    return MultibandQuantumMetricResult(
        bandwidth_mev=bandwidth_mev,
        gap_mev=gap_mev,
        integrated_metric=integrated_metric,
        filling_per_spin=filling_per_spin,
        d_conv_mev=d_conv,
        d_geom_mev=d_geom,
        d_total_mev=d_total,
        geometric_fraction=frac,
        toy_tbkt_k=tbkt,
    )


if __name__ == "__main__":
    r2 = half_filled_2d_replay(100.0, 40.0)
    print(f"2D half-filled replay (100, 40 meV): joint={r2.joint_analytic_k:.2f} K "
          f"(quad={r2.joint_quadrature_k:.2f} K, rel_err={r2.quadrature_rel_err:.2e}), "
          f"reduction={100*r2.reduction_fraction:.2f}%")
    for nu in (0.15, 0.30, 0.50, 0.70, 0.85):
        rf = general_filling_2d_bound(100.0, 40.0, nu)
        print(f"  2D nu={nu:.2f}: separate={rf.separate_ceiling_k:.2f} K, "
              f"joint={rf.joint_ceiling_k:.2f} K, reduction={100*rf.reduction_fraction:.2f}%")
    r3 = anisotropic_3d_shared_bound(100.0, 40.0, 25.0, 0.5)
    print(f"3D half-filled (100, 40, 25 meV): sep_D={r3.separate_geom_weight_mev:.2f} meV, "
          f"joint_D={r3.joint_geom_weight_mev:.2f} meV, reduction={100*r3.reduction_fraction:.2f}%")
