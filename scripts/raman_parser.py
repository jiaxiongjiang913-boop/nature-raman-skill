"""Raman data parser for Horiba XploRA Plus files (latin-1 encoded)."""
import numpy as np
from dataclasses import dataclass, field


@dataclass
class RamanSpectrum:
    """Single Raman spectrum with metadata."""
    filepath: str
    shift: np.ndarray       # Raman shift (cm⁻¹)
    intensity: np.ndarray   # raw counts
    metadata: dict = field(default_factory=dict)

    @property
    def n_points(self) -> int:
        return len(self.shift)

    @property
    def range_cm1(self) -> tuple:
        return (float(self.shift[0]), float(self.shift[-1]))


def parse_horiba_raman(filepath: str) -> RamanSpectrum:
    """Parse a Horiba XploRA Plus Raman spectrum file (latin-1 encoding)."""
    with open(filepath, 'r', encoding='latin-1') as fh:
        lines = [l.strip() for l in fh.readlines()]

    metadata = {}
    data_start = 0

    for i, line in enumerate(lines):
        if line.startswith('#'):
            parts = line[1:].split('\t', 1)
            if len(parts) == 2:
                key = parts[0].strip()
                val = parts[1].strip()
                metadata[key] = val
            elif len(parts) == 1:
                metadata[parts[0].strip()] = ''
        elif line.strip() and len(line.split()) >= 2:
            data_start = i
            break

    xy = []
    for line in lines[data_start:]:
        parts = line.split()
        if len(parts) >= 2:
            try:
                xy.append([float(parts[0]), float(parts[1])])
            except ValueError:
                continue

    data = np.array(xy)
    return RamanSpectrum(
        filepath=filepath,
        shift=data[:, 0],
        intensity=data[:, 1],
        metadata=metadata,
    )


def load_multi_spectra(filepaths: list[str]) -> list[RamanSpectrum]:
    """Load multiple Raman spectra."""
    return [parse_horiba_raman(fp) for fp in filepaths]
