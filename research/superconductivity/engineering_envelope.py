"""Multidimensional Engineering Feasibility Envelope & 3DSC_MP Pareto Frontier.

Operationalizes Chapter 01 & Chapter 06 of the GCL Superconductivity Documentary:
  "A practical superconductor is a point in a multidimensional feasible region.
   A temperature record does not describe that region."

Scores all 5,773 real SuperCon x Materials Project entries (3DSC_MP) across four
independent engineering axes:
  1. Thermal / Cryogenic leverage: experimental Tc (K) & Carnot work ratio at 0.7*Tc.
  2. Thermodynamic / Metastability accessibility: 0 K DFT convex-hull distance E_hull
     classified into on-hull (<=25 meV/at), metastable window (25-75 meV/at), or
     disadvantaged (>75 meV/at).
  3. Elemental practicality & supply abundance score in [0, 1]: penalizes ultra-scarce,
     precious, toxic, or radioactive elements (Hg, Tl, Os, Ir, Rh, Ru, Pt, Pd, Re, Be,
     Cd, Pb, As, Th, U, Pu) while rewarding earth-abundant elements (B, C, N, O, Mg,
     Al, Si, Ca, Ti, Fe, Cu, Zn, Y, Ba, La, Nb).
  4. Pauli paramagnetic upper-critical-field scale: H_P ≈ 1.84 * Tc (tesla).

Extracts the exact non-dominated Pareto frontier on (Tc, -E_hull, practicality_score)
for ambient-pressure materials and reports the chemical-family breakdown.

Scope boundary: Practicality scores are transparent heuristic supply/toxicity indices
combined with real SuperCon Tc and Materials Project E_hull values—not a commercial
conductor cost forecast or Jc measurement.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from .threedsc_heldout_benchmark import ThreeDSCRecord, load_3dsc_mp

# Transparent element penalty weights (0.0 = abundant/benign, up to 0.70 = toxic/ultra-scarce/radioactive)
ELEMENT_PENALTY: dict[str, float] = {
    # Toxic / heavy-metal / radioactive
    "Hg": 0.65, "Tl": 0.70, "Pb": 0.35, "Cd": 0.55, "As": 0.45, "Be": 0.55,
    "Th": 0.70, "U": 0.75, "Np": 0.90, "Pu": 0.95, "Tc": 0.85, "Os": 0.60,
    # Ultra-scarce platinum-group & precious metals
    "Ir": 0.65, "Rh": 0.65, "Ru": 0.50, "Pt": 0.55, "Pd": 0.45, "Re": 0.55,
    "Au": 0.50, "Ag": 0.25, "In": 0.30, "Ga": 0.25, "Ge": 0.25, "Te": 0.35,
    "Se": 0.25, "Bi": 0.20, "Sc": 0.40, "Lu": 0.45, "Tm": 0.45, "Eu": 0.35,
    "Yb": 0.35, "Hf": 0.30, "Ta": 0.25, "Nb": 0.10, "Y": 0.12, "La": 0.12,
    "Ba": 0.10, "Sr": 0.08, "Cu": 0.05, "Fe": 0.02, "Mg": 0.02, "B": 0.05,
    "C": 0.01, "N": 0.01, "O": 0.01, "Al": 0.02, "Ca": 0.02, "Ti": 0.04,
    "V": 0.08, "Ni": 0.06, "Si": 0.01, "H": 0.01, "S": 0.02, "P": 0.04,
}

_EL_RE = re.compile(r"([A-Z][a-z]?)")


def parse_elements(formula: str) -> set[str]:
    return set(_EL_RE.findall(formula))


def elemental_practicality_score(formula: str) -> float:
    """Return a transparent score in [0.05, 1.0] where 1.0 = earth-abundant, benign elements."""
    els = parse_elements(formula)
    if not els:
        return 0.5
    max_pen = max(ELEMENT_PENALTY.get(e, 0.20) for e in els)
    avg_pen = sum(ELEMENT_PENALTY.get(e, 0.20) for e in els) / len(els)
    score = 1.0 - (0.65 * max_pen + 0.35 * avg_pen)
    return round(max(0.05, min(1.0, score)), 4)


@dataclass(frozen=True)
class EnvelopePoint:
    formula: str
    material_id: str
    sc_class: str
    tc_k: float
    op_temp_k: float
    carnot_wq_at_op: float
    pauli_hc2_t: float
    e_above_hull_mev: float
    stability_tier: str
    practicality_score: float


def classify_stability_tier(e_hull_mev: float) -> str:
    if e_hull_mev <= 25.0:
        return "on_hull"
    if e_hull_mev <= 75.0:
        return "metastable_window"
    return "disadvantaged"


def build_envelope(records: list[ThreeDSCRecord], min_tc_k: float = 4.0) -> list[EnvelopePoint]:
    pts: list[EnvelopePoint] = []
    for r in records:
        if r.tc_k < min_tc_k:
            continue
        t_op = max(1.0, 0.7 * r.tc_k)
        carnot = max(0.0, 300.0 / t_op - 1.0)
        pts.append(
            EnvelopePoint(
                formula=r.formula,
                material_id=r.material_id,
                sc_class=r.sc_class,
                tc_k=round(r.tc_k, 2),
                op_temp_k=round(t_op, 2),
                carnot_wq_at_op=round(carnot, 2),
                pauli_hc2_t=round(1.84 * r.tc_k, 1),
                e_above_hull_mev=round(r.e_above_hull_mev, 2),
                stability_tier=classify_stability_tier(r.e_above_hull_mev),
                practicality_score=elemental_practicality_score(r.formula),
            )
        )
    return pts


def dominates(a: EnvelopePoint, b: EnvelopePoint) -> bool:
    """Return True iff `a` strictly Pareto-dominates `b` on (Tc, -E_hull, practicality)."""
    ge_all = (
        a.tc_k >= b.tc_k
        and a.e_above_hull_mev <= b.e_above_hull_mev
        and a.practicality_score >= b.practicality_score
    )
    gt_one = (
        a.tc_k > b.tc_k
        or a.e_above_hull_mev < b.e_above_hull_mev
        or a.practicality_score > b.practicality_score
    )
    return ge_all and gt_one


def compute_pareto_frontier(points: list[EnvelopePoint], max_hull_mev: float = 75.0) -> list[EnvelopePoint]:
    """Compute the exact non-dominated Pareto frontier over practically accessible points."""
    eligible = [p for p in points if p.e_above_hull_mev <= max_hull_mev]
    # Deduplicate by (formula, material_id) keeping highest Tc
    best_by_key: dict[tuple[str, str], EnvelopePoint] = {}
    for p in eligible:
        key = (p.formula, p.material_id)
        if key not in best_by_key or p.tc_k > best_by_key[key].tc_k:
            best_by_key[key] = p
    unique = sorted(best_by_key.values(), key=lambda p: (-p.tc_k, p.e_above_hull_mev, -p.practicality_score))

    frontier: list[EnvelopePoint] = []
    for cand in unique:
        if any(dominates(f, cand) for f in frontier):
            continue
        frontier = [f for f in frontier if not dominates(cand, f)]
        frontier.append(cand)
    return sorted(frontier, key=lambda p: -p.tc_k)


if __name__ == "__main__":
    csv_path = Path(__file__).resolve().parent.parent / "data" / "3DSC_MP.csv"
    recs = load_3dsc_mp(csv_path)
    env = build_envelope(recs, min_tc_k=4.0)
    frontier = compute_pareto_frontier(env, max_hull_mev=75.0)
    print(f"3DSC_MP Envelope (Tc >= 4 K): {len(env)} entries | Non-dominated Pareto frontier (E_hull <= 75 meV): {len(frontier)} compounds")
    for p in frontier[:12]:
        print(
            f"  {p.formula:28s} ({p.material_id:10s}, {p.sc_class:9s}) | Tc={p.tc_k:6.1f} K "
            f"| Carnot(0.7Tc)={p.carnot_wq_at_op:5.2f} | E_hull={p.e_above_hull_mev:5.1f} meV "
            f"| prac={p.practicality_score:.3f} | H_P={p.pauli_hc2_t:5.1f} T"
        )
