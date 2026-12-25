"""Real-materials superconductivity screening benchmark (Materials Project / SuperCon / JARVIS-DFT panel).

Moves beyond synthetic random alloys to evaluate decision-directed certificate screening
on a curated 24-compound panel of real published materials at ambient pressure (0 GPa),
spanning:
  - Ambient-pressure established superconductors (MgB2, Nb, Nb3Sn, Nb3Ge, YBCO, LSCO, etc.)
  - Megabar polyhydrides evaluated at 0 GPa (H3S, LaH10, YH9, CaH6 — thermodynamically
    disadvantaged against decomposition at ambient pressure)
  - Non-superconducting / competing-order / artifact controls (La2CuO4, Cu2S, AlB2, TiB2, etc.)

Tests Chapter 07 & 08's computational hypothesis under realistic DFT formation-energy
uncertainties (sigma_DFT ~ 25-40 meV/atom, cf. Hautier et al. 2012, Novick et al. 2024):
  - Evaluates compute savings, recall, abstention rate, and false exclusions across
    interval-calibration widths (1.0x, 1.5x, 2.0x, 2.5x sigma_DFT).
  - Explicitly exposes when under-calibrated DFT intervals cause false exclusions.

Scope boundary: Literature reference values are compiled for methodological benchmarking
of screening policies, not as a live Materials Project API sync or new material prediction.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
import numpy as np

KB_MEV_PER_K = 8.617333262145e-2


@dataclass(frozen=True)
class RealMaterial:
    formula: str
    family: str
    e_hull_0gpa_mev: float      # Published/reference energy above ambient convex hull (meV/atom)
    exp_tc_0gpa_k: float        # Established experimental Tc at ambient pressure (K; 0 if non-SC)
    eff_tx_mev: float           # Effective in-plane hopping / bandwidth proxy (meV)
    eff_ty_mev: float           # Effective transverse hopping proxy (meV)
    metastable_synthesized: bool
    source_note: str


# Curated 24-compound ambient-pressure reference panel
REAL_MATERIALS_PANEL: tuple[RealMaterial, ...] = (
    # Ambient-pressure established superconductors
    RealMaterial("MgB2", "conventional", 0.0, 39.0, 420.0, 420.0, False, "Nagamatsu 2001; on ambient hull"),
    RealMaterial("Nb", "conventional", 0.0, 9.3, 350.0, 350.0, False, "Elemental bcc reference"),
    RealMaterial("Nb3Sn", "conventional", 0.0, 18.0, 260.0, 260.0, False, "A15 alloy; on ambient hull"),
    RealMaterial("Nb3Ge", "conventional", 18.0, 23.2, 240.0, 240.0, True, "A15 metastable thin-film phase"),
    RealMaterial("NbN", "conventional", 0.0, 16.0, 310.0, 310.0, False, "Rocksalt nitride; on hull"),
    RealMaterial("V3Si", "conventional", 0.0, 17.1, 250.0, 250.0, False, "A15 silicide; on hull"),
    RealMaterial("YBa2Cu3O7", "cuprate", 0.0, 93.0, 380.0, 380.0, False, "Wu 1987; layered cuprate"),
    RealMaterial("La1.85Sr0.15CuO4", "cuprate", 0.0, 38.0, 340.0, 340.0, False, "Doped 214 cuprate"),
    RealMaterial("HgBa2Ca2Cu3O8", "cuprate", 5.0, 133.0, 400.0, 400.0, False, "Schilling 1993; ambient cuprate"),
    RealMaterial("LaFeAsO0.89F0.11", "iron-based", 0.0, 26.0, 220.0, 220.0, False, "Kamihara 2008; 1111 pnictide"),
    RealMaterial("FeSe", "iron-based", 0.0, 8.5, 180.0, 180.0, False, "Bulk tetragonal chalcogenide"),
    RealMaterial("Ba0.6K0.4BiO3", "conventional", 0.0, 30.0, 290.0, 290.0, False, "3D bismuthate superconductor"),
    RealMaterial("CaC6", "conventional", 0.0, 11.5, 160.0, 90.0, False, "Intercalated graphite"),
    # High-pressure polyhydrides evaluated at ambient 0 GPa (unstable against H2 loss)
    RealMaterial("H3S (Im-3m @ 0 GPa)", "polyhydride", 145.0, 0.0, 650.0, 650.0, False, "Decomposes to H2S+H2 at 0 GPa"),
    RealMaterial("LaH10 (Fm-3m @ 0 GPa)", "polyhydride", 190.0, 0.0, 520.0, 520.0, False, "Requires ~170 GPa stabilization"),
    RealMaterial("YH9 (P63/mmc @ 0 GPa)", "polyhydride", 175.0, 0.0, 480.0, 480.0, False, "Requires >150 GPa stabilization"),
    RealMaterial("CaH6 (Im-3m @ 0 GPa)", "polyhydride", 160.0, 0.0, 500.0, 500.0, False, "Requires >150 GPa stabilization"),
    # Non-superconducting, competing-order, low-stiffness, or artifact controls
    RealMaterial("La2CuO4 (undoped)", "cuprate", 0.0, 0.0, 1.0, 1.0, False, "AFM Mott insulator; negligible coherent superfluid stiffness"),
    RealMaterial("Cu2S (LK-99 impurity)", "control", 0.0, 0.0, 0.5, 0.5, False, "Semiconducting structural resistivity transition, not SC"),
    RealMaterial("AlB2", "conventional", 0.0, 0.0, 300.0, 300.0, False, "Isostructural to MgB2; no sigma-band holes"),
    RealMaterial("TiB2", "conventional", 0.0, 0.0, 280.0, 280.0, False, "Stable boride; non-superconducting"),
    RealMaterial("BeB2", "conventional", 12.0, 0.7, 90.0, 90.0, False, "Very low Tc boride control"),
    RealMaterial("MgB4", "conventional", 85.0, 0.0, 45.0, 45.0, False, "Thermodynamically disadvantaged / insulating"),
    RealMaterial("NbO2", "control", 0.0, 0.0, 1.5, 1.5, False, "Peierls-distorted insulator; non-SC"),
)


@dataclass(frozen=True)
class CalibrationSweepRow:
    interval_multiplier: float
    hull_tolerance_mev: float
    total_cost: float
    cost_fraction_vs_exhaustive: float
    excluded_hull: int
    excluded_coherence: int
    evaluated_high_fidelity: int
    false_exclusions: int
    true_positives_found: int
    total_true_positives: int


def run_real_data_calibration_sweep(
    target_tc_k: float = 20.0,
    hull_stability_cutoff_mev: float = 25.0,
    dft_sigma_mev: float = 25.0,
    cheap_cost: float = 1.0,
    expensive_cost: float = 100.0,
    seed: int = 20261225,
) -> list[CalibrationSweepRow]:
    """Evaluate decision-directed screening across DFT uncertainty interval multipliers.

    A candidate is a true positive (ambient practical target) iff:
      e_hull_0gpa_mev <= hull_stability_cutoff_mev  AND  exp_tc_0gpa_k >= target_tc_k.
    A noisy cheap DFT surrogate estimates e_hull_hat = e_hull + N(0, dft_sigma_mev).
    The hull certificate excludes a candidate when:
      e_hull_hat - (mult * dft_sigma_mev) > hull_stability_cutoff_mev.
    The coherence certificate excludes a candidate when:
      sqrt(tx * ty) / (pi * k_B) < target_tc_k.
    """
    rng = np.random.default_rng(seed)
    # Fixed noisy surrogate realization across multipliers for fair comparison
    noise = rng.normal(0.0, dft_sigma_mev, size=len(REAL_MATERIALS_PANEL))
    true_positives = {
        m.formula
        for m in REAL_MATERIALS_PANEL
        if m.e_hull_0gpa_mev <= hull_stability_cutoff_mev and m.exp_tc_0gpa_k >= target_tc_k
    }
    n_tp = len(true_positives)
    exh_cost = len(REAL_MATERIALS_PANEL) * expensive_cost

    rows: list[CalibrationSweepRow] = []
    for mult in (0.5, 1.0, 1.5, 2.0, 2.5):
        halfwidth = mult * dft_sigma_mev
        excl_hull = 0
        excl_coh = 0
        eval_hf = 0
        false_excl = 0
        tp_found = 0
        cost = 0.0

        for m, eps in zip(REAL_MATERIALS_PANEL, noise):
            cost += cheap_cost
            e_hat = m.e_hull_0gpa_mev + float(eps)
            hull_excl = (e_hat - halfwidth) > hull_stability_cutoff_mev
            joint_ceiling = math.sqrt(m.eff_tx_mev * m.eff_ty_mev) / (math.pi * KB_MEV_PER_K)
            coh_excl = joint_ceiling < target_tc_k

            if hull_excl:
                excl_hull += 1
                if m.formula in true_positives:
                    false_excl += 1
            elif coh_excl:
                excl_coh += 1
                if m.formula in true_positives:
                    false_excl += 1
            else:
                eval_hf += 1
                cost += expensive_cost
                if m.formula in true_positives:
                    tp_found += 1

        rows.append(
            CalibrationSweepRow(
                interval_multiplier=mult,
                hull_tolerance_mev=hull_stability_cutoff_mev,
                total_cost=cost,
                cost_fraction_vs_exhaustive=cost / exh_cost,
                excluded_hull=excl_hull,
                excluded_coherence=excl_coh,
                evaluated_high_fidelity=eval_hf,
                false_exclusions=false_excl,
                true_positives_found=tp_found,
                total_true_positives=n_tp,
            )
        )
    return rows


if __name__ == "__main__":
    print(f"Real-Materials Panel ({len(REAL_MATERIALS_PANEL)} compounds, target Tc >= 20 K, E_hull <= 25 meV/atom):")
    for r in run_real_data_calibration_sweep():
        print(
            f"  interval={r.interval_multiplier:.1f}σ | cost={r.total_cost:6.1f} ({100*r.cost_fraction_vs_exhaustive:5.1f}%) "
            f"| excl_hull={r.excluded_hull} excl_coh={r.excluded_coherence} | HF_eval={r.evaluated_high_fidelity:2d} "
            f"| false_excl={r.false_exclusions} | TP={r.true_positives_found}/{r.total_true_positives}"
        )
