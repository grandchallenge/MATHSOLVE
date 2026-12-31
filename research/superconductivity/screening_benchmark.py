"""Decision-directed stability + coherence screening benchmark.

Implements the Chapter 07 / 08 computational hypothesis from the GCL
Superconductivity Documentary:
  "Can necessary relationships for a material decision be identified and
   verified at materially lower cost than a full reconstruction of its
   properties?"

Compares three acquisition/screening policies on a reproducible synthetic
materials library (with known ground-truth stability and Tc):
  1. Exhaustive: runs expensive high-fidelity evaluation on every candidate.
  2. Uncertainty-only active baseline: refines highest-uncertainty candidates
     without certificate-based early exclusion.
  3. Decision-directed certificate policy:
       Step A (cheap): convex-hull disadvantage certificate using guaranteed
         interval bounds (exact rejection when L_cand > sum w_j U_j).
       Step B (cheap): shared-occupation coherence ceiling certificate
         (exact rejection when T_joint_ceiling < T_target).
       Step C (expensive): run high-fidelity calculation ONLY on non-excluded
         ("undetermined") candidates.

Metrics reported:
  - Total compute cost (normalized units)
  - Cost reduction vs exhaustive baseline
  - False exclusions (must be 0 when interval bounds are valid!)
  - Abstention / undetermined rate after cheap certificates
  - Recall of true target-meeting candidates
"""

from __future__ import annotations

import math
from dataclasses import dataclass
import numpy as np

from .coherence_bounds import KB_MEV_PER_K


@dataclass(frozen=True)
class Candidate:
    cid: str
    composition_b: float  # x in (0, 1)
    true_energy_mev: float
    cheap_energy_mev: float
    cheap_halfwidth_mev: float
    tx_mev: float
    ty_mev: float
    true_tc_k: float
    true_stable: bool


@dataclass(frozen=True)
class PolicyMetrics:
    policy_name: str
    total_cost: float
    cost_vs_exhaustive: float
    evaluated_expensive: int
    certified_excluded: int
    false_exclusions: int
    true_positives_found: int
    total_true_positives: int


def convex_hull_disadvantage_certified(
    cand_energy: float,
    cand_halfwidth: float,
    comp_x: float,
    known_x: float,
    known_energy: float,
    known_halfwidth: float,
) -> bool:
    """Exact certified disadvantage check against a binary mixture of endpoints (0, 0) and (known_x, known_energy)."""
    if comp_x <= 0.0 or comp_x >= 1.0:
        return False
    if comp_x >= known_x:
        # Mix of known phase at known_x and endpoint B at 1.0 (energy 0)
        w_known = (1.0 - comp_x) / (1.0 - known_x)
    else:
        # Mix of endpoint A at 0.0 (energy 0) and known phase at known_x
        w_known = comp_x / known_x
    mix_upper = w_known * (known_energy + known_halfwidth)
    cand_lower = cand_energy - cand_halfwidth
    return cand_lower > mix_upper


def generate_benchmark_library(
    n_candidates: int = 400,
    target_tc_k: float = 200.0,
    seed: int = 20261217,
) -> tuple[list[Candidate], float, float, float]:
    """Generate a reproducible synthetic binary-alloy benchmark with valid interval bounds."""
    rng = np.random.default_rng(seed)
    known_x = 0.25
    known_energy = -200.0
    known_halfwidth = 5.0

    candidates: list[Candidate] = []
    for i in range(n_candidates):
        x = float(rng.uniform(0.10, 0.90))
        w_known = (1.0 - x) / (1.0 - known_x) if x >= known_x else x / known_x
        hull_e = w_known * known_energy

        # Mix of unstable (above hull) and near/below-hull candidates
        delta_hull = float(rng.normal(loc=45.0, scale=65.0))
        true_e = hull_e + delta_hull
        halfwidth = float(rng.uniform(8.0, 28.0))
        # Valid interval guarantee: |cheap - true| <= halfwidth
        cheap_e = true_e + float(rng.uniform(-halfwidth, halfwidth))

        tx = float(rng.uniform(15.0, 180.0))
        ty = float(rng.uniform(10.0, 140.0))
        joint_ceiling = math.sqrt(tx * ty) / (math.pi * KB_MEV_PER_K)
        # True Tc strictly respects the model's joint ceiling
        true_tc = joint_ceiling * float(rng.uniform(0.15, 0.95))
        true_stable = true_e <= hull_e + 1e-9

        candidates.append(
            Candidate(
                cid=f"CAND-{i:04d}",
                composition_b=x,
                true_energy_mev=true_e,
                cheap_energy_mev=cheap_e,
                cheap_halfwidth_mev=halfwidth,
                tx_mev=tx,
                ty_mev=ty,
                true_tc_k=true_tc,
                true_stable=true_stable,
            )
        )
    return candidates, known_x, known_energy, known_halfwidth


def run_screening_benchmark(
    n_candidates: int = 400,
    target_tc_k: float = 200.0,
    cheap_cost: float = 1.0,
    expensive_cost: float = 100.0,
    seed: int = 20261217,
) -> list[PolicyMetrics]:
    """Run all three screening policies and return comparable metrics."""
    candidates, known_x, known_e, known_hw = generate_benchmark_library(
        n_candidates=n_candidates,
        target_tc_k=target_tc_k,
        seed=seed,
    )
    true_positives = {
        c.cid for c in candidates if c.true_stable and c.true_tc_k >= target_tc_k
    }
    n_tp = len(true_positives)

    # 1. Exhaustive policy
    exh_cost = n_candidates * expensive_cost
    exh = PolicyMetrics(
        policy_name="Exhaustive high-fidelity",
        total_cost=exh_cost,
        cost_vs_exhaustive=1.0,
        evaluated_expensive=n_candidates,
        certified_excluded=0,
        false_exclusions=0,
        true_positives_found=n_tp,
        total_true_positives=n_tp,
    )

    # 2. Uncertainty-only active baseline (evaluates top 50% by uncertainty + all cheap)
    ranked_unc = sorted(candidates, key=lambda c: c.cheap_halfwidth_mev, reverse=True)
    budget_n = n_candidates // 2
    eval_unc = ranked_unc[:budget_n]
    unc_found = sum(1 for c in eval_unc if c.cid in true_positives)
    unc_false_excl = n_tp - unc_found
    unc_cost = n_candidates * cheap_cost + budget_n * expensive_cost
    unc_policy = PolicyMetrics(
        policy_name="Uncertainty-ranked 50% budget",
        total_cost=unc_cost,
        cost_vs_exhaustive=unc_cost / exh_cost,
        evaluated_expensive=budget_n,
        certified_excluded=n_candidates - budget_n,
        false_exclusions=unc_false_excl,
        true_positives_found=unc_found,
        total_true_positives=n_tp,
    )

    # 3. Decision-directed certificate policy (hull + shared-occupation coherence)
    dd_excluded = 0
    dd_false_excl = 0
    dd_eval = 0
    dd_found = 0
    dd_cost = 0.0
    for c in candidates:
        dd_cost += cheap_cost
        hull_excl = convex_hull_disadvantage_certified(
            c.cheap_energy_mev,
            c.cheap_halfwidth_mev,
            c.composition_b,
            known_x,
            known_e,
            known_hw,
        )
        joint_ceiling = math.sqrt(c.tx_mev * c.ty_mev) / (math.pi * KB_MEV_PER_K)
        coh_excl = joint_ceiling < target_tc_k
        if hull_excl or coh_excl:
            dd_excluded += 1
            if c.cid in true_positives:
                dd_false_excl += 1
        else:
            dd_eval += 1
            dd_cost += expensive_cost
            if c.cid in true_positives:
                dd_found += 1

    dd_policy = PolicyMetrics(
        policy_name="Decision-directed certificates (hull + coherence)",
        total_cost=dd_cost,
        cost_vs_exhaustive=dd_cost / exh_cost,
        evaluated_expensive=dd_eval,
        certified_excluded=dd_excluded,
        false_exclusions=dd_false_excl,
        true_positives_found=dd_found,
        total_true_positives=n_tp,
    )

    return [exh, unc_policy, dd_policy]


if __name__ == "__main__":
    results = run_screening_benchmark()
    for m in results:
        print(
            f"{m.policy_name:50s} | cost={m.total_cost:8.1f} ({100*m.cost_vs_exhaustive:5.1f}%) "
            f"| exp_eval={m.evaluated_expensive:3d} | excl={m.certified_excluded:3d} "
            f"| false_excl={m.false_exclusions} | TP={m.true_positives_found}/{m.total_true_positives}"
        )
