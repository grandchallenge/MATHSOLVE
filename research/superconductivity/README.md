# Superconductivity Research Companion (`MATHSOLVE`)

Companion computational modules for the Grand Challenge Labs Superconductivity Documentary
(`grandchallenge/grandchallenge.github.io@99e34d7e2f9c4ced0bd7f746fd52765044180137`)
and Council record `grandchallenge/INTELLECT#146`.

## Modules
- `coherence_bounds.py`: Exact 2D half-filled shared-occupation replay (`233.62 K` vs `366.97 K`, `36.34%` tightening, quadrature rel. err `2.51e-05`), non-half-filled 2D density extension, 3D anisotropic shared-occupation bound (`47.52%` tightening), and schematic 2-band quantum-metric weight estimator.
- `screening_benchmark.py`: Reproducible 400-candidate synthetic benchmark comparing exhaustive evaluation, uncertainty-ranked 50% budget, and decision-directed certificates (convex hull + shared-occupation coherence), demonstrating `70.8%` compute savings with `0` false exclusions when interval bounds are valid.

## Evidence Boundary
Model-specific variational bounds and synthetic benchmarks only; no real-material $T_c$ prediction or room-temperature discovery is claimed.
