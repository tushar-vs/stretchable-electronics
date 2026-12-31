# Abaqus CAE Setup: Fractal Interconnects on Hyperelastic Substrates

Reference finite element modeling workflow for simulating large-deformation uncoiling, out-of-plane buckling, and peak principal strain in thin metal fractal traces bonded to an elastomeric substrate.

## 1. Material Constitutive Models
- **Copper (Cu) Interconnect:** Linear elastic ($E = 119\text{ GPa}$, $\nu = 0.34$) with elastic stretchability evaluated at the $0.3\%$ yield strain criterion (or elastic-plastic with $\sigma_y \approx 357\text{ MPa}$ for fracture studies).
- **Polyimide (PI) Encapsulation:** Linear elastic ($E = 2.5\text{ GPa}$, $\nu = 0.34$) sandwiching the Cu layer to keep the metal near the neutral mechanical plane.
- **Elastomer Substrate (Ecoflex / PDMS):** Incompressible hyperelastic Mooney-Rivlin or Ogden strain-energy potential ($D_1 = 0$ or near-zero compressibility).

## 2. Element Types & Mesh Strategy
| Component | Abaqus Element | Rationale |
| :--- | :--- | :--- |
| **Elastomer Substrate** | `C3D8RH` | 8-node linear brick, reduced integration, **hybrid formulation** to prevent volumetric locking in incompressible rubber. |
| **Cu / PI Fractal Trace** | `S4R` (composite shell) | Thin trace aspect ratio ($h \ll w$) accurately captures bending and twisting without shear locking. |

## 3. Interactions & Analysis Step
- **Bonding:** `Tie` constraint between the bottom surface of the PI/Cu fractal shell and the top face of the elastomeric substrate (or partially bonded islands with freestanding serpentine bridges).
- **Step Configuration:** `Static, General` with **`NLGEOM = ON`** (mandatory for finite rotations and geometric uncoiling).
- **Stabilization:** Enable small automatic damping or artificial stabilization (energy ratio less than 1%) to smoothly traverse local out-of-plane buckling bifurcations.

## 4. Key Field Outputs
- `LE, Max. Principal` in the Cu layer to identify the onset of plastic yielding ($0.3\%$) and determine maximum elastic stretchability $\varepsilon_{\text{elastic}}$.
- `U` (displacement magnitude) to track out-of-plane buckling amplitude during uniaxial and biaxial loading.
