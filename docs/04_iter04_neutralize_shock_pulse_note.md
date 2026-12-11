# Supplementary POC Note (`iter04`): Pre-Neutralization + Varying Shock Pulse

> **Research POC Scope:** Exploratory **in-silico** Python/Colab simulation testing pre-pulse charge neutralization followed by a short-timescale varying shock pulse across timescales (`1 ps` to `1,000,000 ps`), pulse widths (`5 ns`, `50 ns`, `200 ns`), and 25 Monte Carlo seeds with shadowing, pinning, and re-capture. Not a substitute for vacuum/simulant hardware testing or EMI/breakdown qualification.

## Key Observations

* **Early-Cycle Convergence (`Cycle 4` vs. `Cycle 25`):** Across the `1 ps` to `100 ps` (`10^0` to `10^2 ps`) fast-response regime, simulated clearance reaches **77.2%** (`5.8%` re-capture events) by **Cycle 4** and remains flat through **Cycle 25** (`77.2%` mean, `0.55%` seed std), indicating early diminishing returns from extra pulse cycles.
* **Pulse Width vs. Timescale Roll-Off:**
  * At **`10,000 ps` (`10 ns`)**, a `5 ns` pulse drops to **0.4%** clearance, whereas `50 ns` (**76.1%**) and `200 ns` (**77.2%**) retain coupling.
  * At **`100,000 ps` (`100 ns`)**, `5 ns` and `50 ns` fall near zero (`0.0%` and `0.4%`), while a `200 ns` pulse still clears **52.5%** (`4.0%` re-capture).
* **System Fit:** Even after pre-neutralization + varying shock pulsing under tough pinning and re-capture, a ~22.8% residual remains in the fast-regime stress case—reinforcing why surface pulsing complements, rather than replaces, the `0 W` passive shroud/trap-hem, `DOSSIER-TR-EDEV-002` (`SmCo` + `Si3N4` across `-150°C` to `+200°C`), and pressurized chamber `P6`/`P3` cleanup.

## Attribution & Collaboration

* **Author:** Abhishek Singh (`ORCID: 0009-0004-6913-096X` | `GitHub: Abhishek1033ubuntu`)
* **AI Collaboration Support:** Google Gemini (`Team Gemini AI support`)
