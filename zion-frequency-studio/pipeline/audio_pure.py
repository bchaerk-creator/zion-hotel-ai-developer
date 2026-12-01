import numpy as np
from audio_pure_cfg import plan
from zfs_common import keyframes
_C = {}
def hue_phase(t, D):
    """Fase de cor sincronizada às trocas de acorde da composição generativa."""
    if D not in _C:
        p = plan(D); _C[D] = [(max(a / D, i * 1e-6), 0.14 * i) for i, (a, b, n) in enumerate(p)]
        _C[D] = [(x if i == 0 else max(x, _C[D][i - 1][0] + 1e-5), v) for i, (x, v) in enumerate(_C[D])]
    pts = _C[D]
    return keyframes(pts, t / D) if len(pts) > 1 else 0.0
