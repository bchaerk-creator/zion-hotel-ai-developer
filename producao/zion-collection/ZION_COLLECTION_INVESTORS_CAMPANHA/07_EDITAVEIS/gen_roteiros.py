import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
info = json.load(open('spans.json'))
OUT = build.OUT + '/08_ROTEIROS/'
os.makedirs(OUT, exist_ok=True)
AJ = {
 'V1': ['Abertura encurtada: removido "e que agora está entrando em uma nova fase de expansão" (a mesma ideia entra em "Agora, chegou o momento de expandir").',
        '"construímos uma história no mercado de hotelaria de experiências, desenvolvendo operações que unem…" → "construímos uma história na hotelaria de experiências, unindo natureza, exclusividade e sofisticação".',
        '"Além das nossas operações de glamping, estamos lançando a Zion Wellness Club, um novo conceito de negócio dedicado ao bem-estar, com circuitos privativos de sauna, imersão gelada, relaxamento e experiências em meio à natureza" → "Estamos lançando a Zion Wellness Club: circuitos privativos de sauna, imersão gelada e relaxamento, em meio à natureza".',
        '"Dois modelos de negócio complementares, conectados pela mesma visão de crescimento" → "Dois modelos de negócio, uma mesma visão de crescimento".',
        '"Você contribui com capital, e nós com nossa experiência…" → "Você contribui com capital; nós, com experiência…". Promessa e condição ("conforme o modelo societário de cada projeto") preservadas.'],
 'V2': ['"Hoje, as pessoas não querem simplesmente viajar. Elas querem viver experiências, recuperar suas energias…" → "Hoje, as pessoas não querem apenas viajar. Querem recuperar a energia, fugir da rotina e se reconectar com a natureza" (removido "viver experiências").',
        '"Foi com essa visão que desenvolvemos a Zion Bubble Glamping, uma marca que há mais de seis anos atua no Brasil" → "Foi com essa visão que nasceu a Zion Bubble Glamping, há mais de seis anos no Brasil".',
        '"Um conceito de bem-estar pensado para atender hóspedes e clientes externos, através de experiências privativas…" → "…ampliamos essa visão com a Zion Wellness Club: experiências privativas de sauna, imersão gelada, massagem e relaxamento, para hóspedes e clientes externos".',
        '"…diversificar nossas fontes de receita, ampliar nosso público e explorar novas oportunidades" → "…diversificar nossas fontes de receita e explorar novas oportunidades de crescimento" (removido "ampliar nosso público").',
        'Removida a frase "Buscamos parceiros que compartilhem da nossa visão e queiram construir conosco o futuro das nossas operações" para respeitar o limite de 90 s sem acelerar a voz. O convite e a CTA foram mantidos.'],
 'V3': ['"Se você tem capital para investir e gostaria de entrar no mercado hoteleiro…" → "…e quer entrar no mercado hoteleiro…".',
        '"acumulamos experiência em desenvolvimento de empreendimentos, posicionamento de marca…" → "…em desenvolvimento, posicionamento de marca…" (removido "de empreendimentos").',
        '"Estamos integrando à nossa estratégia de crescimento a Zion Wellness Club, um novo modelo de negócio focado em experiências de bem-estar e luxo natural" → "Agora, integramos à nossa estratégia a Zion Wellness Club, um modelo focado em bem-estar e luxo natural".',
        'Removida a frase "Nossa visão é desenvolver operações complementares, aproveitando o conhecimento e a experiência que já construímos" e a frase "Agora, queremos avançar ainda mais" (redundantes).',
        '"Venha conhecer a Zion Collection." substituída pelo encerramento visual comum; a CTA falada é "preencha o formulário e conheça nossos projetos de expansão".'],
}
AJ['V4'] = ['Texto original com 149 palavras estourava os 90 s com pausas contemplativas e voz sem aceleração; reduzido para 130 palavras.',
 '"Criamos experiências. Construímos uma marca. Desenvolvemos nosso conhecimento operacional." → removido "Desenvolvemos nosso conhecimento operacional" (a ideia segue em "experiência em desenvolvimento e gestão hoteleira").',
 '"Para essa nova etapa, estamos selecionando sócios investidores…" → "Estamos selecionando sócios investidores…".',
 'Removida a frase "O próximo capítulo da nossa história pode ser construído com você." (o encerramento visual comum e a CTA falada "Inscreva-se e conheça nossa proposta de sociedade" foram mantidos).',
 'As demais frases estão idênticas ao texto enviado.']
for k, sc in build.SCRIPTS.items():
    d = info[k]
    L = [f'# {sc["name"]} — roteiro final de narração\n',
         f'Voz: **{sc["voice"]}** (catálogo ClickMax, pt-BR) · andamento da voz reduzido a {d["tempo"]:.2f}x (nunca acelerado) · duração total **{d["total"]:.1f} s** · {d["words"]} palavras.\n',
         '| Início | Fim | Texto narrado |', '|---|---|---|']
    for (sid, text, _), (a, b) in zip(sc['segs'], d['spans']):
        L.append(f'| {a:5.1f} s | {b:5.1f} s | {text} |')
    L.append('\n## Ajustes em relação ao PDF (registro obrigatório)\n')
    L += [f'- {x}' for x in AJ[k]]
    L.append('- Nenhuma cifra, projeção, garantia, número de unidades ou nome de entidade jurídica foi acrescentado.')
    open(OUT + f'ROTEIRO_{sc["name"]}.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('ok')
