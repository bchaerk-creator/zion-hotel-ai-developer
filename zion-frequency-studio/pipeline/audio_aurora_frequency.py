from audio_generic import build
from experiences_cfg import CFG
globals().update(build(CFG["aurora_frequency"]))
