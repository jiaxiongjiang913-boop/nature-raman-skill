---
name: nature-raman-skill
description: >-
  Raman spectroscopy: parse Horiba XploRA files, offset stacked multi-spectrum plots.
  Triggers on: Raman, raman, 拉曼, Horiba, XploRA, Raman shift, 拉曼光谱.
  Always used with nature-figure for plotting.
activation: /nature-raman-skill
license: MIT
provenance:
  maintainer: 波奇
  version: 1.1.0
  created: 2026-05-16
  source_references: []
metadata:
  author: 波奇
  version: 1.1.0
  created: 2026-05-16
  last_reviewed: 2026-05-18
  review_interval_days: 90
  dependencies: []
---

# /nature-raman-skill — Raman Spectroscopy Analysis & Plotting

Parse Horiba XploRA Raman data and generate offset stacked multi-spectrum figures.

## Trigger

```
/nature-raman-skill 画这个拉曼数据
/nature-raman-skill plot these Raman spectra
帮我画拉曼光谱
分析拉曼数据
```

Also triggers on: "Raman", "拉曼", "Horiba", "XploRA", "Raman shift"

## Mandatory Workflow

### Step 1: Read Data
- Horiba XploRA files use **latin-1** encoding, NOT utf-8
- Parse header metadata: laser wavelength, filter, acquisition time, grating, detector
- Extract 2-column data: Raman shift (cm⁻¹) + intensity (cnt)
- Typical range: 50–500 cm⁻¹ for low-wavenumber region; user may specify narrower ranges

### Step 2: Confirm Plot Requirements
- How many spectra? Labels for each?
- Any specific colors or color families?
- Confirm output directory

### Step 3: Plot Stacked Spectra (via nature-figure)
Invoke `/nature-figure` with these fixed specs:

**Layout:**
- Single axes, 4-side black frame (all spines visible, 1pt linewidth, #000)
- Y-axis label: `Intensity (a.u.)`, no tick marks, no tick labels
- X-axis label: `Raman shift (cm⁻¹)`

**Stacking:**
- Plot raw intensity data (do NOT normalize unless user explicitly requests it)
- Add vertical offset to each curve to avoid overlap between adjacent spectra
- Compute offset from data ranges: offset_N ≥ max(previous_curve) - min(current_curve), with ~10–20 cnt margin
- Stack order: top = key sample, bottom = reference/substrate
- Typical offset step: 60–80 cnt between curves for 50–500 cm⁻¹ range; adjust proportionally for narrower ranges

**Legend:**
- Upper right, inside plot frame
- 1 column (ncol=1), no frame box (frameon=False)
- 6pt Arial

**Typography:**
- Arial, 7pt body, 8pt axis labels
- Curve linewidth: 0.5pt

**Color:**
- Default: Nature-figure `DEFAULT_COLORS` family (blue_main `#0F4D92`, red_strong `#B64342`, teal `#42949E`, violet `#9A4D8E`, neutral_mid `#767676`)
- Reference/substrate: neutral gray (`#767676` or `#272727`)
- Key sample: blue_main `#0F4D92` (hero color)
- Comparison sample(s): red_strong `#B64342`, teal, violet, etc.
- Do NOT use grayscale for sample spectra unless user explicitly requests it

**Export:**
- PNG 300dpi + PDF to source data directory
- Save under `output/` subdirectory within the source data folder

## Example Script (Python/matplotlib)

```python
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import os

mpl.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans", "sans-serif"],
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
    "font.size": 7,
})

# ── Data: (filename, label, color, vertical_offset) ─────────
# offset computed from data ranges to avoid overlap (step ~70–80 cnt for 50–500 cm⁻¹)
files = [
    ("sample_A.txt",   "Sample A",   "#0F4D92",  140),  # blue_main — top
    ("sample_B.txt",   "Sample B",   "#B64342",  70),   # red_strong — middle
    ("reference.txt",  "Reference",  "#767676",  0),    # neutral_mid — bottom
]

fig, ax = plt.subplots(figsize=(4.5, 3.2))

for fname, label, color, off in files:
    data = np.loadtxt(os.path.join(data_dir, fname), encoding="latin-1")
    x, y = data[:, 0], data[:, 1]
    mask = (x >= 50) & (x <= 500)
    ax.plot(x[mask], y[mask] + off, color=color, linewidth=0.5, label=label)

ax.set_xlim(50, 500)
ax.set_xlabel("Raman shift (cm$^{-1}$)", fontsize=8)
ax.set_ylabel("Intensity (a.u.)", fontsize=8)
ax.set_yticks([])

for spine in ax.spines.values():
    spine.set_visible(True)
    spine.set_linewidth(1.0)
    spine.set_color("#000000")

ax.tick_params(axis="x", labelsize=7, width=0.8)
ax.legend(loc="upper right", frameon=False, fontsize=6, ncol=1)

fig.tight_layout(pad=0.3)
fig.savefig(os.path.join(out_dir, "Fig_Raman.png"), dpi=300, bbox_inches="tight")
fig.savefig(os.path.join(out_dir, "Fig_Raman.pdf"), bbox_inches="tight")
plt.close(fig)
```

## Script Reference

```python
from scripts.raman_parser import parse_horiba_raman, load_multi_spectra

data, metadata = parse_horiba_raman("path/to/file.txt")
spectra = load_multi_spectra(["file1.txt", "file2.txt"])
```

## File Encoding

Horiba XploRA Plus exports latin-1 encoded text files. Always use:
```python
open(filepath, 'r', encoding='latin-1')
```
