"""Multiband Wannier / Tight-Binding Superfluid Weight & Quantum Geometry Engine.

Moves beyond single-band scalar proxies (documentary Chapter 03 & laboratory Exhibit 04)
to compute exact Bloch eigenstates, Fubini-Study quantum metric tensors g_{mu,nu}^{(n)}(k),
conventional dispersion weight D_conv, and Peotta-Torma geometric superfluid weight D_geom
directly from N-band Hermitian Bloch Hamiltonians H(k).

Included physical models:
  1. Gapped Lieb 3-band flat-band lattice (exact flat middle band E=0):
     demonstrates D_conv == 0 while D_geom > 0 directly from Bloch eigenvectors.
  2. MgB2 two-band (sigma / pi) reference tight-binding model:
     demonstrates conventional-dominated superfluid stiffness.
  3. Bilayer La3Ni2O7 (d_{x^2-y^2} + d_{z^2}) 2-orbital model with epitaxial strain
     and hole-doping controls, including a 2x2 joint-intervention nonadditivity
     measurement I_ab = Q(a,b) - Q(a,0) - Q(0,b) + Q(0,0).

Scope boundary: Isolated-band uniform-pairing Peotta-Torma decomposition on simplified
tight-binding models; omits vertex corrections, self-consistent gap equations, and
full ab-initio Coulomb screening.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable
import numpy as np
from scipy import optimize

KB_MEV_PER_K = 8.617333262145e-2


@dataclass(frozen=True)
class MultibandGeometryResult:
    model_name: str
    band_index: int
    bandwidth_mev: float
    integrated_metric_xx: float
    integrated_metric_yy: float
    d_conv_mev: float
    d_geom_mev: float
    d_total_mev: float
    geometric_fraction: float
    bkt_scale_k: float


def compute_band_quantum_geometry(
    model_name: str,
    h_func: Callable[[float, float], np.ndarray],
    band_index: int,
    gap_mev: float,
    filling_nu: float = 0.5,
    grid_n: int = 36,
    dk: float = 1e-4,
) -> MultibandGeometryResult:
    """Compute exact Fubini-Study quantum metric and conventional vs geometric superfluid weight.

    Uses central finite differences of H(k) for exact velocity matrices v_x = dH/dkx,
    v_y = dH/dky and second derivatives for conventional band curvature.
    """
    ks = np.linspace(-math.pi, math.pi, grid_n, endpoint=False)
    energies = np.empty((grid_n, grid_n), dtype=float)
    gxx = np.zeros((grid_n, grid_n), dtype=float)
    gyy = np.zeros((grid_n, grid_n), dtype=float)
    d2ex = np.zeros((grid_n, grid_n), dtype=float)
    d2ey = np.zeros((grid_n, grid_n), dtype=float)

    for ix, kx in enumerate(ks):
        for iy, ky in enumerate(ks):
            H = h_func(kx, ky)
            evals, evecs = np.linalg.eigh(H)
            en = evals[band_index]
            un = evecs[:, band_index]
            energies[ix, iy] = en

            # Velocity matrices
            vx = (h_func(kx + dk, ky) - h_func(kx - dk, ky)) / (2.0 * dk)
            vy = (h_func(kx, ky + dk) - h_func(kx, ky - dk)) / (2.0 * dk)

            # Fubini-Study quantum metric g_{mu,mu}^{(n)}(k) = sum_{m!=n} |<u_n|v_mu|u_m>|^2 / (E_n - E_m)^2
            g_x = 0.0
            g_y = 0.0
            for m in range(len(evals)):
                if m == band_index:
                    continue
                de = en - evals[m]
                if abs(de) < 1e-9:
                    continue
                um = evecs[:, m]
                mx = np.vdot(un, vx @ um)
                my = np.vdot(un, vy @ um)
                g_x += float((mx.real * mx.real + mx.imag * mx.imag) / (de * de))
                g_y += float((my.real * my.real + my.imag * my.imag) / (de * de))
            gxx[ix, iy] = g_x
            gyy[ix, iy] = g_y

            # Band dispersion curvature via nearby eigenvalues for conventional weight
            ex_p = np.linalg.eigvalsh(h_func(kx + dk, ky))[band_index]
            ex_m = np.linalg.eigvalsh(h_func(kx - dk, ky))[band_index]
            ey_p = np.linalg.eigvalsh(h_func(kx, ky + dk))[band_index]
            ey_m = np.linalg.eigvalsh(h_func(kx, ky - dk))[band_index]
            d2ex[ix, iy] = (ex_p - 2.0 * en + ex_m) / (dk * dk)
            d2ey[ix, iy] = (ey_p - 2.0 * en + ey_m) / (dk * dk)

    bw = float(np.max(energies) - np.min(energies))
    # Smooth Fermi-Dirac occupation matching target filling_nu (eliminates discrete k-mesh shell jumps)
    flat_e = energies.ravel()
    if bw < 1e-9:
        weights = np.full_like(flat_e, filling_nu)
    else:
        smear = max(2.0, 0.025 * bw)
        e_lo, e_hi = float(np.min(flat_e)) - 10.0 * smear, float(np.max(flat_e)) + 10.0 * smear
        mu = float(
            optimize.brentq(
                lambda m: float(np.mean(1.0 / (1.0 + np.exp(np.clip((flat_e - m) / smear, -60.0, 60.0))))) - filling_nu,
                e_lo,
                e_hi,
                xtol=1e-9,
            )
        )
        weights = 1.0 / (1.0 + np.exp(np.clip((flat_e - mu) / smear, -60.0, 60.0)))

    # Spin-degenerate conventional weight D_conv = (2 / N_k) sum_k f(E_k) * d^2 E / dk^2
    dx_conv = max(0.0, float(2.0 * np.mean(weights * d2ex.ravel())))
    dy_conv = max(0.0, float(2.0 * np.mean(weights * d2ey.ravel())))
    d_conv = math.sqrt(dx_conv * dy_conv)

    # Integrated dimensionless quantum metric over BZ: M_mu = (1 / pi) * avg_BZ(g_{mu,mu}) * (2*pi)
    # Using Peotta-Torma isolated flat-band formula: D_geom = 4 * nu * (1 - nu) * Delta * <g>_BZ
    avg_gxx = float(np.mean(gxx))
    avg_gyy = float(np.mean(gyy))
    m_xx = 2.0 * math.pi * avg_gxx
    m_yy = 2.0 * math.pi * avg_gyy
    pair_factor = 4.0 * filling_nu * (1.0 - filling_nu)
    dx_geom = 2.0 * pair_factor * gap_mev * avg_gxx
    dy_geom = 2.0 * pair_factor * gap_mev * avg_gyy
    d_geom = math.sqrt(dx_geom * dy_geom)

    d_total = d_conv + d_geom
    frac = d_geom / d_total if d_total > 0 else 0.0
    bkt_k = (math.pi * d_total) / (8.0 * KB_MEV_PER_K)

    return MultibandGeometryResult(
        model_name=model_name,
        band_index=band_index,
        bandwidth_mev=bw,
        integrated_metric_xx=m_xx,
        integrated_metric_yy=m_yy,
        d_conv_mev=d_conv,
        d_geom_mev=d_geom,
        d_total_mev=d_total,
        geometric_fraction=frac,
        bkt_scale_k=bkt_k,
    )


def lieb_gapped_flat_band_hamiltonian(t_mev: float = 100.0, delta_mev: float = 25.0) -> Callable[[float, float], np.ndarray]:
    """3-band staggered Lieb lattice with an exact isolated flat middle band (E_1(k) == 0).

    Hopping dimerization delta opens gaps at the M-point while preserving the exact
    chiral flat band E=0 across the entire Brillouin zone.
    """
    t1 = t_mev + delta_mev
    t2 = t_mev - delta_mev

    def H(kx: float, ky: float) -> np.ndarray:
        fx = t1 + t2 * np.exp(-1j * kx)
        fy = t1 + t2 * np.exp(-1j * ky)
        return np.array(
            [
                [0.0, fx, fy],
                [np.conj(fx), 0.0, 0.0],
                [np.conj(fy), 0.0, 0.0],
            ],
            dtype=complex,
        )

    return H


def mgb2_two_band_hamiltonian(
    t_sigma_mev: float = 320.0,
    t_pi_mev: float = 480.0,
    v_hyb_mev: float = 45.0,
    offset_mev: float = 120.0,
) -> Callable[[float, float], np.ndarray]:
    """Schematic 2-band (sigma + pi) tight-binding benchmark for MgB2."""

    def H(kx: float, ky: float) -> np.ndarray:
        e_sig = -2.0 * t_sigma_mev * (math.cos(kx) + math.cos(ky))
        e_pi = offset_mev - 2.0 * t_pi_mev * (math.cos(kx) + math.cos(ky))
        hyb = v_hyb_mev * (math.sin(kx) - 1j * math.sin(ky))
        return np.array([[e_sig, hyb], [np.conj(hyb), e_pi]], dtype=complex)

    return H


def la3ni2o7_bilayer_hamiltonian(
    strain_pct: float = 0.0,
    t_dx_mev: float = 420.0,
    t_dz_mev: float = 110.0,
    t_perp_mev: float = 580.0,
    v_hyb_mev: float = 210.0,
) -> Callable[[float, float], np.ndarray]:
    """Effective 2-orbital (d_{x^2-y^2} + bonding d_{z^2}) model for bilayer La3Ni2O7.

    Compressive epitaxial strain (strain_pct < 0) enhances in-plane hopping t_dx and
    hybridization while modulating crystal-field splitting between d_{x^2-y^2} and d_{z^2}.
    """
    # Linearized strain deformation potentials (illustrative physical signs)
    t_dx = t_dx_mev * (1.0 - 0.08 * strain_pct)
    t_dz = t_dz_mev * (1.0 - 0.04 * strain_pct)
    v_hyb = v_hyb_mev * (1.0 - 0.06 * strain_pct)
    cf_split = -0.5 * t_perp_mev * (1.0 + 0.12 * strain_pct)

    def H(kx: float, ky: float) -> np.ndarray:
        ex = -2.0 * t_dx * (math.cos(kx) + math.cos(ky))
        ez = cf_split - 2.0 * t_dz * (math.cos(kx) + math.cos(ky))
        # d_{x^2-y^2} - d_{z^2} symmetry hybridization: proportional to cos(kx) - cos(ky)
        v = v_hyb * (math.cos(kx) - math.cos(ky))
        return np.array([[ex, v], [v, ez]], dtype=complex)

    return H


@dataclass(frozen=True)
class JointInterventionReport:
    q00_mev: float
    qa0_mev: float
    q0b_mev: float
    qab_mev: float
    additive_mev: float
    nonadditivity_iab_mev: float


def la3ni2o7_strain_doping_nonadditivity(
    strain_pct: float = -2.0,
    doping_delta_nu: float = 0.15,
    gap_mev: float = 12.0,
    grid_n: int = 32,
) -> JointInterventionReport:
    """Matched 2x2 joint-intervention contrast I_ab on La3Ni2O7 total superfluid weight D_s."""
    nu0 = 0.50
    nu_b = nu0 - doping_delta_nu

    def eval_ds(s_pct: float, nu: float) -> float:
        res = compute_band_quantum_geometry(
            model_name="La3Ni2O7",
            h_func=la3ni2o7_bilayer_hamiltonian(strain_pct=s_pct),
            band_index=0,
            gap_mev=gap_mev,
            filling_nu=nu,
            grid_n=grid_n,
        )
        return res.d_total_mev

    q00 = eval_ds(0.0, nu0)
    qa0 = eval_ds(strain_pct, nu0)
    q0b = eval_ds(0.0, nu_b)
    qab = eval_ds(strain_pct, nu_b)
    additive = qa0 + q0b - q00
    i_ab = qab - qa0 - q0b + q00
    return JointInterventionReport(q00, qa0, q0b, qab, additive, i_ab)


if __name__ == "__main__":
    lieb = compute_band_quantum_geometry("Lieb gapped flat band", lieb_gapped_flat_band_hamiltonian(), 1, gap_mev=10.0, grid_n=32)
    mgb2 = compute_band_quantum_geometry("MgB2 (sigma-like band)", mgb2_two_band_hamiltonian(), 0, gap_mev=7.0, grid_n=32)
    ni = compute_band_quantum_geometry("La3Ni2O7 (ambient)", la3ni2o7_bilayer_hamiltonian(0.0), 0, gap_mev=12.0, grid_n=32)
    for r in (lieb, mgb2, ni):
        print(
            f"{r.model_name:26s} | W={r.bandwidth_mev:6.1f} meV | D_conv={r.d_conv_mev:6.2f} "
            f"| D_geom={r.d_geom_mev:5.2f} | geom_share={100*r.geometric_fraction:5.1f}% | M_xx={r.integrated_metric_xx:.3f}"
        )
    j = la3ni2o7_strain_doping_nonadditivity()
    print(
        f"La3Ni2O7 2x2 strain(-2%) x doping(-0.15): Q00={j.q00_mev:.2f}, Qa0={j.qa0_mev:.2f}, "
        f"Q0b={j.q0b_mev:.2f}, Qab={j.qab_mev:.2f} | additive={j.additive_mev:.2f} | I_ab={j.nonadditivity_iab_mev:+.3f} meV"
    )
