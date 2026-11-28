"""Gera o HTML do «Checklist da página 7A · antes do cadastro e da conversa com o advogado» (2 páginas A4), no visual do e-book
do Pilar 7, da 6A e da 6B (Playfair Display + Inter, paleta da Trilha 1, a caixa «Faça agora» como molde). Conteúdo: PLANO.md,
seção 5.6, em nove blocos. Nenhum percentual, nenhum preço, nenhum prazo de contrato. Aviso educativo no fim.
Saída: src/checklist/checklist.html. Depois:
  node src/render.js src/checklist/checklist.html ../../../docs/trilha1/materiais/Pilar-7A-Parcerias-checklist.pdf --min 2 --max 2
Uso: python3 -I src/build_checklist.py"""
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from estilo import fontes_css, CORES, BASE, AVISO, JURI
from caso import PERG_CONTADOR

OUT = pathlib.Path(__file__).resolve().parent / "checklist"; OUT.mkdir(exist_ok=True)


def grupo(n, titulo, itens, nota="", cls=""):
    return (f'<div class="g {cls}"><div class="gt"><span>{n}</span><h3>{titulo}</h3></div>' + (f'<p class="nota">{nota}</p>' if nota else "")
            + '<ul class="chk">' + "".join(f"<li>{i}</li>" for i in itens) + "</ul></div>")


P1 = ('<div class="k">Trilha 1 · Pilar 7 · Aprofundamento 7A</div>'
      '<h1>Checklist da página 7A: <i>antes do cadastro e da conversa com o advogado</i></h1>'
      '<p class="deck">Marque cada item quando ele estiver feito, por escrito. Use junto com a ficha «Faça agora · A sua parceria» e com o e-book do aprofundamento 7A.</p><div class="regua"></div>'
      + grupo(1, "A conta antes da conversa", [
          "A 6A e a 6B feitas (ou a página 6), com a data de cada uma",
          "O veredito da 6B escrito na página 7A",
          "Se o veredito é Redesenhar, os redesenhos da 6B estão na pasta, para ir junto"])
      + grupo(2, "O que você quer resolver", [
          "Escrito em uma frase: «O que eu quero resolver com o meu terreno é…»",
          "A minha condição sobre a área, escrita",
          "Quanto eu quero operar: no dia a dia, acompanhar sem operar, ou não me envolver"])
      + grupo(3, "A modalidade", [
          "A preferida e a alternativa, <b>escolhidas por mim</b>, com o motivo",
          "A ficha não escolheu por mim: o encaixe de cada uma está com os motivos"])
      + grupo(4, "O quadro de quem entra com o quê", [
          "Todo item tem um lado ou «a definir»; a área está do meu lado",
          "Cada valor tem origem: 6A, cotação, estimativa ou em branco",
          "A conferência com a 6A bate, ou a diferença está explicada",
          "Somar por lado <b>não é dividir</b>: a divisão sai da análise de cada caso"])
      + grupo(5, "A área", [
          "Como ela entra: por contrato de uso, no capital da sociedade, ou «não sei»",
          "A pergunta ao advogado sobre a área está escrita"], nota=JURI))

P2 = (grupo(6, "A pasta para a análise", [
          "Matrícula atualizada e CAR com o mapa",
          "Zona confirmada (permite hospedagem) e consulta prévia protocolada",
          "Certidões do imóvel e do proprietário; ITR e CCIR (rural) ou IPTU (urbano)",
          "Fotos do terreno e o que já existe de infraestrutura, por escrito",
          "O Dossiê das páginas 0 a 7, a 6A, a 6B e a 7A em PDF",
          "Laudo de avaliação <b>só</b> se a área for entrar no capital, e depois da conversa"])
      + grupo(7, "Pergunte ao seu advogado", [
          "Qual instrumento mantém a área na minha matrícula nesta modalidade?",
          "SCP ou SPE: qual é a mais simples que resolve o meu risco real, e por quê?",
          "Quem decide o quê, como eu saio, e o que acontece se o projeto não sair do papel?",
          "De quem são as cabanas construídas na minha área, e o que acontece com elas no fim?",
          "Posso dar a área em garantia enquanto ela está no projeto?"], nota="Anote a data e o nome de quem respondeu.")
      + grupo(8, "Pergunte ao seu contador", [f"«{PERG_CONTADOR}»"], nota="Anote a data e o nome de quem respondeu.")
      + grupo(9, "Depois da 7A", [
          "Salvei o PDF da página 7A na pasta Meu Dossiê, ao lado da página 7",
          "Cadastrei o terreno no banco de áreas da Zion e anexei o Dossiê (ou marquei a data)",
          "Nada assinado antes do advogado. A Zion avalia cada caso"], cls="fim7")
      + '<div class="anot"><span class="k">Anotações · o que ainda falta perguntar, e a quem</span><div class="ln"></div><div class="ln"></div><div class="ln"></div></div>'
      + f'<p class="aviso">{AVISO} Esta lista não traz preço, percentual nem prazo de contrato: eles saem da análise de cada caso, do advogado e do contador.</p>')

EXTRA = """
@page{size:A4;margin:0}
.pg{width:210mm;height:297mm;padding:17mm 19mm 14mm;position:relative;break-after:page;overflow:hidden}
.pg:last-child{break-after:auto}
h1{font-size:21pt;line-height:1.16;margin:2mm 0 2.4mm;max-width:165mm}
.deck{font-family:'Playfair Display',serif;font-style:italic;font-size:10.6pt;line-height:1.5;color:var(--texto2);margin:0;max-width:160mm}
.regua{width:21mm;height:1.6px;background:var(--ouro-l);margin:4mm 0 4mm}
.g{background:var(--caixa);border:1px solid var(--bege);border-left:3px solid var(--ouro);border-radius:1.5mm;padding:3.4mm 4.6mm 2mm;margin:0 0 4mm}
.gt{display:flex;align-items:center;gap:2.6mm;margin-bottom:1.6mm}
.gt span{flex:none;width:7mm;height:7mm;border-radius:50%;background:var(--verde);color:var(--ouro);font-family:'Playfair Display',serif;font-size:11pt;display:flex;align-items:center;justify-content:center}
.gt h3{font-size:14pt;margin:0}
.nota{font-size:7.6pt;color:var(--texto2);margin:-.6mm 0 1.4mm 9.6mm}
.chk{list-style:none;padding-left:0;margin:0}
.chk li{position:relative;padding-left:6.4mm;margin-bottom:1.9mm;font-size:9.3pt;line-height:1.45}
.chk li:before{content:"";position:absolute;left:0;top:.5mm;width:3.4mm;height:3.4mm;border:1.2px solid var(--verde);border-radius:.7mm;background:#fff}
.fim7{background:var(--escuro);border-color:var(--escuro);color:#fff}
.fim7 .gt span{background:var(--ouro);color:var(--verde)} .fim7 h3{color:#fff}
.fim7 .chk li{color:#F2EFE6} .fim7 .chk li:before{border-color:var(--ouro);background:transparent}
.anot{border:1px dashed var(--ouro-p);border-radius:1.5mm;padding:3mm 4.4mm 1mm;margin-top:1mm}
.anot .k{display:block;margin-bottom:1mm}
.ln{border-bottom:1px solid var(--linha2);height:8.5mm}
.aviso{font-size:7.2pt;line-height:1.5;color:var(--texto2);border-top:1px solid var(--linha2);padding-top:2.6mm;margin-top:4mm}
"""
corpo = "".join(f'<section class="pg">{c}</section>\n' for c in (P1, P2))
html = (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Checklist da página 7A · Aprofundamento 7A · Parcerias com a Zion</title>'
        f"<style>{fontes_css(OUT)}{CORES}{BASE}{EXTRA}</style></head><body>{corpo}</body></html>")
texto = re.sub(r"<style>.*?</style>", "", html, flags=re.S)
texto = re.sub(r"<[^>]+>", " ", texto)
assert "—" not in texto and "–" not in texto, "travessão"
assert "%" not in texto and "R$" not in texto and "por cento" not in texto, "o checklist não leva percentual nem preço"
assert not re.search(r"\d+\s*(anos|meses)", texto), "o checklist não leva prazo de contrato"
for proibido in ("Helena", "Ribeirão", "Rodrigo", "Priscila", "Bloco", "aluno", "membro", "Land Bank", "garantid", "sócio da Zion", "pool", "Radar"):
    assert proibido not in texto, proibido
for obrig in ("A Zion avalia cada caso", "banco de áreas da Zion", "Não é oferta de investimento", JURI):
    assert obrig in texto, obrig
(OUT / "checklist.html").write_text(html, encoding="utf-8")
print("ok", OUT / "checklist.html")
