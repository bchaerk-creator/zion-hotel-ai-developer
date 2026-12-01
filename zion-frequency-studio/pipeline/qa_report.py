"""Relatório de QA: existência real dos arquivos, ffprobe, flashes, continuidade, áudio e timeline. Gera qa/QA_REPORT.md e .json."""
import os, sys, json, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import validate_video as VV, validate_audio as VA, validate_timeline as VT
from zfs_common import EXP, ROOT
DELIV = ["master_4k.mp4", "master_fullhd.mp4", "fulldome_experimental.mp4", "music_master.wav", "music_instrumental.wav", "nature_sounds.wav",
         "sound_effects.wav", "vibroacoustic_optional.wav", "sensory_timeline.json", "cover.jpg", "thumbnail.jpg", "teaser_60s.mp4", "reel_15s.mp4", "reel_30s.mp4",
         "storyboard.md", "generation_prompts.md", "commercial_licenses.md"]

def where(slug, f):
    for sub in ("", "demo_60s"):
        p = os.path.join(EXP, slug, sub, f)
        if os.path.exists(p): return p
    return None

def main(slugs, full_audio=True):
    rep = {}; lines = ["# ZION FREQUENCY STUDIO · Relatório de QA", "", "Gerado por `pipeline/qa_report.py`. Verificação objetiva (ffprobe, análise de luminância/áudio, validador de timeline). **Não substitui revisão visual e escuta humanas.**", ""]
    for slug in slugs:
        r = {"entregaveis": {}, "midia": [], "timelines": []}
        lines += [f"## {slug}", "", "| Entregável | Sessão 30 min (pasta da experiência) | Demo 60 s (`demo_60s/`) |", "|---|---|---|"]
        for f in DELIV:
            a = os.path.join(EXP, slug, f); b = os.path.join(EXP, slug, "demo_60s", f)
            sa = f"✅ {os.path.getsize(a) / 1e6:.1f} MB" if os.path.exists(a) else "— pendente"
            sb = f"✅ {os.path.getsize(b) / 1e6:.1f} MB" if os.path.exists(b) else "—"
            lines.append(f"| `{f}` | {sa} | {sb} |")
            r["entregaveis"][f] = {"sessao": os.path.exists(a), "demo": os.path.exists(b)}
        lines.append("")
        # vídeos
        vids = [p for p in glob.glob(os.path.join(EXP, slug, "*.mp4")) + glob.glob(os.path.join(EXP, slug, "demo_60s", "*.mp4"))]
        lines += ["### Vídeos (ffprobe + flashes + continuidade)", "", "| Arquivo | Dur. | Resolução | Codec | fps | Flash máx. Δlum/0,1 s | Eventos >10% | Quadros pretos | Áudio |", "|---|---|---|---|---|---|---|---|---|"]
        for p in sorted(vids):
            try:
                x = VV.analyze(p)
            except Exception as e:
                lines.append(f"| {os.path.basename(p)} | erro: {e} |"); continue
            r["midia"].append(x); v = x["video"] or {}
            fl = x.get("flash", {}); ct = x.get("continuidade", {})
            lines.append(f"| `{os.path.relpath(p, os.path.join(EXP, slug))}` | {x['dur_s']} s | {v.get('width')}×{v.get('height')} | {v.get('codec_name')} {v.get('profile', '')} | {v.get('r_frame_rate')} | {fl.get('max_var_lum_0.1s', '-')} | {fl.get('eventos_>10%', '-')} | {ct.get('quadros_pretos', '-')}/{ct.get('total_amostras', '-')} | {(x['audio'] or {}).get('codec_name', '—')} |")
        lines.append("")
        # áudio
        auds = sorted(glob.glob(os.path.join(EXP, slug, "*.wav")) + glob.glob(os.path.join(EXP, slug, "demo_60s", "*.wav")))
        if auds:
            lines += ["### Áudio (WAV 24-bit / 48 kHz)", "", "| Arquivo | Dur. | Pico dBFS | RMS dBFS | Degrau máx. 1 s (dB)* | Centroide Hz | <60 Hz % | Clipping |", "|---|---|---|---|---|---|---|---|"]
            for p in auds:
                if not full_audio and os.path.getsize(p) > 100e6: continue
                x = VA.analyze(p); r.setdefault("audio", []).append(x)
                lines.append(f"| `{os.path.relpath(p, os.path.join(EXP, slug))}` | {x['dur_s']} | {x['pico_dBFS']} | {x['rms_medio_dBFS']} | {x['max_degrau_1s_dB']} | {x['centroide_Hz']} | {x['energia_<60Hz_%']} | {x['amostras_clipadas']} |")
            lines += ["", "\\* inclui fade-in/out progressivos nas pontas (variação grande ali é esperada).", ""]
        # timelines
        tls = sorted(glob.glob(os.path.join(EXP, slug, "sensory_timeline*.json")) + glob.glob(os.path.join(EXP, slug, "*", "sensory_timeline*.json")))
        for p in tls:
            err, n = VT.validate(p); r["timelines"].append({"arquivo": os.path.relpath(p, EXP), "eventos": n, "erros": err})
            lines.append(f"- Timeline `{os.path.relpath(p, EXP)}`: {n} eventos · {'✅ válida' if not err else '❌ ' + '; '.join(err[:5])}")
        lines.append("")
        rep[slug] = r
    os.makedirs(os.path.join(ROOT, "qa"), exist_ok=True)
    open(os.path.join(ROOT, "qa", "QA_REPORT.md"), "w").write("\n".join(lines) + "\n")
    json.dump(rep, open(os.path.join(ROOT, "qa", "qa_report.json"), "w"), indent=1, ensure_ascii=False)
    print("QA →", os.path.join(ROOT, "qa", "QA_REPORT.md"))

if __name__ == "__main__":
    main(sys.argv[1:] or sorted(d for d in os.listdir(EXP) if os.path.isdir(os.path.join(EXP, d))))
