# ==============================================================================
# 03_chamber_permutation_p1_p6_sim.py
# Research POC Simulation: Airlock / Cleaning Chamber Permutations (P1..P6)
# Evaluates Jet + Floor Drain, Pulsed Charge + Floor Neutralizer & Brush
# Author: Abhishek Singh (ORCID: 0009-0004-6913-096X) | AI Support: Google Gemini
# ==============================================================================
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

N_GRAINS = 4000
N_ITERATIONS = 8

permutations = {
    "P1_Jet_Drain_Only": dict(
        jet=True, drain=True, pulsed_charge=False, floor_neutralizer=False,
        brush=False, stagger_timing=False, desc="Angled jet + floor drain only"
    ),
    "P2_Pulsed_Charge": dict(
        jet=True, drain=True, pulsed_charge=True, floor_neutralizer=False,
        brush=False, stagger_timing=False, desc="Jet + drain + pulsed charge"
    ),
    "P3_Pulse_Floor_Neutralizer": dict(
        jet=True, drain=True, pulsed_charge=True, floor_neutralizer=True,
        brush=False, stagger_timing=False, desc="Jet + drain + pulsed charge + floor neutralizer"
    ),
    "P4_Rotating_Brush_Only": dict(
        jet=True, drain=True, pulsed_charge=False, floor_neutralizer=False,
        brush=True, stagger_timing=False, desc="Jet + drain + rotating brush scrubber"
    ),
    "P5_Full_Combined": dict(
        jet=True, drain=True, pulsed_charge=True, floor_neutralizer=True,
        brush=True, stagger_timing=False, desc="Jet + drain + pulse + floor neutralizer + brush"
    ),
    "P6_Staggered_Sequence": dict(
        jet=True, drain=True, pulsed_charge=True, floor_neutralizer=True,
        brush=True, stagger_timing=True, desc="Staggered brush/pulse -> jet/drain -> floor neutralize"
    ),
}

records = []

for name, cfg in permutations.items():
    rng = np.random.default_rng(2026)
    adhesion = rng.uniform(0.15, 1.0, size=N_GRAINS)
    charge = rng.choice([-1.0, 0.0, 1.0], size=N_GRAINS, p=[0.4, 0.2, 0.4]) * rng.uniform(0.2, 1.0, size=N_GRAINS)

    state = np.zeros(N_GRAINS, dtype=int)
    redeposit_count = 0
    wear_index = 0.0

    for _ in range(N_ITERATIONS):
        idx = np.where(state != 2)[0]
        if len(idx) == 0:
            break

        p_release = 0.22 if cfg["jet"] else 0.05
        if cfg["pulsed_charge"]:
            p_release += 0.14 * np.abs(charge[idx])
        if cfg["brush"]:
            p_release += 0.34 * (0.4 + 0.6 * adhesion[idx])
        if cfg["stagger_timing"]:
            p_release *= 1.12

        p_release = np.clip(p_release, 0.0, 0.92)
        lifted_idx = idx[rng.random(len(idx)) < p_release]
        if len(lifted_idx) == 0:
            continue

        p_redeposit = 0.28
        if not cfg["drain"]:
            p_redeposit += 0.25
        if cfg["pulsed_charge"]:
            p_redeposit -= 0.06
        if cfg["floor_neutralizer"]:
            p_redeposit -= 0.12
        if cfg["stagger_timing"]:
            p_redeposit -= 0.05

        p_redeposit = np.clip(p_redeposit, 0.03, 0.75)
        redep_mask = rng.random(len(lifted_idx)) < p_redeposit

        state[lifted_idx[~redep_mask]] = 2
        state[lifted_idx[redep_mask]] = 1
        redeposit_count += int(np.sum(redep_mask))

        if cfg["brush"]:
            wear_index += 0.025 if cfg["stagger_timing"] else 0.035

    remaining_pct = np.mean(state != 2) * 100.0
    redep_pct = (redeposit_count / N_GRAINS) * 100.0
    captured_pct = np.mean(state == 2) * 100.0
    score = remaining_pct + 0.4 * redep_pct + 25.0 * wear_index

    records.append({
        "Permutation": name,
        "Description": cfg["desc"],
        "Captured_in_Drain_%": round(captured_pct, 1),
        "Remaining_Residue_%": round(remaining_pct, 1),
        "Re_Deposit_Events_%": round(redep_pct, 1),
        "Wear_Index": round(wear_index, 3),
        "Penalty_Score": round(score, 2),
    })

df = pd.DataFrame(records).sort_values("Penalty_Score")
print(df.to_string(index=False))
df.to_csv("chamber_permutation_p1_p6_table.csv", index=False)

fig, axes = plt.subplots(1, 2, figsize=(13, 4.2))
x = np.arange(len(df))

axes[0].bar(x - 0.18, df["Captured_in_Drain_%"], width=0.36, label="Captured in Drain (%)")
axes[0].bar(x + 0.18, df["Remaining_Residue_%"], width=0.36, label="Remaining Residue (%)")
axes[0].set_xticks(x)
axes[0].set_xticklabels(df["Permutation"], rotation=22, ha="right", fontsize=8)
axes[0].set_ylabel("Percentage (%)")
axes[0].set_title("Drain Capture vs. Remaining Residue")
axes[0].grid(True, alpha=0.3, axis="y")
axes[0].legend(fontsize=8)

axes[1].bar(x - 0.18, df["Re_Deposit_Events_%"], width=0.36, label="Re-Deposit Events (%)")
axes[1].bar(x + 0.18, df["Penalty_Score"], width=0.36, label="Composite Penalty Score")
axes[1].set_xticks(x)
axes[1].set_xticklabels(df["Permutation"], rotation=22, ha="right", fontsize=8)
axes[1].set_ylabel("Metric Value")
axes[1].set_title("Re-Deposition & Procedure Score (Lower = Better)")
axes[1].grid(True, alpha=0.3, axis="y")
axes[1].legend(fontsize=8)

plt.tight_layout()
plt.show()
