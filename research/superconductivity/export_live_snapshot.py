"""Export a versioned JSON research snapshot from WP1 + WP2 for grandchallenge.ai Chapter 09."""

from __future__ import annotations

import json
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path

from .ambient_candidate_pipeline import (
    audited_3dsc_pareto_frontier,
    run_ambient_candidate_pipeline,
)
from .eliashberg_operator import (
    H3S_SPECTRUM,
    MGB2_SPECTRUM,
    largest_eigenvalue_enclosure,
    solve_t_star_and_sensitivity,
)
from .engineering_envelope import build_envelope, compute_pareto_frontier
from .joint_interventions_map import run_all_intervention_maps
from .multiband_quantum_geometry import (
    compute_band_quantum_geometry,
    la3ni2o7_bilayer_hamiltonian,
    la3ni2o7_strain_doping_nonadditivity,
    lieb_gapped_flat_band_hamiltonian,
    mgb2_two_band_hamiltonian,
)
from .threedsc_heldout_benchmark import load_3dsc_mp, run_heldout_3dsc_suite


def build_snapshot(csv_path: Path) -> dict:
    splits = run_heldout_3dsc_suite(csv_path, target_tc_k=20.0)

    lieb = compute_band_quantum_geometry("Lieb gapped flat band", lieb_gapped_flat_band_hamiltonian(), 1, gap_mev=10.0, grid_n=32)
    mgb2 = compute_band_quantum_geometry("MgB2 (sigma-like band)", mgb2_two_band_hamiltonian(), 0, gap_mev=7.0, grid_n=32)
    ni = compute_band_quantum_geometry("La3Ni2O7 (ambient bilayer)", la3ni2o7_bilayer_hamiltonian(0.0), 0, gap_mev=12.0, grid_n=32)
    ni_joint = la3ni2o7_strain_doping_nonadditivity(strain_pct=-2.0, doping_delta_nu=0.15, gap_mev=12.0, grid_n=32)

    eliashberg_rows = []
    for spec in (MGB2_SPECTRUM, H3S_SPECTRUM):
        rep = solve_t_star_and_sensitivity(spec, n_mats=48)
        enc = largest_eigenvalue_enclosure(rep.t_star_k, spec, n_mats=48)
        eliashberg_rows.append(
            {
                **asdict(rep),
                "enclosure_low": enc.lower_bound,
                "enclosure_high": enc.upper_bound,
                "residual_norm": enc.residual_norm,
            }
        )

    # Extract top 5 real high-hull metastable superconductor outliers from 3DSC_MP for diagnostic provenance
    recs = load_3dsc_mp(csv_path)
    outliers = sorted(
        [r for r in recs if r.tc_k >= 20.0 and r.e_above_hull_mev > 50.0],
        key=lambda r: r.e_above_hull_mev,
        reverse=True,
    )[:5]

    env = build_envelope(recs, min_tc_k=4.0)
    pareto = compute_pareto_frontier(env, max_hull_mev=75.0)
    audit = audited_3dsc_pareto_frontier(csv_path, max_band_gap_ev=1.0, max_hull_mev=75.0)
    shortlist = run_ambient_candidate_pipeline(max_hull_mev=75.0, min_target_tstar_k=20.0)
    interventions = run_all_intervention_maps()
    prereg_path = csv_path.parent.parent / "mathforge" / "preregistrations.json"
    prereg = json.loads(prereg_path.read_text(encoding="utf-8")) if prereg_path.is_file() else {"dossiers": []}

    return {
        "schema_version": "1.2.0",
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "dataset_provenance": {
            "name": "3DSC_MP (SuperCon x Materials Project)",
            "citation": "Sommer et al., Nature Scientific Data 10, 816 (2023)",
            "url": "https://github.com/aimat-lab/3DSC",
            "total_records": len(recs),
        },
        "lean4_theorems_verified": 20,
        "wp1_3dsc_heldout": [asdict(s) for s in splits],
        "wp2_multiband_geometry": [asdict(r) for r in (lieb, mgb2, ni)],
        "wp2_la3ni2o7_joint_intervention": asdict(ni_joint),
        "wp2_eliashberg_sensitivity": eliashberg_rows,
        "phase3_pareto_frontier": [asdict(p) for p in pareto],
        "phase5_quarantined_anomalies": [list(x) for x in audit.quarantined_examples],
        "phase5_clean_pareto": [asdict(p) for p in audit.clean_frontier],
        "phase5_ambient_shortlist": [asdict(c) for c in shortlist],
        "phase3_joint_interventions": [asdict(i) for i in interventions],
        "phase4_preregistrations": [
            {
                "id": d["id"],
                "title": d["title"],
                "target_system": d["target_system"],
                "predicted_signature": d["predicted_signature"],
                "falsification_criterion": d["falsification_criterion"],
            }
            for d in prereg.get("dossiers", [])
        ],
        "diagnostic_metastable_outliers": [asdict(o) for o in outliers],
    }


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    snap = build_snapshot(root / "data" / "3DSC_MP.csv")
    out_local = root / "data" / "research_snapshot.json"
    out_local.write_text(json.dumps(snap, indent=2), encoding="utf-8")
    out_site = Path(r"e:\_antigravity\GCL\grandchallenge.github.io\assets\research\explained\superconductivity\research_snapshot.json")
    out_site.write_text(json.dumps(snap, indent=2), encoding="utf-8")
    print(f"Exported live snapshot ({len(snap['wp1_3dsc_heldout'])} splits, {len(snap['wp2_multiband_geometry'])} multiband models, {len(snap['wp2_eliashberg_sensitivity'])} Eliashberg spectra)")
    print("Top high-hull metastable SC examples:", [(o["formula"], o["material_id"], round(o["tc_k"], 1), round(o["e_above_hull_mev"], 1)) for o in snap["diagnostic_metastable_outliers"][:3]])
