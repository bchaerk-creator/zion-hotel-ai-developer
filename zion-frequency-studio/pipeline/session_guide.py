"""Sessão guiada de 8 min: roteiro com tempos (md + SRT) e trilha de respiração (tom-guia 4 s inspira / 6 s expira)."""
import sys, os, numpy as np, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zfs_common import SR
S = sys.argv[1]
L = [  # (início s, texto)
 (4,  "Bem-vindo. Esta é uma pausa para você."),
 (12, "Deite-se confortavelmente. Deixe o corpo ser sustentado pelo chão."),
 (24, "Se quiser, feche os olhos por um instante, ou deixe-os suaves, olhando a imagem acima."),
 (36, "Não há nada a fazer agora. Apenas perceber."),
 (52, "Vamos desacelerar a respiração. Inspire pelo nariz, devagar, contando até quatro."),
 (64, "E solte pela boca ou pelo nariz, ainda mais devagar, contando até seis."),
 (80, "Acompanhe o tom suave e a luz que sobe e desce. Inspira... e solta."),
 (104, "Continue neste ritmo. Se perder a conta, sem problema: volte ao próximo ar."),
 (130, "A expiração mais longa ajuda o corpo a se acalmar. Sem esforço."),
 (160, "Agora leve a atenção ao corpo. Sinta o peso da cabeça, dos ombros."),
 (182, "Solte a mandíbula. Deixe a língua descansar. Relaxe a testa."),
 (206, "Sinta os braços pesados, as mãos abertas."),
 (230, "O peito sobe e desce sozinho. A barriga, macia."),
 (254, "Perceba as pernas, os pés. Todo o corpo apoiado."),
 (280, "Agora apenas observe a imagem acima. Deixe o olhar passear, sem procurar nada."),
 (306, "Se vierem pensamentos, deixe-os passar como estrelas ou como ondas, e volte à respiração."),
 (330, "Pense em uma intenção simples para o resto do dia. Uma palavra: calma, leveza, presença."),
 (360, "Respire com essa palavra. Inspire... expire."),
 (392, "Deixe a respiração voltar ao seu ritmo natural."),
 (420, "Você pode guardar essa sensação de calma. Ela é sua."),
 (436, "Aos poucos, mexa os dedos das mãos e dos pés."),
 (448, "Faça uma respiração um pouco mais profunda. Espreguice, se quiser."),
 (462, "Quando estiver pronto, abra os olhos. A luz volta devagar."),
 (472, "Obrigado por este tempo."),
]
def ts(x, srt=True): h, m, s = int(x // 3600), int(x % 3600 // 60), x % 60; return f"{h:02d}:{m:02d}:{int(s):02d},{int((s % 1) * 1000):03d}"
open(f"{S}/roteiro_guiado.md", "w").write("""# Sessão Frequência · 8 minutos · roteiro guiado

> Relaxamento guiado com respiração lenta (≈ 6 ciclos/min: inspira 4 s, expira 6 s), varredura corporal breve e foco de atenção.
> **Não é terapia nem tratamento** e não promete benefício médico. Revisão por profissional de saúde/psicologia recomendada antes de uso comercial.
> **A locução NÃO foi gerada** (nenhuma ferramenta de voz autorizada neste ambiente): este é o texto e a marcação de tempo para gravar ou sintetizar.

| Tempo | Ato | Fala |
|---|---|---|
""" + "\n".join(f"| {int(t // 60)}:{int(t % 60):02d} | {['Acolhimento','Imersão','Contemplação','Reconexão','Retorno'][min(4, int(np.searchsorted([48,160,320,432], t, side='right')))]} | {x} |" for t, x in L) + "\n\nRitmo sugerido de voz: lento, grave, pausas longas (silêncio também faz parte). Cerca de 1 frase a cada 15–25 s.\n")
with open(f"{S}/legendas_roteiro.srt", "w") as fh:
    for i, (t, x) in enumerate(L):
        e = (L[i + 1][0] - 1.5) if i + 1 < len(L) else t + 6
        fh.write(f"{i + 1}\n{ts(t)} --> {ts(min(e, t + 9))}\n{x}\n\n")
# tom-guia de respiração: 10 s por ciclo (4 s sobe, 6 s desce), de 0:52 a 5:20, com entrada/saída suaves
D = 480; n = D * SR; t = np.arange(n) / SR
ph = (t % 10.0)
f = np.where(ph < 4, 196 + 98 * (ph / 4), 294 - 98 * ((ph - 4) / 6))
amp = np.where(ph < 4, 0.5 - 0.5 * np.cos(np.pi * ph / 4), 0.5 + 0.5 * np.cos(np.pi * (ph - 4) / 6))
gate = np.clip((t - 52) / 12, 0, 1) * np.clip((330 - t) / 20, 0, 1)
w = np.sin(2 * np.pi * np.cumsum(f) / SR) * amp * gate * 0.12
np.stack([w, w], 1).astype(np.float32).tofile("/tmp/_pacer.f32")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "/tmp/_pacer.f32", "-c:a", "pcm_s24le", f"{S}/respiracao_tom_guia.wav"], check=True)
os.remove("/tmp/_pacer.f32"); print("ok")
