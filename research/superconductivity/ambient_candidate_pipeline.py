"""Provenance-Audited 3DSC_MP Clean Frontier & 4-Stage Ambient Light-Element Candidate Pipeline.

Combines:
  1. Automated provenance hygiene on 3DSC_MP (quarantining wide-bandgap semiconductor
     anomalies with DFT band_gap >= 1.0 eV such as Cr1Cu1O2 / mp-510625, bg = 1.66 eV,
     before extracting the clean ambient-pressure Pareto frontier).
  2. Composed 4-stage screening pipeline for ambient-pressure / quench-recoverable
     light-element covalent candidates (B-C sodalite clathrates XB3C3, Li_x BC, MgB2
     derivatives, plus negative controls AlB2 and ambient-decompressed LaH10):
       Stage 1: Metastability-aware hull certificate (E_hull <= 75 meV/atom)
       Stage 2: Dynamical phonon stability (omega_min^2 > 0)
       Stage 3: Matrix-free linearized Matsubara Eliashberg T* & implicit sensitivity
       Stage 4: Engineering feasibility envelope (Carnot W/Q, Pauli H_P, practicality)

Scope boundary: Ambient candidate T* values are model-specific harmonic Eliashberg
estimates from published literature parameterizations (not ab-initio rediscoveries or
experimental claims). All surviving hypotheses require experimental synthesis and the
4-probe verification contract in MATHFORGE.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path

from .eliashberg_operator import PhononSpectrum, solve_t_star_and_sensitivity
from .engineering_envelope import (
    EnvelopePoint,
    build_envelope,
    compute_pareto_frontier,
    elemental_practicality_score,
)
from .threedsc_heldout_benchmark import ThreeDSCRecord, load_3dsc_mp


@dataclass(frozen=True)
class ProvenanceAuditResult:
    total_records: int
    quarantined_wide_gap_count: int
    quarantined_examples: tuple[tuple[str, str, float, float], ...]  # (formula, mp_id, tc, bg_ev)
    clean_frontier: tuple[EnvelopePoint, ...]


def audited_3dsc_pareto_frontier(
    csv_path: Path,
    max_band_gap_ev: float = 1.0,
    max_hull_mev: float = 75.0,
) -> ProvenanceAuditResult:
    """Quarantine wide-bandgap semiconductor database anomalies and extract clean Pareto frontier."""
    recs = load_3dsc_mp(csv_path)
    clean: list[ThreeDSCRecord] = []
    quarantined: list[ThreeDSCRecord] = []
    for r in recs:
        if r.tc_k >= 20.0 and r.band_gap_ev >= max_band_gap_ev:
            quarantined.append(r)
        else:
            clean.append(r)

    quarantined.sort(key=lambda r: -r.tc_k)
    examples = tuple((q.formula, q.material_id, round(q.tc_k, 1), round(q.band_gap_ev, 3)) for q in quarantined[:5])
    env = build_envelope(clean, min_tc_k=4.0)
    frontier = tuple(compute_pareto_frontier(env, max_hull_mev=max_hull_mev))
    return ProvenanceAuditResult(
        total_records=len(recs),
        quarantined_wide_gap_count=len(quarantined),
        quarantined_examples=examples,
        clean_frontier=frontier,
    )


@dataclass(frozen=True)
class AmbientCandidateSpec:
    formula: str
    family: str
    e_hull_0gpa_mev: float
    dynamically_stable_0gpa: bool
    modes: tuple[tuple[float, float], ...]  # (omega_mev, partial_lambda)
    mu_star: float
    provenance_note: str


# Structured panel of ambient / quench-recoverable light-element covalent hypotheses + controls
AMBIENT_LIGHT_ELEMENT_PANEL: tuple[AmbientCandidateSpec, ...] = (
    AmbientCandidateSpec(
        "MgB2", "boride_reference", 0.0, True,
        ((62.0, 0.58), (35.0, 0.29)), 0.12,
        "Established ambient reference (exp Tc = 39 K; Nagamatsu 2001)",
    ),
    AmbientCandidateSpec(
        "SrB3C3 (clathrate, quenched)", "b_c_clathrate", 42.0, True,
        ((68.0, 0.72), (38.0, 0.36)), 0.10,
        "Synthesized ~50 GPa & quench-recoverable to ambient (Zhu et al. 2020 / Strobel group)",
    ),
    AmbientCandidateSpec(
        "La0.5Sr0.5B3C3 (hole-doped clathrate)", "b_c_clathrate", 48.0, True,
        ((72.0, 0.92), (40.0, 0.43)), 0.10,
        "Model hypothesis: hole-tuned B-C sodalite cage at ambient pressure",
    ),
    AmbientCandidateSpec(
        "BaB3C3 (clathrate)", "b_c_clathrate", 52.0, True,
        ((64.0, 0.65), (34.0, 0.31)), 0.10,
        "Alkaline-earth B-C clathrate analog; metastable ambient window",
    ),
    AmbientCandidateSpec(
        "KB3C3 (hole-rich clathrate)", "b_c_clathrate", 68.0, True,
        ((70.0, 0.98), (38.0, 0.42)), 0.11,
        "High-DOS hole-doped B-C clathrate hypothesis (metastable boundary)",
    ),
    AmbientCandidateSpec(
        "Li0.5BC (deintercalated)", "borocarbide", 55.0, True,
        ((85.0, 0.78), (45.0, 0.32)), 0.12,
        "Rosner et al. hole-doped layered borocarbide hypothesis (synthesis disorder challenge)",
    ),
    AmbientCandidateSpec(
        "CaB3C3 (clathrate)", "b_c_clathrate", 60.0, True,
        ((66.0, 0.62), (36.0, 0.28)), 0.10,
        "Calcium-filled B-C cage; ambient metastable hypothesis",
    ),
    AmbientCandidateSpec(
        "AlB2 (control)", "control", 0.0, True,
        ((58.0, 0.12), (30.0, 0.08)), 0.12,
        "Negative control: isostructural to MgB2 without sigma-band holes",
    ),
    AmbientCandidateSpec(
        "LaH10 @ 0 GPa (control)", "polyhydride_control", 190.0, False,
        ((140.0, 1.80), (60.0, 0.60)), 0.13,
        "Negative control: excluded at Stage 1 (hull) & Stage 2 (imaginary phonons at 0 GPa)",
    ),
)


@dataclass(frozen=True)
class ScreenedCandidateResult:
    formula: str
    family: str
    status: str  # "SHORTLISTED" | "EXCLUDED_STAGE1_HULL" | "EXCLUDED_STAGE2_PHONON" | "EXCLUDED_STAGE3_PAIRING"
    e_hull_0gpa_mev: float
    eliashberg_t_star_k: float
    implicit_dt_dtheta_k: float
    carnot_wq_at_op: float
    practicality_score: float
    provenance_note: str


def run_ambient_candidate_pipeline(
    max_hull_mev: float = 75.0,
    min_target_tstar_k: float = 20.0,
) -> list[ScreenedCandidateResult]:
    """Run the composed 4-stage screening pipeline on the ambient light-element panel."""
    out: list[ScreenedCandidateResult] = []
    for c in AMBIENT_LIGHT_ELEMENT_PANEL:
        prac = elemental_practicality_score(c.formula.split(" ")[0])
        if c.e_hull_0gpa_mev > max_hull_mev:
            out.append(ScreenedCandidateResult(c.formula, c.family, "EXCLUDED_STAGE1_HULL", c.e_hull_0gpa_mev, 0.0, 0.0, 0.0, prac, c.provenance_note))
            continue
        if not c.dynamically_stable_0gpa:
            out.append(ScreenedCandidateResult(c.formula, c.family, "EXCLUDED_STAGE2_PHONON", c.e_hull_0gpa_mev, 0.0, 0.0, 0.0, prac, c.provenance_note))
            continue

        spec = PhononSpectrum(name=c.formula, modes=c.modes, mu_star=c.mu_star)
        try:
            rep = solve_t_star_and_sensitivity(spec, t_min_k=0.5, t_max_k=220.0, n_mats=36)
            t_star, sens = rep.t_star_k, rep.implicit_dt_dtheta_k
        except ValueError:
            t_star, sens = 0.0, 0.0

        if t_star < min_target_tstar_k:
            out.append(ScreenedCandidateResult(c.formula, c.family, "EXCLUDED_STAGE3_PAIRING", c.e_hull_0gpa_mev, round(t_star, 2), round(sens, 2), 0.0, prac, c.provenance_note))
            continue

        t_op = max(1.0, 0.7 * t_star)
        carnot = max(0.0, 300.0 / t_op - 1.0)
        out.append(
            ScreenedCandidateResult(
                c.formula, c.family, "SHORTLISTED", c.e_hull_0gpa_mev,
                round(t_star, 2), round(sens, 2), round(carnot, 2), prac, c.provenance_note,
            )
        )
    return sorted(out, key=lambda r: (r.status != "SHORTLISTED", -r.eliashberg_t_star_k))


if __name__ == "__main__":
    csv_path = Path(__file__).resolve().parent.parent / "data" / "3DSC_MP.csv"
    audit = audited_3dsc_pareto_frontier(csv_path)
    print(f"Provenance audit: quarantined {audit.quarantined_wide_gap_count} wide-gap anomalies (top: {audit.quarantined_examples[:3]})")
    print(f"Clean audited 3DSC_MP Pareto frontier ({len(audit.clean_frontier)} compounds):")
    for p in audit.clean_frontier:
        print(f"  {p.formula:28s} ({p.material_id:9s}) | Tc={p.tc_k:6.1f} K | E_hull={p.e_above_hull_mev:5.1f} meV | prac={p.practicality_score:.3f}")
    print("\n4-Stage Ambient Light-Element Pipeline:")
    for r in run_ambient_candidate_pipeline():
        print(
            f"  [{r.status:23s}] {r.formula:38s} | T*={r.eliashberg_t_star_k:6.2f} K "
            f"| dT*/dth={r.implicit_dt_dtheta_k:6.2f} K | E_hull={r.e_hull_0gpa_mev:5.1f} | prac={r.practicality_score:.3f}"
        )
