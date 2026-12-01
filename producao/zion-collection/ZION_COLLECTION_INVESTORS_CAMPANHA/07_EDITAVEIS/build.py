"""Uso:
  python3 build.py audio                 -> gera narrações (montagem) + trilha + mixagem + spans.json
  python3 build.py render V1 V [rs]      -> renderiza vídeo (V1|V2|V3) no formato V|F|H
  python3 build.py preview V1 V [rs]     -> stills de verificação em /tmp
"""
import sys, os, json, re
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib
from lib import *
import audio as A

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, '..'))
SEG = HERE + '/seg/'
MID = HERE + '/midia/'

SCRIPTS = {
    'V1': dict(name='V01_seja_socio_marca_em_expansao', voice='daniel', root=50, mode='minor', seed=11, mood=1.0,
               segs=[
                   ('v1_01', 'Você gostaria de se tornar sócio de uma marca de hotelaria que já atua há mais de seis anos no Brasil?', 1.0),
                   ('v1_02', 'Nós somos a Zion Collection.', 1.8),
                   ('v1_03', 'Através da Zion Bubble Glamping, construímos uma história na hotelaria de experiências, unindo natureza, exclusividade e sofisticação.', 0.9),
                   ('v1_04', 'Agora, chegou o momento de expandir.', 1.9),
                   ('v1_05', 'Estamos lançando a Zion Wellness Club: circuitos privativos de sauna, imersão gelada e relaxamento, em meio à natureza.', 0.9),
                   ('v1_06', 'Dois modelos de negócio, uma mesma visão de crescimento.', 1.7),
                   ('v1_07', 'Estamos selecionando potenciais sócios investidores para participar da expansão das nossas operações. Você contribui com capital; nós, com experiência em desenvolvimento, gestão e operação hoteleira, conforme o modelo societário de cada projeto.', 0.9),
                   ('v1_08', 'Não estamos vendendo bolhas. Estamos convidando você a conhecer uma oportunidade de sociedade.', 1.6),
                   ('v1_09', 'Preencha o formulário e conheça a proposta de expansão da Zion Collection.', 0.0),
               ]),
    'V2': dict(name='V02_dois_mercados_uma_oportunidade', voice='fernanda', root=53, mode='lydian', seed=22, mood=1.2,
               segs=[
                   ('v2_01', 'Imagine participar de um negócio que conecta dois mercados: a hotelaria de experiências e o bem-estar.', 1.0),
                   ('v2_02', 'Hoje, as pessoas não querem apenas viajar. Querem recuperar a energia, fugir da rotina e se reconectar com a natureza.', 1.7),
                   ('v2_03', 'Foi com essa visão que nasceu a Zion Bubble Glamping, há mais de seis anos no Brasil.', 1.3),
                   ('v2_04', 'E agora ampliamos essa visão com a Zion Wellness Club: experiências privativas de sauna, imersão gelada, massagem e relaxamento, para hóspedes e clientes externos.', 1.0),
                   ('v2_05', 'Uma estratégia que busca diversificar nossas fontes de receita e explorar novas oportunidades de crescimento.', 0.9),
                   ('v2_06', 'Glamping e wellness, unidos pela mesma filosofia de hospitalidade, dentro da Zion Collection.', 1.7),
                   ('v2_07', 'Você pode conhecer a possibilidade de participar desta nova etapa como sócio investidor.', 0.9),
                   ('v2_08', 'Cadastre-se, conheça nosso plano de expansão e avalie esta oportunidade.', 0.0),
               ]),
    'V3': dict(name='V03_invista_sem_comecar_do_zero', voice='daniel', root=45, mode='minor', seed=33, mood=0.9,
               segs=[
                   ('v3_01', 'Se você tem capital para investir e quer entrar no mercado hoteleiro, mas não quer começar um negócio do zero, conheça esta oportunidade.', 1.3),
                   ('v3_02', 'A Zion Collection está selecionando potenciais sócios investidores para a expansão de suas operações.', 1.0),
                   ('v3_03', 'Há mais de seis anos no Brasil, através da Zion Bubble Glamping, acumulamos experiência em desenvolvimento, posicionamento de marca, comercialização, atendimento e gestão hoteleira.', 1.0),
                   ('v3_04', 'Agora, integramos à nossa estratégia a Zion Wellness Club, um modelo focado em bem-estar e luxo natural.', 1.1),
                   ('v3_05', 'Você não precisa criar uma marca do zero, nem desenvolver sozinho todo o conhecimento operacional.', 1.4),
                   ('v3_06', 'Nossa proposta une capital e experiência operacional em uma estrutura de sociedade, cujas condições serão apresentadas aos interessados.', 1.0),
                   ('v3_07', 'Se você procura uma oportunidade no setor de hospitalidade, preencha o formulário e conheça nossos projetos de expansão.', 0.0),
               ]),
    'V4': dict(name='V04_toda_grande_historia_comeca_com_uma_visao', voice='fernanda', root=55, mode='lydian', seed=44, mood=1.1,
               tempos=(1.0,),
               segs=[
                   ('v4_01', 'Toda grande história começa com uma visão.', 1.5),
                   ('v4_02', 'Há mais de seis anos, a Zion Bubble Glamping iniciou sua trajetória no Brasil, transformando a maneira de viver a natureza através da hospitalidade.', 0.7),
                   ('v4_03_orig', 'Criamos experiências. Construímos uma marca. Desenvolvemos nosso conhecimento operacional.', 1.3),
                   ('v4_04', 'E agora, chegou o momento de escrever um novo capítulo.', 1.3),
                   ('v4_05', 'Através da Zion Collection, estamos expandindo nossas operações de glamping e lançando um novo conceito de negócio.', 0.7),
                   ('v4_06', 'A Zion Wellness Club.', 1.5),
                   ('v4_07', 'Um universo dedicado ao bem-estar, à exclusividade e à reconexão com a natureza.', 0.8),
                   ('v4_08', 'Dois segmentos de negócio. Uma mesma visão de futuro.', 1.5),
                   ('v4_09_orig', 'Para essa nova etapa, estamos selecionando sócios investidores que desejam crescer conosco, unindo capital à nossa experiência em desenvolvimento e gestão hoteleira.', 0.8),
                   ('v4_10', 'Não estamos vendendo hospedagens ou estruturas.', 1.0),
                   ('v4_11', 'Estamos convidando você a fazer parte da nossa expansão.', 1.1),
                   ('v4_12', 'Zion Collection.', 1.2),
                   ('v4_14', 'Inscreva-se e conheça nossa proposta de sociedade.', 0.0),
               ]),
}

FORMATS = {'V': (1080, 1920, 0.72, 0.78, '01_VERTICAIS'),
           'F': (1080, 1350, 0.76, 0.84, '02_FEED'),
           'H': (1920, 1080, 0.80, 0.90, '03_HORIZONTAL')}


def audio_stage():
    os.makedirs(OUT + '/04_NARRACOES', exist_ok=True)
    os.makedirs(HERE + '/audio', exist_ok=True)
    info = {}
    only = sys.argv[2:] if len(sys.argv) > 2 else list(SCRIPTS)
    for k, sc in SCRIPTS.items():
        if k not in only:
            continue
        paths = [SEG + s[0] + '.mp3' for s in sc['segs']]
        pauses = [s[2] for s in sc['segs']]
        v, spans, total, tempo = A.build_voice(paths, pauses, start=0.8, tail=1.0, tempos=sc.get('tempos', (0.86, 0.88, 0.90, 0.93, 0.96, 1.0)))
        mix = HERE + f'/audio/{sc["name"]}_mix.wav'
        voice_wav = HERE + f'/audio/{sc["name"]}_voz.wav'
        A.make_mix(v, total, mix, voice_wav, sc['root'], sc['mode'], sc['seed'], sc['mood'])
        # narração isolada (MP3 + WAV)
        os.system(f'ffmpeg -v error -y -i {voice_wav} -codec:a libmp3lame -b:a 192k {OUT}/04_NARRACOES/{sc["name"]}_narracao.mp3')
        os.system(f'cp {voice_wav} {OUT}/04_NARRACOES/{sc["name"]}_narracao.wav')
        words = sum(len(s[1].split()) for s in sc['segs'])
        info[k] = dict(spans=spans, total=total, tempo=tempo, words=words, mix=mix)
        print(k, 'tempo', tempo, 'total %.2f' % total, 'palavras', words, 'wpm(incl. pausas) %.0f' % (words / total * 60))
    old = json.load(open(HERE + '/spans.json')) if os.path.exists(HERE + '/spans.json') else {}
    old.update(info)
    json.dump(old, open(HERE + '/spans.json', 'w'), indent=1)


def chunk_text(text, maxw=6):
    parts = re.findall(r'[^,.;:?!]+[,.;:?!]?', text)
    out = []
    for p in parts:
        w = p.strip().split()
        for i in range(0, len(w), maxw):
            grp = w[i:i + maxw]
            if len(w) - (i + maxw) == 1 and len(w) > maxw:  # evita órfão de 1 palavra
                grp = w[i:i + maxw + 1]
                out.append(' '.join(grp))
                break
            if grp:
                out.append(' '.join(grp))
    return [o for o in out if o]


def cues_for(sc, spans):
    cues = []
    for (sid, text, _), (a, b) in zip(sc['segs'], spans):
        ch = chunk_text(text)
        wts = [len(c) + (7 if c[-1] in ',.;:?!' else 0) for c in ch]
        tot = sum(wts)
        t = a
        for c, w in zip(ch, wts):
            d = (b - a) * w / tot
            cues.append([t, t + d, c])
            t += d
    for i in range(len(cues) - 1):
        cues[i][1] = min(cues[i][1] + 0.12, cues[i + 1][0])
    return cues


def srt(cues, path):
    def f(t):
        h, m, s = int(t // 3600), int(t % 3600 // 60), t % 60
        return f'{h:02d}:{m:02d}:{int(s):02d},{int(round((s % 1) * 1000)):03d}'
    with open(path, 'w', encoding='utf-8') as fh:
        for i, (a, b, c) in enumerate(cues, 1):
            fh.write(f'{i}\n{f(a)} --> {f(b)}\n{c}\n\n')


def plan(key, spans, total, ctx):
    S = [s[0] for s in spans]
    E = [s[1] for s in spans]
    end0 = total - 6.0  # início do encerramento
    sc, ov = [], []
    TAGR = 'ZION BUBBLE GLAMPING · IMAGEM REAL'

    def photo(t0, t1, path, **kw):
        sc.append(PhotoScene(t0, t1 - t0, path, **kw))
        ov.append(Over('tag', TAGR, t0 + 0.8, min(t0 + 4.2, t1 - 0.3)))

    def vid(t0, t1, fname, ss=0.0, speed=1.0, **kw):
        sc.append(VideoScene(t0, t1 - t0, MID + fname, ss=ss, speed=speed, **kw))
        ov.append(Over('tag', TAGR, t0 + 0.8, min(t0 + 4.2, t1 - 0.3)))

    def card(t0, t1, kind, tag='CONCEITO GRÁFICO', **kw):
        sc.append(CardScene(t0, t1 - t0, kind, **kw))
        if tag:
            ov.append(Over('tag', tag, t0 + 0.8, min(t0 + 4.5, t1 - 0.3)))

    if key == 'V1':
        photo(0, 4.8, 'store/ceu.webp', z=(1.0, 1.12), fade=0.01)
        ov.append(Over('big', 'SEJA SÓCIO DE UMA\nMARCA EM EXPANSÃO', 0.4, 4.6, y=0.42, scrim=0.38, size=84))
        vid(4.8, S[1] - 0.2, 'C7043.MP4', ss=0.0, speed=0.85)
        photo(S[1] - 0.2, S[2] + 0.4, 'operacoes/op09.webp', z=(1.12, 1.0), force=None)
        ov.append(Over('logo', '', S[1] - 0.1, E[1] + 1.0, y=0.5, scrim=0.4))
        photo(S[2] + 0.4, S[2] + 5.2, 'operacoes/op08.webp', z=(1.0, 1.14))
        ov.append(Over('big', '+6 ANOS\nNO BRASIL', S[2] + 0.6, S[2] + 4.4, y=0.42, scrim=0.35, size=96))
        vid(S[2] + 5.2, S[3] - 0.2, 'C7045.MP4', ss=1.0, speed=0.8)
        photo(S[3] - 0.2, S[4] - 0.2, 'operacoes/op11.webp', z=(1.16, 1.0))
        card(S[4] - 0.2, S[5] - 0.2, 'circuits', tag=None)
        card(S[5] - 0.2, S[6] + 4.6, 'dual', headline='DOIS MODELOS.\nUMA MESMA VISÃO', tag=None)
        vid(S[6] + 4.6, S[6] + 8.3, 'C7040.MP4', ss=0.0, speed=0.85)
        vid(S[6] + 8.3, S[6] + 12.0, 'reel_pilula1.m4v', ss=56.0, speed=0.9)
        photo(S[6] + 12.0, S[7] - 0.2, 'operacoes/op05.webp', z=(1.0, 1.1))
        photo(S[7] - 0.2, S[7] + 3.8, 'store/deck.webp', z=(1.0, 1.1))
        vid(S[7] + 3.8, S[7] + 6.4, 'C7033.MP4', ss=0.0, speed=0.9)
        photo(S[7] + 6.4, end0, 'store/noturna.webp', z=(1.0, 1.1))
    elif key == 'V2':
        sc.append(ClipScene(0, 6.4, MID + 'cafe_manha.mp4', speed=0.7, z=(1.0, 1.08), fade=0.01))
        ov.append(Over('tag', TAGR, 1.0, 4.2))
        ov.append(Over('big', 'DOIS MERCADOS.\nUMA OPORTUNIDADE\nDE INVESTIMENTO.', 0.4, 5.0, y=0.40, scrim=0.38, size=76))
        photo(6.4, 10.9, 'operacoes/op14.webp', z=(1.0, 1.14))
        vid(10.9, S[1] + 4.6, 'C7046.MP4', ss=0.0, speed=0.75)
        photo(S[1] + 4.6, S[1] + 8.6, 'operacoes/op03.webp', z=(1.0, 1.12))
        vid(S[1] + 8.6, S[2] - 0.2, 'C7042.MP4', ss=0.0, speed=0.9)
        photo(S[2] - 0.2, S[2] + 4.0, 'operacoes/op08.webp', z=(1.0, 1.12))
        ov.append(Over('big', '+6 ANOS\nNO BRASIL', S[2] + 0.5, S[2] + 3.6, y=0.42, scrim=0.35, size=92))
        vid(S[2] + 4.0, S[3] - 0.2, 'C7043.MP4', ss=0.0, speed=0.85)
        card(S[3] - 0.2, E[3] + 0.6, 'circuits', tag=None)
        card(E[3] + 0.6, S[6] - 0.2, 'dual', headline='HOSPEDAGEM +\nEXPERIÊNCIAS WELLNESS',
             a_title='HOSPEDAGEM', a_sub='Zion Bubble Glamping', b_title='EXPERIÊNCIAS\nWELLNESS', b_sub='Zion Wellness Club', tag=None)
        vid(S[6] - 0.2, S[6] + 5.0, 'reel_pilula1.m4v', ss=56.0, speed=0.8)
        photo(S[6] + 5.0, end0, 'operacoes/op12.webp', z=(1.0, 1.1))
    elif key == 'V4':
        photo(0, S[1] - 0.2, 'operacoes/op06.webp', z=(1.12, 1.0), fade=0.01)
        ov.append(Over('big', 'TODA GRANDE HISTÓRIA\nCOMEÇA COM UMA VISÃO.', 0.5, 5.0, y=0.42, scrim=0.4, size=76))
        photo(S[1] - 0.2, S[1] + 5.4, 'operacoes/op08.webp', z=(1.0, 1.14))
        ov.append(Over('big', '+6 ANOS\nNO BRASIL', S[1] + 0.8, S[1] + 4.6, y=0.42, scrim=0.35, size=92))
        vid(S[1] + 5.4, S[2] - 0.2, 'C7045.MP4', ss=1.0, speed=0.8)
        vid(S[2] - 0.2, S[2] + 3.4, 'C7040.MP4', ss=0.0, speed=0.85)
        photo(S[2] + 3.4, S[3] - 0.2, 'operacoes/op05.webp', z=(1.0, 1.1))
        photo(S[3] - 0.2, S[4] - 0.2, 'store/noturna.webp', z=(1.14, 1.0))
        photo(S[4] - 0.2, S[5] - 0.2, 'store/deck.webp', z=(1.12, 1.0))
        card(S[5] - 0.2, S[7] - 0.2, 'circuits', tag=None)
        card(S[7] - 0.2, S[8] + 0.6, 'dual', headline='DOIS SEGMENTOS.\nUMA MESMA VISÃO', tag=None)
        card(S[8] + 0.6, S[9] - 0.2, 'capex', tag='CONCEITO GRÁFICO')
        vid(S[9] - 0.2, S[10] - 0.2, 'reel_pilula1.m4v', ss=56.0, speed=0.85)
        vid(S[10] - 0.2, S[11] - 0.2, 'C7046.MP4', ss=0.0, speed=0.8)
        photo(S[11] - 0.2, end0, 'store/noite.webp', z=(1.0, 1.1))
        ov.append(Over('logo', '', S[11] - 0.1, end0 + 0.2, y=0.5, scrim=0.4))
    else:  # V3
        photo(0, S[1] - 0.2, 'operacoes/op09.webp', z=(1.14, 1.0), fade=0.01)
        ov.append(Over('big', 'TEM CAPITAL\nPARA INVESTIR?\nNÃO COMECE\nDO ZERO.', 0.4, 5.8, y=0.42, scrim=0.4, size=78))
        photo(S[1] - 0.2, S[2] - 0.2, 'operacoes/op08.webp', z=(1.0, 1.12))
        vid(S[2] - 0.2, S[2] + 0.45 * (E[2] - S[2]), 'C7045.MP4', ss=0.5, speed=0.8)
        _m = S[2] + 0.45 * (E[2] - S[2])
        vid(_m, _m + 4.7, 'C7043.MP4', ss=0.0, speed=0.85)
        vid(_m + 4.7, S[3] - 0.2, 'C7042.MP4', ss=0.0, speed=0.85)
        ov.append(Over('list', 'DESENVOLVIMENTO|POSICIONAMENTO DE MARCA|COMERCIALIZAÇÃO|ATENDIMENTO|GESTÃO HOTELEIRA',
                       S[2] + 0.55 * (E[2] - S[2]), E[2] + 0.5, y=0.42, scrim=0.42))
        card(S[3] - 0.2, S[4] - 0.2, 'circuits', tag=None)
        photo(S[4] - 0.2, S[5] - 0.2, 'operacoes/op11.webp', z=(1.14, 1.0))
        card(S[5] - 0.2, S[6] + 0.5, 'capex', tag='CONCEITO GRÁFICO')
        vid(S[6] + 0.5, S[6] + 5.2, 'reel_pilula1.m4v', ss=56.0, speed=0.85)
        photo(S[6] + 5.2, end0, 'store/noite.webp', z=(1.0, 1.1))
    sc.append(EndCard(end0, total - end0, fade=0.8))
    return sc, ov, end0


def load_info():
    return json.load(open(HERE + '/spans.json'))


def main():
    cmd = sys.argv[1]
    if cmd == 'audio':
        return audio_stage()
    key, fk = sys.argv[2], sys.argv[3]
    rs = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
    info = load_info()[key]
    spans, total = info['spans'], info['total']
    W0, H0, cb, suby, folder = FORMATS[fk]
    W, H = int(W0 * rs) // 2 * 2, int(H0 * rs) // 2 * 2
    ctx = Ctx(W, H, rs, cb)
    ctx.sub_y = suby
    sc, ov, end0 = plan(key, spans, total, ctx)
    cues = cues_for(SCRIPTS[key], spans)
    for a, b, c in cues:
        if a < end0 - 0.1:
            ov.append(Over('sub', c, a, min(b, end0), fin=0.12, fout=0.12))
    name = SCRIPTS[key]['name']
    if cmd == 'preview':
        times = [float(x) for x in (sys.argv[5].split(',') if len(sys.argv) > 5 else
                                    [1.5, 4, 9, 16, 24, 32, 42, 52, 60, 70, total - 3, total - 0.5])]
        stills = render_video(dict(scenes=sc, overs=ov), ctx, None, info['mix'], total, preview_times=times)
        for i, im in stills.items():
            im.save(f'/tmp/claude-0/work/prev_{key}_{fk}_{i / FPS:05.1f}.jpg', quality=85)
        return
    if fk == 'V':
        srt(cues, f'{OUT}/05_SRT/{name}.srt')
    out = f'{OUT}/{folder}/{name}_{W0}x{H0}.mp4'
    render_video(dict(scenes=sc, overs=ov), ctx, out, info['mix'], total, log=lambda s: print(key, fk, s, flush=True))
    print('ok', out)


if __name__ == '__main__':
    main()
