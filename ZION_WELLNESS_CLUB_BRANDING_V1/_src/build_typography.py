import sys,pathlib,json;sys.path.insert(0,str(pathlib.Path(__file__).parent))
import brand as b, theme
O=b.ROOT/"04_TYPOGRAPHY"
HIER=[("Apresentações (1920×1080)","Título 96/100 · Cormorant 500","Subtítulo 40/52 · Manrope 500","Corpo 28/42 · Manrope 400 (mínimo 24)","Legenda 20 · Manrope 500 +8%"),
 ("Sites (desktop / mobile)","H1 72/76 · 44/48 Cormorant 500","H2 48/54 · 32/38 Cormorant 600","Corpo 18/30 · 17/28 Manrope 400","Botão 14 caixa-alta +12% Manrope 600"),
 ("Redes sociais (1080×1350)","Headline 110–140 Cormorant 500","Apoio 34–38 Manrope 500","Legenda mínima 24 Manrope 500","Eyebrow 22 caixa-alta +24% Manrope 600"),
 ("Placas e sinalização","Título: Cormorant 600, caixa-alta ou alta/baixa","Instrução: Manrope 600","Regra prática: 1 cm de altura de caixa-alta para cada 3 m de leitura (validar com o fornecedor)","Pictograma sempre com texto"),
 ("Materiais impressos","Título 24–40 pt Cormorant 500","Subtítulo 12–14 pt Manrope 600","Corpo 9,5–10,5 pt Manrope 400, entrelinha 150%","Nota legal 7,5 pt mínimo"),
 ("Campanhas (anúncios)","Headline ≥ 90 px em 1080 de largura, Cormorant 500","Frase conceitual em Cormorant itálico","CTA Manrope 600 caixa-alta +12%","Aviso legal ≥ 20 px, em painel sólido")]
html=f"""<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Zion Wellness Club · Tipografia</title><style>{theme.font_face('fonts')}{theme.root_vars()}
*{{box-sizing:border-box}}body{{margin:0;background:var(--zwc-offwhite);color:var(--zwc-charcoal);font:400 16px/1.6 Manrope,sans-serif}}
section{{padding:64px 72px;border-bottom:1px solid rgba(36,61,50,.15)}}.dk{{background:var(--zwc-forest);color:var(--zwc-offwhite)}}
.e{{font:600 11px Manrope;letter-spacing:.24em;text-transform:uppercase;color:var(--zwc-moss);margin:0 0 16px}}.dk .e{{color:var(--zwc-sand)}}
h1{{font:500 96px/1 'Cormorant Garamond';margin:0 0 24px}}h2{{font:500 48px/1.1 'Cormorant Garamond';margin:0 0 16px}}.it{{font:italic 400 44px/1.25 'Cormorant Garamond';max-width:900px}}
table{{border-collapse:collapse;width:100%;font-size:14px}}td,th{{border-top:1px solid rgba(36,61,50,.2);padding:10px 12px;text-align:left;vertical-align:top}}.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:32px}}
.big{{font-size:150px;line-height:1;font-family:'Cormorant Garamond';font-weight:500}}</style>
<section class="dk"><p class="e">Zion Wellness Club · Tipografia V1</p><h1>Reset. Recover. Live.</h1><p class="it">O luxo de ter tempo para você.</p></section>
<section><p class="e">Títulos · Cormorant Garamond</p><div class="g"><div><div class="big">Aa</div><p>Cormorant Garamond · 400 · 500 · 600 · 700 · itálico<br>Serifada de alto contraste. Licença OFL 1.1.</p></div><div style="grid-column:span 2"><h2>Menos ruído. Mais vida.</h2><p style="font:500 32px/1.2 'Cormorant Garamond'">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz 0123456789 ÁÉÍÓÚ ÂÊÔ ÃÕ Ç</p></div></div></section>
<section><p class="e">Texto · Manrope</p><div class="g"><div><div class="big" style="font-family:Manrope;font-weight:500">Aa</div><p>Manrope · 400 · 500 · 600<br>Sans-serif geométrica e neutra. Licença OFL 1.1.</p></div><div style="grid-column:span 2"><p style="font:600 22px Manrope">Circuito privativo para uma ou duas pessoas.</p><p>Calor, frio e descanso em sequência, integrados à natureza. ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz 0123456789 ÁÉÍÓÚ ÂÊÔ ÃÕ Ç</p></div></div></section>
<section class="dk"><p class="e">Editorial · frases conceituais</p><p class="it" style="font-size:64px">O verdadeiro luxo é viver bem.</p><p>Cormorant Garamond itálico 400/500, uma frase por tela, com muito respiro.</p></section>
<section><p class="e">Hierarquia por aplicação</p><table><tr><th>Aplicação</th><th>Título</th><th>Subtítulo</th><th>Corpo</th><th>Detalhe</th></tr>{''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in HIER)}</table></section>
<section><p class="e">Alternativas avaliadas (todas OFL 1.1)</p><div class="g"><div><p style="font:500 40px 'Cormorant Garamond'">Cormorant Garamond</p><p>Escolhida. Delicada em tamanhos grandes, coerente com o Cormorant já usado pela Zion.</p></div><div><p style="font:600 34px Georgia,serif">Playfair Display</p><p>Reserva para títulos. Mais robusta e comercial; já aparece nos materiais Founders. Evita-se como principal para não repetir o tom de campanha de venda.</p></div><div><p style="font:600 28px Manrope">Manrope · DM Sans</p><p>Manrope escolhida pela legibilidade em tela pequena e pelos números tabulares (investidores). DM Sans é a reserva.</p></div></div></section>"""
(O/"especimen.html").write_text(html)
(O/"hierarquia.json").write_text(json.dumps([dict(aplicacao=r[0],titulo=r[1],subtitulo=r[2],corpo=r[3],detalhe=r[4]) for r in HIER],ensure_ascii=False,indent=1))
(O/"LICENCAS_E_USO.md").write_text("""# Licenças e uso das fontes
| Fonte | Papel | Licença | Observação |
|---|---|---|---|
| Cormorant Garamond | Títulos e itálico editorial | SIL OFL 1.1 | Uso comercial permitido, inclusive embutida em PDF, site e impressos. Arquivo de licença incluído em fonts/. |
| Manrope | Texto | SIL OFL 1.1 | Idem. |
| Playfair Display | Alternativa | SIL OFL 1.1 | Não incluída nos arquivos; instalar via Google Fonts ou Fontsource. |
| DM Sans | Alternativa | SIL OFL 1.1 | Idem. |
| Aventa | Não usada neste sistema | Licença comercial não documentada no repositório | Mantida apenas no site institucional existente. |

Fonte da verificação: metadado de licença dos pacotes @fontsource (OFL-1.1) e arquivos LICENSE copiados. Isto não é parecer jurídico.
Arquivos woff2 em `fonts/` (latin). Para impressão profissional, baixar os TTF/OTF originais no repositório de cada fonte.
""")
print('ok')
