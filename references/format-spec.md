# Raman Figure Format Specification

## Layout

- Single axes, all 4 spines visible, color #000, linewidth 1.0pt
- No y-axis ticks or tick labels
- Y-axis label: `Intensity (a.u.)`
- X-axis label: `Raman shift (cm⁻¹)`
- Typical x-range: 50–500 cm⁻¹

## Stacking

- Normalize each spectrum to its own maximum: `I_norm = I / I_max`
- Offset between adjacent curves: `1.0` (exactly the normalized peak height)
- Apply global downward shift so data sits low in frame
- Offsets example for 4 curves: `[0, 1.0, 2.0, 3.0] + global_shift`

## Legend

- Position: upper right, inside plot frame
- 1 column (ncol=1)
- No frame (frameon=False)
- 6pt, Arial

## Typography

- Font: Arial, 7pt body, 8pt axis labels
- Curve linewidth: 0.5pt

## Colors

- Use color families based on sample groups
- Blue family: `#3498db`, `#2e86c1`
- Purple family: `#af7ac5`, `#8e44ad`

## Export

- PNG 300dpi + PDF vector
- Saved to source data directory

## Encoding

Horiba XploRA Plus files are **latin-1** encoded, NOT utf-8.
