"""Valida sensory_timeline.json: estrutura, ordem, limites, segurança e consistência de canais."""
import json, sys
CH = ["VIDEO", "MUSIC", "SOUND_EFFECTS", "LIGHT_RGBW", "WIND", "SCENT", "VIBRATION"]
REQ = ["id", "t", "timecode", "channel", "device", "action", "intensity", "duration_s", "transition_s", "condition", "on_pause", "on_interrupt", "simulate"]
FORBID = ["inflat", "insufl", "ventila", "blower", "air_supply", "pressure", "essential", "exhaust"]

def validate(path):
    tl = json.load(open(path, encoding="utf-8"))
    err, D = [], tl["duration_s"]
    if tl.get("mode") != "SIMULATION": err.append("mode != SIMULATION")
    last = -1
    for e in tl["events"]:
        for k in REQ:
            if k not in e: err.append(f"{e.get('id')}: falta {k}")
        if e["channel"] not in CH: err.append(f"{e['id']}: canal inválido {e['channel']}")
        if not (0 <= e["t"] <= D + 0.01): err.append(f"{e['id']}: t fora da sessão")
        if e["t"] < last: err.append(f"{e['id']}: fora de ordem")
        last = e["t"]
        if e["intensity"] is not None and not (0 <= e["intensity"] <= 1): err.append(f"{e['id']}: intensidade fora de 0–1")
        if e["duration_s"] < 0 or e["transition_s"] < 0: err.append(f"{e['id']}: duração negativa")
        if e.get("simulate") is not True: err.append(f"{e['id']}: simulate != true")
        blob = json.dumps({k: e[k] for k in ("device", "action", "params", "channel") if k in e}).lower()
        if any(w in blob for w in FORBID): err.append(f"{e['id']}: termo proibido (insuflação/ventilação essencial)")
    # luz: sem salto brusco (transições ≥ 4 s) e cobre a sessão inteira
    luz = [e for e in tl["events"] if e["channel"] == "LIGHT_RGBW"]
    if not luz or luz[0]["t"] > 1: err.append("luz não inicia em t≈0")
    for e in luz:
        if e["transition_s"] < 4: err.append(f"{e['id']}: transição de luz < 4 s (risco de flash)")
    if luz and abs(luz[-1]["t"] + luz[-1]["duration_s"] - D) > 2: err.append("luz não cobre até o fim")
    # estímulos corporais encerram antes do fim (27:00 em 30 min = 90%)
    for ch in ("SCENT", "VIBRATION"):
        used = [e for e in tl["events"] if e["channel"] == ch and e["action"] != "STOP"]
        stops = [e for e in tl["events"] if e["channel"] == ch and e["action"] == "STOP"]
        if used and (not stops or stops[-1]["t"] > 0.9 * D + 0.5): err.append(f"{ch}: sem STOP até 90% da sessão")
    w = [e for e in tl["events"] if e["channel"] == "WIND"]
    if w and w[-1]["intensity"] != 0.0: err.append("WIND não termina em zero")
    if not any(e["action"] == "END" for e in tl["events"]): err.append("sem END")
    return err, len(tl["events"])

if __name__ == "__main__":
    for p in sys.argv[1:]:
        err, n = validate(p)
        print(("OK  " if not err else "FALHOU ") + p.split("/")[-3:][0] + "/" + p.split("/")[-1], f"{n} eventos", err[:8])
