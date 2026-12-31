"""Parametric 2D fractal (Hilbert, Peano) and serpentine interconnect generators.

Computes total trace arc length, geometric uncoiling stretchability bound,
and relative electrical resistance scaling (R / R_0) across fractal orders.
"""

from typing import Dict, Tuple
import numpy as np


def generate_lsystem_curve(
    axiom: str, rules: Dict[str, str], order: int, angle_deg: float, step: float = 1.0
) -> np.ndarray:
    """Expand an L-system string and trace 2D (x, y) coordinates."""
    seq = axiom
    for _ in range(order):
        seq = "".join(rules.get(ch, ch) for ch in seq)

    x, y = 0.0, 0.0
    theta = 0.0
    angle = np.deg2rad(angle_deg)
    pts = [(x, y)]

    for cmd in seq:
        if cmd == "F":
            x += step * np.cos(theta)
            y += step * np.sin(theta)
            pts.append((x, y))
        elif cmd == "+":
            theta += angle
        elif cmd == "-":
            theta -= angle

    coords = np.array(pts, dtype=float)
    # Normalize span along x to unit length [0, 1] for order-to-order comparison
    span_x = coords[:, 0].max() - coords[:, 0].min()
    if span_x > 0:
        coords[:, 0] = (coords[:, 0] - coords[:, 0].min()) / span_x
        coords[:, 1] = (coords[:, 1] - coords[:, 1].min()) / span_x
    return coords


def hilbert_curve(order: int = 2) -> np.ndarray:
    """Generate a 2D Hilbert fractal interconnect of given order."""
    rules = {"A": "-BF+AFA+FB-", "B": "+AF-BFB-FA+"}
    return generate_lsystem_curve("A", rules, order=order, angle_deg=90.0)


def peano_curve(order: int = 1) -> np.ndarray:
    """Generate a 2D Peano fractal interconnect of given order."""
    rules = {
        "L": "LFRFL-F-RFLFR+F+LFRFL",
        "R": "RFLFR+F+LFRFL-F-RFLFR",
    }
    return generate_lsystem_curve("L", rules, order=order, angle_deg=90.0)


def serpentine_arc(num_cycles: int = 4, radius: float = 0.05, arm_length: float = 0.12, pts_per_arc: int = 30) -> np.ndarray:
    """Generate a smooth semicircular-arc serpentine metal trace."""
    xs, ys = [], []
    x_offset = 0.0

    for c in range(num_cycles):
        sign = 1.0 if c % 2 == 0 else -1.0
        # Semicircular arc
        angles = np.linspace(np.pi, 0.0, pts_per_arc) if sign > 0 else np.linspace(np.pi, 2.0 * np.pi, pts_per_arc)
        cx = x_offset + radius
        cy = sign * (arm_length / 2.0)
        xs.extend(cx + radius * np.cos(angles))
        ys.extend(cy + radius * np.sin(angles))

        # Straight vertical transition arm
        x_end = x_offset + 2.0 * radius
        ys_arm = np.linspace(cy, -cy, 10)
        xs.extend(np.full_like(ys_arm, x_end))
        ys.extend(ys_arm)
        x_offset = x_end

    return np.column_stack([xs, ys])


def compute_trace_metrics(coords: np.ndarray) -> Tuple[float, float, float, float]:
    """Return (arc_length, end_to_end_span, max_uncoiling_strain, resistance_ratio)."""
    diffs = np.diff(coords, axis=0)
    arc_length = float(np.sum(np.linalg.norm(diffs, axis=1)))
    span = float(np.linalg.norm(coords[-1] - coords[0]))
    if span < 1e-12:
        span = float(coords[:, 0].max() - coords[:, 0].min())

    # Ideal geometric uncoiling limit before straight-wire stretching begins
    max_uncoiling_strain = (arc_length - span) / span
    # For constant cross-section A and resistivity rho: R / R_straight = L_arc / L_span
    resistance_ratio = arc_length / span
    return arc_length, span, max_uncoiling_strain, resistance_ratio


if __name__ == "__main__":
    print(f"{'Topology':<18} | {'L_arc':>8} | {'Span':>8} | {'Max Uncoil (%)':>15} | {'R / R_straight':>14}")
    print("-" * 74)
    for name, pts in [
        ("Serpentine (4x)", serpentine_arc(num_cycles=4)),
        ("Hilbert Order 1", hilbert_curve(order=1)),
        ("Hilbert Order 2", hilbert_curve(order=2)),
        ("Hilbert Order 3", hilbert_curve(order=3)),
        ("Peano Order 1", peano_curve(order=1)),
        ("Peano Order 2", peano_curve(order=2)),
    ]:
        L_arc, span, eps_max, r_ratio = compute_trace_metrics(pts)
        print(f"{name:<18} | {L_arc:8.3f} | {span:8.3f} | {eps_max * 100:14.1f}% | {r_ratio:13.2f}x")
