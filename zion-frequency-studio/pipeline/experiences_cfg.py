"""Configurações musicais/sensoriais das experiências não-oceânicas (alimentam audio_generic e profiles)."""
from audio_generic import C, ROOTS
BELLS = [0.012, 0.1, 0.333, 0.667, 0.9, 0.985]
def vib(g, chords): return {"gate": g, "roots": {k: ROOTS[k] for k in chords}}
INT = [(0, 0.0), (.02, .25), (.1, .55), (.2, .72), (.333, .95), (.5, 1.0), (.667, .92), (.8, .62), (.9, .40), (.97, .22), (1.0, .1)]
VG_MID = [(0, 0), (.2, 0), (.27, .35), (.4, .9), (.55, 1.0), (.7, .8), (.82, .3), (.88, 0), (1, 0)]

CFG = {
 "forest_frequency": dict(
   seed=11, chords={k: C[k] for k in ["D", "A", "Bm", "G", "Em", "Dpent"]}, seq=["D", "G", "A", "Bm", "Em", "G", "D", "Dpent"], scale=[62, 64, 66, 69, 71, 73, 74, 76, 78], instrument="pluck",
   intensity=INT, bright=[(0, .55), (.2, .5), (.5, .35), (.8, .45), (1, .5)], bell_notes=[62, 69, 74], shimmer_gain=0.012, air_band=(300, 2500), air_gain=0.012,
   spacing=[(150, 3.5, 11), (230, 2.4, 7.5), (300, 1.9, 5.5), (210, 2.8, 8.5), (140, 4.0, 13)],
   nature=[dict(kind="birds", gain=0.55, gate=[(0, .1), (.05, 1), (.3, .8), (.6, .2), (.85, .05), (1, 0)], gap=(3.0, 9.0)),
           dict(kind="water", gain=0.7, gate=[(0, 0), (.2, .0), (.3, .8), (.6, 1.0), (.8, .5), (1, .1)], hi=4500),
           dict(kind="leaves", gain=0.5, gate=[(0, .3), (.5, .8), (1, .3)]),
           dict(kind="rain", gain=0.45, gate=[(0, 0), (.55, 0), (.65, .8), (.78, 1), (.9, .2), (1, 0)]),
           dict(kind="insects", gain=0.25, gate=[(0, 0), (.8, 0), (.95, .7), (1, .3)])],
   chimes=[dict(u0=.15, u1=.85, div=120, lo=14, hi=35, notes=[74, 76, 81], g=0.08)], vibro=vib(VG_MID, ["D", "G", "A", "Bm", "Em", "Dpent"])),
 "universe_frequency": dict(
   seed=21, breath=True, chords={k: C[k] for k in ["Dm", "Bb", "F", "C", "Gm"]}, seq=["Dm", "Bb", "F", "C", "Gm", "Bb", "Dm", "C"], scale=[65, 67, 69, 72, 74, 77, 79, 81], instrument="bell",
   intensity=INT, bright=[(0, .5), (.3, .35), (.5, .3), (.8, .4), (1, .45)], bell_notes=[62, 65, 69], shimmer_gain=0.03, shimmer_oct=24, air_band=(200, 1800), air_gain=0.02, chord_max=95.0,
   spacing=[(120, 5, 16), (200, 3.5, 11), (260, 3.0, 9), (180, 4.0, 12), (120, 6.0, 18)],
   nature=[], reverb={"instrumental": dict(rt60=8.0, predelay=0.03, damp=4500, seed=5), "atmosphere": dict(rt60=9.0, predelay=0.04, damp=4000, seed=6),
                      "sfx": dict(rt60=7.0, predelay=0.03, damp=4500, seed=7), "nature": dict(rt60=2.0, predelay=0.01, damp=6000, seed=8)},
   chimes=[dict(u0=.1, u1=.9, div=100, lo=16, hi=40, notes=[77, 81, 84], g=0.06)], vibro=vib(VG_MID, ["Dm", "Bb", "F", "C", "Gm"])),
 "aurora_frequency": dict(
   seed=31, chords={k: C[k] for k in ["Em", "C", "G", "D", "Am"]}, seq=["Em", "C", "G", "D", "Am", "C", "D", "Em"], scale=[64, 66, 67, 71, 74, 76, 78, 79], instrument="piano",
   intensity=INT, bright=[(0, .4), (.3, .3), (.5, .28), (.8, .35), (1, .4)], bell_notes=[64, 71, 76], shimmer_gain=0.028, air_band=(250, 2200), air_gain=0.016,
   spacing=[(150, 3.8, 12), (240, 2.6, 8), (300, 2.0, 6), (210, 3.0, 9), (130, 4.5, 14)],
   nature=[dict(kind="wind", gain=0.5, gate=[(0, .5), (.5, .8), (1, .4)]), dict(kind="water", gain=0.18, gate=[(0, .2), (.5, .6), (1, .2)], hi=2500)],
   chimes=[dict(u0=.12, u1=.88, div=110, lo=14, hi=38, notes=[76, 79, 83], g=0.07)], vibro=vib(VG_MID, ["Em", "C", "G", "D", "Am"])),
 "amazon_frequency": dict(
   seed=41, chords={k: C[k] for k in ["Am", "F", "C", "Em", "G"]}, seq=["Am", "F", "C", "G", "Em", "F", "Am", "C"], scale=[57, 60, 62, 64, 67, 69, 72, 74], instrument="pluck",
   intensity=INT, bright=[(0, .5), (.3, .4), (.5, .35), (.8, .42), (1, .5)], bell_notes=[57, 64, 69], shimmer_gain=0.01, air_band=(300, 2800), air_gain=0.012, lo=52, hi=84,
   perc=dict(gain=0.20, u0=0.12, u1=0.88, period=2.9, f=[70, 88, 104]),
   spacing=[(160, 3.5, 11), (250, 2.4, 7.5), (320, 1.9, 5.5), (220, 2.8, 8.5), (150, 4.0, 13)],
   nature=[dict(kind="rain", gain=0.7, gate=[(0, .1), (.15, .6), (.5, 1.0), (.8, .8), (1, .2)]), dict(kind="water", gain=0.7, gate=[(0, .2), (.3, .8), (.6, 1), (1, .3)], hi=5000),
           dict(kind="birds", gain=0.5, gate=[(0, .6), (.3, .9), (.7, .4), (1, .1)], gap=(2.5, 8.0)), dict(kind="insects", gain=0.30, gate=[(0, .3), (.5, .5), (1, .8)]),
           dict(kind="leaves", gain=0.4, gate=[(0, .4), (1, .4)])],
   chimes=[], vibro=vib([(0, 0), (1, 0)], ["Am"])),
 "zen_frequency": dict(
   seed=51, chords={k: C[k] for k in ["Dm", "F", "C", "Gm", "Am"]}, seq=["Dm", "F", "C", "Gm", "Dm", "Am", "F", "Dm"], scale=[62, 65, 67, 69, 72, 74, 77, 79], instrument="flute",
   intensity=INT, bright=[(0, .35), (.5, .25), (1, .3)], bell_notes=[62, 69, 74], shimmer_gain=0.012, air_band=(250, 2000), air_gain=0.01, lo=57, hi=84,
   spacing=[(120, 5, 15), (180, 3.5, 11), (230, 3.0, 9), (170, 4.0, 12), (110, 6.0, 17)],
   nature=[dict(kind="water", gain=0.45, gate=[(0, .5), (.5, .8), (1, .4)], hi=3500), dict(kind="wind", gain=0.25, gate=[(0, .3), (.5, .5), (1, .3)]),
           dict(kind="birds", gain=0.25, gate=[(0, .5), (.3, .3), (.7, .1), (1, 0)], gap=(8.0, 22.0))],
   chimes=[dict(u0=.1, u1=.9, div=90, lo=14, hi=34, notes=[74, 77, 81], g=0.09)], droplets=[dict(u0=.05, u1=.95, gap=(5, 14), g=0.12)], vibro=vib([(0, 0), (1, 0)], ["Dm"])),
 "deep_relax": dict(
   seed=61, chords={k: C[k] for k in ["D", "A", "Bm", "G", "Ds"]}, seq=["D", "A", "Bm", "G", "D", "Ds", "G", "A"], scale=[62, 64, 66, 69, 71, 73, 74, 76], instrument="piano", breath=True,
   intensity=INT, bright=[(0, .4), (.5, .3), (1, .35)], bell_notes=[62, 69, 74], shimmer_gain=0.02, air_band=(250, 2200), air_gain=0.012, chord_max=95.0,
   spacing=[(120, 5, 15), (190, 3.5, 11), (240, 3.0, 9), (170, 4.0, 12), (110, 6.0, 17)],
   nature=[dict(kind="wind", gain=0.18, gate=[(0, .4), (.5, .6), (1, .3)])],
   chimes=[dict(u0=.1, u1=.9, div=100, lo=15, hi=38, notes=[74, 76, 81], g=0.06)], vibro=vib([(0, 0), (.25, 0), (.4, .6), (.6, .6), (.8, 0), (1, 0)], ["D", "A", "Bm", "G", "Ds"])),
 "pure_frequency": dict(
   seed=71, chords={k: C[k] for k in ["D", "A", "Bm", "G", "Em", "Ds"]}, seq=["D", "Bm", "G", "A", "Em", "Ds", "G", "D"], scale=[62, 66, 69, 71, 74, 78, 81, 83, 86], instrument="pluck",
   intensity=INT, bright=[(0, .5), (.3, .45), (.5, .5), (.8, .45), (1, .5)], bell_notes=[62, 69, 74], shimmer_gain=0.03, air_band=(300, 3500), air_gain=0.014, lo=57, hi=92,
   spacing=[(130, 3.0, 9), (200, 2.0, 6), (260, 1.6, 4.5), (190, 2.4, 7), (120, 3.5, 11)],
   nature=[], chimes=[dict(u0=.08, u1=.92, div=60, lo=8, hi=24, notes=[74, 78, 81, 83, 86], g=0.07)], vibro=vib(VG_MID, ["D", "Bm", "G", "A", "Em", "Ds"])),
}

# ---- trilhas extras do ZION FREQUENCY ENGINE (12 universos)
_b = lambda k: dict(CFG[k])
CFG["golden_frequency"] = dict(_b("deep_relax"), seed=81, instrument="pluck", chords={k: C[k] for k in ["D", "A", "Bm", "G", "Em"]}, seq=["D", "A", "G", "Bm", "Em", "G", "D", "A"],
    scale=[62, 66, 69, 71, 74, 78, 81], bell_notes=[62, 69, 74], shimmer_gain=0.03, chimes=[dict(u0=.06, u1=.94, div=70, lo=9, hi=26, notes=[74, 78, 81, 86], g=0.08)])
CFG["cosmic_breath"] = dict(_b("universe_frequency"), seed=91, breath=True, instrument="bell", shimmer_gain=0.035, air_gain=0.025,
    chimes=[dict(u0=.1, u1=.9, div=90, lo=14, hi=34, notes=[74, 77, 81], g=0.05)])
CFG["water_flow"] = dict(_b("zen_frequency"), seed=101, instrument="pluck", chords={k: C[k] for k in ["D", "A", "Bm", "G", "Ds"]}, seq=["D", "Bm", "G", "A", "Ds", "G", "D", "A"],
    scale=[62, 64, 66, 69, 71, 74, 76], nature=[dict(kind="water", gain=0.8, gate=[(0, .5), (.5, 1.0), (1, .5)], hi=5000), dict(kind="rain", gain=0.25, gate=[(0, 0), (.4, .3), (.7, .5), (1, 0)])],
    droplets=[dict(u0=.03, u1=.97, gap=(2.5, 8), g=0.14)], chimes=[dict(u0=.1, u1=.9, div=80, lo=10, hi=30, notes=[74, 76, 81], g=0.07)])
CFG["sacred_geometry"] = dict(_b("pure_frequency"), seed=111, instrument="bell", chords={k: C[k] for k in ["D", "A", "Dpent", "Apent", "Epent"]}, seq=["D", "A", "Dpent", "Apent", "Epent", "A", "D", "Dpent"],
    scale=[62, 69, 74, 81, 86], spacing=[(140, 4, 12), (200, 3, 9), (260, 2.5, 7), (190, 3, 9), (130, 4, 13)])
CFG["nebula"] = dict(_b("universe_frequency"), seed=121, instrument="strings", shimmer_gain=0.03, chord_max=90.0)
CFG["zion_signature"] = dict(_b("aurora_frequency"), seed=131, instrument="piano", breath=True, chords={k: C[k] for k in ["D", "A", "Bm", "G", "Em", "Ds"]}, seq=["D", "G", "A", "Bm", "Em", "Ds", "G", "D"],
    scale=[62, 64, 66, 69, 71, 74, 78], nature=[dict(kind="water", gain=0.3, gate=[(0, .3), (.5, .6), (1, .3)], hi=3000), dict(kind="wind", gain=0.3, gate=[(0, .4), (1, .4)])],
    chimes=[dict(u0=.08, u1=.92, div=75, lo=10, hi=28, notes=[74, 78, 81, 86], g=0.07)], shimmer_gain=0.03)
