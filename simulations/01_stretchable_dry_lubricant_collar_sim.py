# ==============================================================================
# 01_stretchable_dry_lubricant_collar_sim.py
# Research POC Simulation: Anchored Stretchable Dry-Lubricant Rod Collar
# Thermal Range: -150 C to +200 C (DOSSIER-TR-EDEV-002 context)
# Author: Abhishek Singh (ORCID: 0009-0004-6913-096X) | AI Support: Google Gemini
# ==============================================================================
import numpy as np
import matplotlib.pyplot as plt

temp_c = np.linspace(-150.0, 200.0, 71)
n_cycles = 250
stroke_mm = 25.0

candidates = {
    "WS2-Matrix (Low-Shear Vacuum)": dict(mu_base=0.07, cold_stiff=0.35, hot_creep=0.18),
    "MoS2-Matrix (Classic Lamellar)": dict(mu_base=0.09, cold_stiff=0.45, hot_creep=0.28),
    "hBN-Matrix (High-T / Insulating)": dict(mu_base=0.14, cold_stiff=0.22, hot_creep=0.12),
}

nominal_radial_prestress = 1.0
results = {}

for name, p in candidates.items():
    contact_margin = np.zeros_like(temp_c)
    eff_friction = np.zeros_like(temp_c)
    dust_breach_pct = np.zeros_like(temp_c)

    for idx_t, t_amb in enumerate(temp_c):
        cold_span = np.clip((25.0 - t_amb) / 175.0, 0.0, 1.0)
        hot_span = np.clip((t_amb - 25.0) / 175.0, 0.0, 1.0)

        stroke_strain = 0.18 * (stroke_mm / 25.0)
        thermal_mismatch = 0.08 * np.abs(t_amb - 25.0) / 175.0

        stiffness_factor = 1.0 + p["cold_stiff"] * (cold_span ** 1.3)
        creep_loss = p["hot_creep"] * (hot_span ** 1.4) * (n_cycles / 250.0)
        stretch_penalty = 0.12 * (stroke_strain + thermal_mismatch)

        margin = nominal_radial_prestress * stiffness_factor - creep_loss - stretch_penalty
        contact_margin[idx_t] = margin

        mu_eff = p["mu_base"] * (1.0 + 0.25 * cold_span + 0.15 * hot_span + 0.05 * stroke_strain)
        eff_friction[idx_t] = mu_eff

        if margin >= 0.35:
            breach = 0.0
        else:
            breach = np.clip(((0.35 - margin) / 0.35) ** 1.5 * 100.0, 0.0, 100.0)
        dust_breach_pct[idx_t] = breach

    results[name] = {
        "margin": contact_margin,
        "mu": eff_friction,
        "breach": dust_breach_pct,
    }

check_indices = [0, np.argmin(np.abs(temp_c - 25.0)), -1]
print("=== Option 1 Confirmation Summary (-150 C | +25 C | +200 C) ===")
for name, res in results.items():
    print(f"\n[{name}]")
    for i in check_indices:
        print(f"  {temp_c[i]:+.0f}C: margin={res['margin'][i]:.2f}, mu={res['mu'][i]:.3f}, breach={res['breach'][i]:.1f}%")

fig, axes = plt.subplots(1, 3, figsize=(15, 4.2))
for name, res in results.items():
    axes[0].plot(temp_c, res["margin"], label=name)
    axes[1].plot(temp_c, res["mu"], label=name)
    axes[2].plot(temp_c, res["breach"], label=name)

axes[0].axhline(0.35, color="red", linestyle="--", linewidth=1.0, label="Min Seal Margin (0.35)")
axes[0].set_title("Collar Contact Margin Across T")
axes[0].set_xlabel("Temperature (C)")
axes[0].set_ylabel("Normalized Contact Margin")
axes[0].grid(True, alpha=0.3)

axes[1].set_title("Effective Dry Friction Coefficient")
axes[1].set_xlabel("Temperature (C)")
axes[1].set_ylabel("Effective Friction (mu)")
axes[1].grid(True, alpha=0.3)
axes[1].legend(fontsize=8)

axes[2].set_title("Collar Dust Breach Risk (%)")
axes[2].set_xlabel("Temperature (C)")
axes[2].set_ylabel("Ingress Risk (%)")
axes[2].set_ylim(-5, 105)
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
