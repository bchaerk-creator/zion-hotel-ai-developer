# Manual de operação · ZION FREQUENCY ENGINE

> Experiência de bem-estar sensorial. **Não é tratamento médico** e não promete benefício terapêutico. Não use com pessoas fotossensíveis/epilépticas sem orientação; use o modo **baixa estimulação** quando houver dúvida.

## Iniciar o sistema
1. No computador da Bubble: `cd zion-frequency-engine && node server/server.js` (porta 8787).
2. Abra o **painel** no tablet/PC: `http://<IP-do-computador>:8787/`.
3. Clique **Abrir tela cheia (2º monitor/projetor)**; arraste a janela para a saída do projetor e clique nela (ou tecle **F**). O cliente vê **apenas** a imagem.
4. O selo **FÍSICO: SIMULAÇÃO** indica que nenhum equipamento real recebe comandos (padrão). A integração física só é possível após validação técnica (ver Manual de instalação).

## Sessão em 8 passos
1) escolha o **universo**; 2) escolha a **música** (biblioteca ou envie MP3/WAV/FLAC *com direitos de uso comercial*); 3) **duração** (20/30/45/60 min); 4) **intensidade**; 5) **aromas**; 6) **brisa**; 7) **vibração** (opt-in; começam desligados); 8) **INICIAR**.
- **Conduções:** *automático* (luz, brisa, aroma e vibração seguem a sessão) ou *manual* (só o que você ajustar).
- **Baixa estimulação:** reduz brilho, velocidade e turbulência.
- **Modos de funcionamento:** LIVE MUSIC · PRESET EXPERIENCE · INFINITE GENERATIVE (sem repetição evidente, troca de universo com crossfade) · VIDEO EXPERIENCE (vídeos fulldome pré-renderizados; ver nota em STATUS) · CUSTOM.
- **Durante a sessão:** Pausar/Retomar (zera brisa e vibração na pausa), Encerrar (fade e retorno da luz ambiente), **INTERROMPER EFEITOS** (zera brisa, aroma e vibração e leva a luz a um ambiente suave, imediatamente). Em caso de **falha**, o sistema encerra estímulos não essenciais. **Nunca** reinicia sessão sozinho após falta de energia.
- **Aromas** são sequências independentes (início/fim/limite por hora/pausa para renovar o ar), **nunca por batida**.

## Ajustes ao vivo
Brilho, partículas, velocidade, sensibilidade musical, contraste, cor (matiz/saturação/paleta própria), fundo, volume. Limites de segurança são fixos e independentes.

## Editor de experiências
Aba **Editor**: nome, universo, música, controles, **timeline de estímulos** independente da música → **Salvar** (grava em `app/presets/user/`) ou **Exportar JSON**; **Importar** carrega arquivos.

## Calibração
Aba **Projeção** + seletor **Calibração** (grade lat/long, círculos, pontos, rampa, cores). Procedimento em `MANUAL_INSTALACAO.md`.

## Em caso de problema
Painel travou: a saída continua; recarregue o painel. Saída travou: feche e abra de novo. Qualquer dúvida de segurança: **INTERROMPER EFEITOS** e, se necessário, encerre a sessão. A segurança física da Bubble (insuflação/ventilação) é **independente** deste software e deve ser verificada no sistema dela.
