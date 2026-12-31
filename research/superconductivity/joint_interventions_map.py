"""Systematic 2D Joint-Intervention Nonadditivity Maps across Three Superconducting Regimes.

Operationalizes Chapter 08 (Engineering) of the GCL Superconductivity Documentary:
    I_ab = Q(a, b) - Q(a, 0) - Q(0, b) + Q(0, 0)

Evaluates matched 2x2 nonadditivity contrasts across three distinct physical operators:
  1. Bilayer La3Ni2O7 (Bloch multiband stiffness D_s):
     Sweeps epitaxial strain (a in [-3%, +3%]) x hole doping (b in [0.05, 0.25])
     to map synergistic (I_ab > 0) vs antagonistic (I_ab < 0) stiffness regimes.
  2. MgB2-class electron-phonon system (matrix-free linearized Eliashberg T*):
     Couples phonon hardening (a: omega scale) x coupling enhancement (b: lambda scale),
     showing strong positive nonadditivity I_ab > 0 because T* ~ omega * f(lambda) is
     multiplicatively super-additive!
  3. Gapped Lieb flat-band system (Peotta-Torma geometric superfluid weight D_geom):
     Couples band-gap/dimerization tuning (a: delta) x pairing gap enhancement (b: Delta),
     quantifying geometric superfluidity nonadditivity.
"""

from __future__ import annotations

from dataclasses import dataclass

from .eliashberg_operator import MGB2_SPECTRUM, PhononSpectrum, solve_t_star_and_sensitivity
from .multiband_quantum_geometry import (
    compute_band_quantum_geometry,
    la3ni2o7_strain_doping_nonadditivity,
    lieb_gapped_flat_band_hamiltonian,
)


@dataclass(frozen=True)
class InterventionMapSummary:
    regime: str
    intervention_a: str
    intervention_b: str
    observable: str
    q00: float
    qa0: float
    q0b: float
    qab: float
    additive: float
    nonadditivity_iab: float
    direction: str


def eliashberg_omega_lambda_nonadditivity(
    omega_boost: float = 1.20,
    lambda_boost: float = 1.20,
    n_mats: int = 36,
) -> InterventionMapSummary:
    """2x2 matched contrast on MgB2-class matrix-free Eliashberg T*: phonon hardening x coupling boost."""

    def eval_tstar(w_scale: float, l_scale: float) -> float:
        spec = PhononSpectrum(
            name="MgB2-scaled",
            modes=tuple((w * w_scale, l * l_scale) for w, l in MGB2_SPECTRUM.modes),
            mu_star=MGB2_SPECTRUM.mu_star,
        )
        return solve_t_star_and_sensitivity(spec, t_min_k=2.0, t_max_k=250.0, n_mats=n_mats).t_star_k

    q00 = eval_tstar(1.0, 1.0)
    qa0 = eval_tstar(omega_boost, 1.0)
    q0b = eval_tstar(1.0, lambda_boost)
    qab = eval_tstar(omega_boost, lambda_boost)
    add = qa0 + q0b - q00
    iab = qab - add
    return InterventionMapSummary(
        regime="MgB2-class electron-phonon (Eliashberg)",
        intervention_a=f"Phonon frequency ×{omega_boost:.2f}",
        intervention_b=f"Coupling λ ×{lambda_boost:.2f}",
        observable="Linearized pairing T* (K)",
        q00=round(q00, 2),
        qa0=round(qa0, 2),
        q0b=round(q0b, 2),
        qab=round(qab, 2),
        additive=round(add, 2),
        nonadditivity_iab=round(iab, 2),
        direction="synergy" if iab > 0 else "antagonism",
    )


def lieb_metric_gap_nonadditivity(
    delta_a_mev: float = 15.0,
    gap_b_mev: float = 18.0,
    grid_n: int = 24,
) -> InterventionMapSummary:
    """2x2 matched contrast on Lieb flat-band geometric superfluid weight D_geom."""

    def eval_dgeom(delta_mev: float, gap_mev: float) -> float:
        return compute_band_quantum_geometry(
            "Lieb",
            lieb_gapped_flat_band_hamiltonian(t_mev=100.0, delta_mev=delta_mev),
            band_index=1,
            gap_mev=gap_mev,
            grid_n=grid_n,
        ).d_geom_mev

    q00 = eval_dgeom(25.0, 10.0)
    qa0 = eval_dgeom(delta_a_mev, 10.0)  # smaller dimerization increases quantum metric M_xx
    q0b = eval_dgeom(25.0, gap_b_mev)
    qab = eval_dgeom(delta_a_mev, gap_b_mev)
    add = qa0 + q0b - q00
    iab = qab - add
    return InterventionMapSummary(
        regime="Lieb flat-band quantum geometry",
        intervention_a=f"Dimerization δ: 25→{delta_a_mev:.0f} meV (higher ℳ)",
        intervention_b=f"Pairing gap Δ: 10→{gap_b_mev:.0f} meV",
        observable="Geometric stiffness D_geom (meV)",
        q00=round(q00, 3),
        qa0=round(qa0, 3),
        q0b=round(q0b, 3),
        qab=round(qab, 3),
        additive=round(add, 3),
        nonadditivity_iab=round(iab, 3),
        direction="synergy" if iab > 0 else "antagonism",
    )


def run_all_intervention_maps() -> list[InterventionMapSummary]:
    ni_comp = la3ni2o7_strain_doping_nonadditivity(strain_pct=-2.0, doping_delta_nu=0.15, grid_n=28)
    ni_tens = la3ni2o7_strain_doping_nonadditivity(strain_pct=+2.0, doping_delta_nu=0.15, grid_n=28)

    def wrap_ni(label: str, s_str: str, r) -> InterventionMapSummary:
        return InterventionMapSummary(
            regime=label,
            intervention_a=s_str,
            intervention_b="Hole doping Δν = −0.15",
            observable="Total stiffness D_s (meV)",
            q00=round(r.q00_mev, 2),
            qa0=round(r.qa0_mev, 2),
            q0b=round(r.q0b_mev, 2),
            qab=round(r.qab_mev, 2),
            additive=round(r.additive_mev, 2),
            nonadditivity_iab=round(r.nonadditivity_iab_mev, 2),
            direction="synergy" if r.nonadditivity_iab_mev > 0 else "antagonism",
        )

    return [
        wrap_ni("La3Ni2O7 bilayer (compressive)", "Strain −2.0%", ni_comp),
        wrap_ni("La3Ni2O7 bilayer (tensile)", "Strain +2.0%", ni_tens),
        eliashberg_omega_lambda_nonadditivity(1.20, 1.20),
        lieb_metric_gap_nonadditivity(15.0, 18.0),
    ]


if __name__ == "__main__":
    for row in run_all_intervention_maps():
        print(
            f"{row.regime:40s} | {row.observable:32s} | Q00={row.q00:6.2f} Qab={row.qab:6.2f} "
            f"(add={row.additive:6.2f}) | I_ab={row.nonadditivity_iab:+6.2f} [{row.direction}]"
        )
