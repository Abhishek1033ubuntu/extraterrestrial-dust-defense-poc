# Defensive Architecture Overview

## Purpose & Scope

`extraterrestrial-dust-defense-poc` models a **strictly defensive** regolith dust-mitigation architecture across **-150°C to +200°C**, anchored to **`DOSSIER-TR-EDEV-002`** (`SmCo` + `Si3N4` barrier). All code and outputs are simulated proof-of-concept (POC) artifacts, not production flight software.

![Defensive Architecture Diagram](figures/defensive-architecture-diagram.png)

## End-to-End Defensive Chain

1. **Passive Outer Shroud + Folded Trap Hem (`0 W`):** Smooth low-snag outer dressing contour deflects bulk/sliding dust during multi-DOF movement while an inward-folded trap hem captures residual grains and limits back-spill.
2. **~20% Stubborn Residue Acceptance:** Treats the ~20% strongly adhered sub-20 µm fraction as an expected containment and chamber-handoff load rather than burning continuous suit energy chasing zero dust in vacuum.
3. **Visor-Priority Low-Duty Bursts:** Focuses active bursts on forward vision clarity and pre-chamber checks (`0.13 Wh` vs. `36.01 Wh` continuous in a `120 min` simulation run).
4. **Anchored Stretchable Dry-Lubricant Collar + `Si3N4` / `SmCo` Core:** Uses a fixed-station stretchable collar with dry lamellar/colloidal platelets (`MoS2` + `hBN` / `WS2`, no wet grease) backed by a non-conductive `Si3N4` barrier and axial `SmCo` coupling across `-150°C to +200°C`.
5. **Pressurized Chamber Cleanup (`P6` / `P3`):** Clears the remaining ~20% residue inside a pressurized chamber using angled air jets, pulsed charging, a floor-connected static charge neutralizer, gentle shroud/hem brushing (off the visor), a recessed floor drain, and staged filtration.

*Author: Abhishek Singh (`ORCID: 0009-0004-6913-096X`) | Collaboration: Google Gemini (`Team Gemini AI support`).*
