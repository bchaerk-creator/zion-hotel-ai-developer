import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import timeline_gen as T, profiles as P
slug, D, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
import registry
prof = getattr(P, registry.get(slug)["profile"])(D)
import os
from zfs_common import EXP
_all = ["music_instrumental.wav", "music_atmosphere.wav", "nature_sounds.wav", "sound_effects.wav", "vibroacoustic_optional.wav"]
_have = [f for f in _all if os.path.exists(os.path.join(EXP, slug, "demo_60s", f)) or os.path.exists(os.path.join(EXP, slug, f))]   # só stems que existem de fato
files = {"video": "master_fullhd.mp4", "dome": "fulldome_experimental.mp4" if os.path.exists(os.path.join(EXP, slug, "demo_60s", "fulldome_experimental.mp4")) else None, "music": "music_master.wav", "stems": _have}
tl = T.build(prof, D, slug.upper(), slug, files)
T.save(tl, out)
print(len(tl["events"]), "eventos →", out)
