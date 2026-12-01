from audio_generic import chord_plan
from experiences_cfg import CFG
def plan(D): return chord_plan(D, CFG["pure_frequency"])
