"""Continuum mechanics models for stretchable electronics on elastomeric substrates.

Covers finite-strain kinematics (F, C, E), incompressible Neo-Hookean and
Mooney-Rivlin substrate stresses, and bending-dominated trace strain limits.
"""

from dataclasses import dataclass
import numpy as np
import matplotlib.pyplot as plt


@dataclass(frozen=True)
class ElastomerParams:
    name: str
    c10_kpa: float  # Mooney-Rivlin C10 (kPa); for Neo-Hookean, mu = 2 * C10
    c01_kpa: float  # Mooney-Rivlin C01 (kPa); 0.0 for Neo-Hookean


# Representative soft elastomeric substrates
ECOFLEX_0030 = ElastomerParams(name="Ecoflex 00-30", c10_kpa=10.0, c01_kpa=2.5)
PDMS_10_1 = ElastomerParams(name="PDMS (10:1)", c10_kpa=280.0, c01_kpa=45.0)


def uniaxial_kinematics(stretch: float):
    """Return deformation gradient F, right Cauchy-Green C, and Green-Lagrange E
    for incompressible uniaxial tension (det(F) = 1)."""
    lam_lat = 1.0 / np.sqrt(stretch)
    F = np.diag([stretch, lam_lat, lam_lat])
    C = F.T @ F
    E = 0.5 * (C - np.eye(3))
    return F, C, E


def neo_hookean_uniaxial(lam: np.ndarray, mu_kpa: float):
    """Return (nominal_stress_P11, cauchy_stress_sigma11) in kPa."""
    p11 = mu_kpa * (lam - lam ** (-2))
    sigma11 = mu_kpa * (lam ** 2 - lam ** (-1))
    return p11, sigma11


def mooney_rivlin_uniaxial(lam: np.ndarray, c10_kpa: float, c01_kpa: float):
    """Return (nominal_stress_P11, cauchy_stress_sigma11) in kPa."""
    p11 = 2.0 * (c10_kpa + c01_kpa / lam) * (lam - lam ** (-2))
    sigma11 = lam * p11
    return p11, sigma11


def thin_film_bending_strain(thickness_m: float, radius_of_curvature_m: float) -> float:
    """Peak surface bending strain in a thin metal trace (neutral plane at mid-thickness)."""
    return thickness_m / (2.0 * radius_of_curvature_m)


def plot_substrate_curves(save_path: str = "hyperelastic_response.png"):
    """Plot uniaxial nominal and true (Cauchy) stress-stretch curves up to 200% strain."""
    lam = np.linspace(1.0, 3.0, 200)
    eng_strain_pct = (lam - 1.0) * 100.0

    p_eco, s_eco = mooney_rivlin_uniaxial(lam, ECOFLEX_0030.c10_kpa, ECOFLEX_0030.c01_kpa)
    p_nh, s_nh = neo_hookean_uniaxial(lam, mu_kpa=2.0 * ECOFLEX_0030.c10_kpa)

    plt.figure(figsize=(8, 4.5), dpi=150)
    plt.plot(eng_strain_pct, p_eco, label="Ecoflex Mooney-Rivlin (Nominal P11)", linewidth=2.0)
    plt.plot(eng_strain_pct, s_eco, "--", label="Ecoflex Mooney-Rivlin (Cauchy sigma11)", linewidth=2.0)
    plt.plot(eng_strain_pct, p_nh, ":", label="Neo-Hookean Reference (Nominal P11)", linewidth=1.8)
    plt.xlabel("Applied Engineering Strain (%)")
    plt.ylabel("Stress (kPa)")
    plt.title("Incompressible Hyperelastic Substrate Response (Uniaxial Tension)")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_path)
    print(f"Saved hyperelastic response plot to {save_path}")


if __name__ == "__main__":
    F, C, E = uniaxial_kinematics(stretch=2.0)
    print("At 100% uniaxial stretch (lambda = 2.0):")
    print("  diag(F) =", np.round(np.diag(F), 4))
    print("  diag(E) =", np.round(np.diag(E), 4))

    # Example: 0.3 um Cu trace bent to a 100 um radius of curvature
    eps_b = thin_film_bending_strain(thickness_m=0.3e-6, radius_of_curvature_m=100e-6)
    print(f"Peak bending strain (h=0.3 um, R=100 um): {eps_b * 100:.3f}% (Cu yield ~0.3%)")
    plot_substrate_curves()
