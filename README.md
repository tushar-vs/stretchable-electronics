# Fractal Stretchable Electronics Mechanics

Continuum mechanics toolkit and Abaqus FEM reference studying how brittle inorganic conductors (such as Copper and Silicon, with elastic yield strains around 0.3%) achieve 100%+ reversible system-level stretchability via **2D fractal interconnect topologies** bonded to soft elastomeric substrates.

Inspired by the foundational work of Fan, Yeo, Su, Yonggang Huang, and John A. Rogers (*Nature Communications*, 2014): *"Fractal design concepts for stretchable electronics"*.

## Core Mechanics Principle

Rather than stretching the metal axially, space-filling fractal curves (Peano, Hilbert, Moore, Vicsek, Greek Cross) convert large macroscopic substrate strain into **hierarchical uncoiling, in-plane bending, and out-of-plane twisting**—keeping local material strain below the $0.3\%$ elastic limit of copper.

## Repository Contents

- `fractal_geometry.py` — L-system generators for Hilbert and Peano fractal traces plus semicircular serpentines, calculating arc length, geometric uncoiling bounds, and electrical resistance scaling ($R / R_{\text{straight}}$).
- `hyperelastic_mechanics.py` — Finite-strain kinematics ($\mathbf{F}, \mathbf{C}, \mathbf{E}$), incompressible Neo-Hookean and Mooney-Rivlin uniaxial stress-stretch curves for Ecoflex/PDMS, and thin-film bending strain calculations.
- `abaqus_fem_guide.md` — Abaqus CAE modeling specifications (`C3D8RH` hybrid substrate, `S4R` composite shell trace, `NLGEOM = ON`).

## Quick Start

```bash
pip install -r requirements.txt
python fractal_geometry.py
python hyperelastic_mechanics.py
## Design Trade-offs Across Interconnect Topologies

| Topology | Primary Stretch Mode | Area Fill Factor | Electrical Resistance Penalty | Key Application Advantage |
| :--- | :--- | :---: | :---: | :--- |
| **Serpentine** | Uniaxial uncoiling | Low–Moderate | Low | Simple routing between rigid device islands |
| **Hilbert / Moore** | Biaxial / isotropic uncoiling | High | High (longer path) | Conformal epidermal sensors & radio-frequency coils |
| **Peano** | Directionally tunable biaxial | High | High | Matches anisotropic skin/organ strain fields |
| **Vicsek / Greek Cross** | Radial / multi-directional | Moderate | Moderate | Uniform stress distribution around central nodes |

### Governing Trade-off
Increasing fractal order $n$ increases total trace arc length $L_{\text{arc}}$ and expands geometric stretchability, but increases DC electrical resistance linearly ($R = \rho L_{\text{arc}} / A$) and introduces sharper bend radii that require careful arc smoothing to avoid local stress concentrations.

## License

MIT License — Copyright (c) 2026 Tushar V S.
