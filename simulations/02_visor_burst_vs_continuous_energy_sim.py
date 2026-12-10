# ==============================================================================
# 02_visor_burst_vs_continuous_energy_sim.py
# Research POC Simulation: Visor-Priority Burst vs. Continuous Suit Field
# Includes ~20% Stubborn Residue Floor & Pressurized Chamber Capture Check
# Author: Abhishek Singh (ORCID: 0009-0004-6913-096X) | AI Support: Google Gemini
# ==============================================================================
import numpy as np
import matplotlib.pyplot as plt

t_total_s = 7200.0
dt = 1.0
t = np.arange(0.0, t_total_s + dt, dt)
n_steps = len(t)

p_full_continuous_w = 18.0
p_visor_burst_w = 4.5
STUBBORN_FLOOR = 0.20

event_times = np.array([600, 1450, 2300, 3400, 4600, 5800, 6850])

power_a_w = np.full(n_steps, p_full_continuous_w)
energy_a_wh = np.cumsum(power_a_w) * (dt / 3600.0)
visor_residue_a = STUBBORN_FLOOR + 0.12 * np.exp(-np.mod(t, 900.0) / 220.0)

active_b = np.zeros(n_steps, dtype=bool)
for et in event_times:
    active_b |= (t >= et) & (t < et + 12.0)
active_b |= (t >= 7140.0) & (t < 7160.0)

power_b_w = np.where(active_b, p_visor_burst_w, 0.0)
energy_b_wh = np.cumsum(power_b_w) * (dt / 3600.0)

visor_residue_b = np.zeros(n_steps)
visor_residue_b[0] = 0.28
for idx_i in range(1, n_steps):
    if active_b[idx_i]:
        visor_residue_b[idx_i] = max(STUBBORN_FLOOR, visor_residue_b[idx_i - 1] * 0.86)
    else:
        near_event = np.any(np.abs(t[idx_i] - event_times) < 40.0)
        gain = 0.012 if near_event else 0.00015
        visor_residue_b[idx_i] = np.clip(visor_residue_b[idx_i - 1] + gain, STUBBORN_FLOOR, 0.42)

initial_chamber_residue = 100.0
entrainment_frac = 0.92
filter_capture_frac = 0.96
captured_in_filter = initial_chamber_residue * entrainment_frac * filter_capture_frac
re_deposited_or_unentrained = initial_chamber_residue - captured_in_filter

total_e_a = energy_a_wh[-1]
total_e_b = energy_b_wh[-1]
savings_pct = (1.0 - total_e_b / total_e_a) * 100.0

print("=== Walk-to-Chamber Suit Power & Visor Burst Summary ===")
print(f"Continuous Full-Area Suit Energy : {total_e_a:.2f} Wh (avg {np.mean(power_a_w):.2f} W)")
print(f"Visor-Priority Burst Suit Energy : {total_e_b:.2f} Wh (avg {np.mean(power_b_w):.2f} W)")
print(f"Suit Field Energy Saved          : {savings_pct:.1f}% ({np.sum(active_b):.0f} s active / {np.mean(active_b)*100:.2f}% duty)")
print(f"In-Chamber Filter Capture (of ~20% residue): {captured_in_filter:.1f}% captured | {re_deposited_or_unentrained:.1f}% residual/re-deposited")

fig, axes = plt.subplots(1, 3, figsize=(15.5, 4.2))
axes[0].plot(t / 60.0, energy_a_wh, label="Continuous Full-Area", linewidth=2)
axes[0].plot(t / 60.0, energy_b_wh, label="Visor-Priority Burst", linewidth=2)
axes[0].set_title("Cumulative Suit Field Energy")
axes[0].set_xlabel("Mission Time (min)")
axes[0].set_ylabel("Energy (Wh)")
axes[0].grid(True, alpha=0.3)
axes[0].legend(fontsize=8)

axes[1].plot(t / 60.0, power_a_w, alpha=0.7, label="Continuous (W)")
axes[1].plot(t / 60.0, power_b_w, label="Visor Burst (W)")
axes[1].set_title("Suit Field Power Profile")
axes[1].set_xlabel("Mission Time (min)")
axes[1].set_ylabel("Power (W)")
axes[1].grid(True, alpha=0.3)
axes[1].legend(fontsize=8)

axes[2].plot(t / 60.0, visor_residue_a * 100.0, linestyle="--", label="Continuous Residue (%)")
axes[2].plot(t / 60.0, visor_residue_b * 100.0, label="Visor Burst Residue (%)")
axes[2].axhline(STUBBORN_FLOOR * 100.0, color="red", linestyle=":", label="~20% Stubborn Floor")
axes[2].set_title("Visor Dust Fraction & ~20% Handoff")
axes[2].set_xlabel("Mission Time (min)")
axes[2].set_ylabel("Dust / Residue (%)")
axes[2].grid(True, alpha=0.3)
axes[2].legend(fontsize=8)

plt.tight_layout()
plt.show()
