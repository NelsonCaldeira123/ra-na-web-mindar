#!/usr/bin/env python3
"""
Realidade aumentada na Web com MindAR: gera o sítio estático a partir de dados/.

Uso:
  python3 construir/conteudo/escrever.py   (escreve dados/*.json a partir dos módulos em Python)
  python3 construir/gerar.py               (escreve o sítio em site/)
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
BASE = AQUI.parent
DADOS = BASE / "dados"
SITE = BASE / "site"
sys.path.insert(0, str(AQUI))

curso = json.loads((DADOS / "curso.json").read_text(encoding="utf-8"))
quiz = json.loads((DADOS / "quiz.json").read_text(encoding="utf-8"))
MODELOS = {m["id"]: json.loads((DADOS / (m["id"] + ".json")).read_text(encoding="utf-8")) for m in curso["modulos"]}
IMAGENS = json.loads((DADOS / "imagens.json").read_text(encoding="utf-8")) if (DADOS / "imagens.json").exists() else {}
TITULO = curso["titulo"]
AUTORES = " e ".join([", ".join(a["nome"] for a in curso["autores"][:-1]), curso["autores"][-1]["nome"]])


def e(t):
    return html.escape(t, quote=True)


def sem_tags(h):
    return html.unescape(re.sub(r"<[^>]+>", "", h))


def minutos(n):
    if not n:
        return ""
    h, m = divmod(n, 60)
    if h and m:
        return "%d h %02d" % (h, m)
    if h:
        return "%d h" % h
    return "%d min" % m


# --------------------------------------------------------------------------- blocos

def figura(mod, b):
    img = b["img"]
    info = IMAGENS.get(mod, {}).get(img["id"], {})
    ficheiro = info.get("ficheiro", img["id"] + ".webp")
    w, h = info.get("w") or img["w"], info.get("h") or img["h"]
    leg = '<figcaption>%s</figcaption>' % b["legenda"] if b.get("legenda") else ""
    largo = " largo" if w / h > 1.6 else ""
    return ('<figure class="fig%s"><button class="ampliar" type="button" aria-label="Ampliar a imagem: %s">'
            '<img src="media/%s/%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async"></button>%s</figure>'
            % (largo, e(img["alt"]), mod, ficheiro, e(img["alt"]), w, h, leg))


ROTULO_CAIXA = {"nota": "Nota", "aviso": "Atenção", "certo": "Confirme"}


def codigo(b):
    linhas = b["texto"].split("\n")
    corpo = "\n".join('<span class="l">%s</span>' % (e(l) or " ") for l in linhas)
    num = b.get("inicio")
    cls = "codigo numerado" if num else "codigo"
    estilo = ' style="counter-reset: ln %d"' % (num - 1) if num else ""
    onde = ""
    if b.get("ficheiro") and num:
        onde = ' <span class="linhas">linhas %d a %d</span>' % (num, num + len(linhas) - 1) if (num > 1) else ""
    return ('<figure class="%s"><figcaption><code>%s</code>%s<button class="botao pequeno copiar" type="button">Copiar</button></figcaption>'
            '<div class="rolavel" role="group" aria-label="Código: %s" tabindex="0"><pre%s><code>%s</code></pre></div></figure>'
            % (cls, e(b["titulo"]), onde, e(b["titulo"]), estilo, corpo))


def bloco(mod, b, titulo_passo=""):
    t = b["t"]
    if t == "p":
        cls = b.get("cls", "")
        if "capa-tec" in cls:
            return '<p class="tec">%s</p>' % b["html"]
        if "sub" in cls:
            return '<p class="intro">%s</p>' % b["html"]
        return "<p>%s</p>" % b["html"]
    if t == "lista":
        tag = "ol" if b["ordenada"] else "ul"
        return "<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % i for i in b["itens"]), tag)
    if t == "tabela":
        cab = [l for l in b["linhas"] if l["cab"]]
        corpo = [l for l in b["linhas"] if not l["cab"]]
        out = ['<div class="rolavel" role="group" aria-label="Tabela: %s" tabindex="0"><table>' % e(sem_tags(titulo_passo))]
        for l in cab:
            out.append("<thead><tr>%s</tr></thead>" % "".join(('<th scope="col">%s</th>' % c) if c else "<td></td>" for c in l["celulas"]))
        out.append("<tbody>")
        for l in corpo:
            out.append("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in l["celulas"]))
        out.append("</tbody></table></div>")
        return "".join(out)
    if t == "caixa":
        return ('<div class="caixa caixa-%s" role="note"><span class="caixa-rotulo">%s</span><p>%s</p></div>'
                % (b["tipo"], ROTULO_CAIXA.get(b["tipo"], "Nota"), b["html"]))
    if t == "figura":
        return figura(mod, b)
    if t == "pre":
        return codigo(b)
    if t == "verifica":
        return ('<div class="pensa"><p><strong>Ponto de verificação:</strong> %s</p>'
                '<details><summary>Ver a resposta</summary><p>%s</p></details></div>' % (e(b["pergunta"]), e(b["resposta"])))
    return ""


def passo_html(mod, s):
    figs = [b for b in s["blocos"] if b["t"] == "figura"]
    resto = [b for b in s["blocos"] if b["t"] != "figura"]
    def proporcao(b):
        info = IMAGENS.get(mod, {}).get(b["img"]["id"], {})
        return (info.get("w") or b["img"]["w"]) / (info.get("h") or b["img"]["h"])
    duas = bool(figs and resto and not any(b["t"] in ("pre", "tabela") for b in resto) and all(proporcao(f) <= 1.6 for f in figs))
    if duas:
        corpo = ('<div class="passo-texto">%s</div><div class="passo-figuras">%s</div>'
                 % ("".join(bloco(mod, b, s["titulo"]) for b in resto), "".join(bloco(mod, b) for b in figs)))
    else:
        corpo = '<div class="passo-texto">%s</div>' % "".join(bloco(mod, b, s["titulo"]) for b in s["blocos"])
    cls = "passo" + (" duas" if duas else "") + (" checkpoint" if s["checkpoint"] else "")
    tempo = '<span class="tempo">cerca de %s</span>' % minutos(s["tempo"]) if s.get("tempo") else ""
    feito = "Consegui" if s["checkpoint"] else "Feito"
    return (
        '<article class="%s" id="%s">'
        '<header class="passo-topo"><p class="rotulo">%s</p>%s<h3>%s</h3></header>'
        '<div class="passo-corpo">%s</div>'
        '<footer class="passo-fim"><label class="feito"><input type="checkbox" data-passo="%s"> %s</label>'
        '<div class="navegar"><button class="botao pequeno" type="button" data-ir="-1">Anterior</button>'
        '<button class="botao pequeno cheio" type="button" data-ir="1">Seguinte</button></div></footer>'
        '</article>' % (cls, s["id"], s["rotulo"] or "Passo", tempo, s["titulo"], corpo, s["id"], feito)
    )


def organizar(modelo):
    capa, partes = None, []
    for p in modelo["partes"]:
        cab, itens = None, []
        for s in p["passos"]:
            if s["tipo"] == "capa":
                capa = s
            elif s["tipo"] == "sec":
                cab = s
            else:
                itens.append(s)
        partes.append({"id": "parte-" + p["id"], "titulo": cab["titulo"] if cab else "Antes de começar",
                       "rotulo": cab["rotulo"] if cab else "", "intro": cab["blocos"][0]["html"] if cab else "",
                       "descricao": p["descricao"], "itens": itens, "tempo": sum(s.get("tempo") or 0 for s in itens)})
    return capa, partes


# --------------------------------------------------------------------------- páginas

def partilha(titulo, descricao):
    """Metadados para a pré-visualização da ligação em redes sociais e aplicações de mensagens."""
    if not curso.get("site"):
        return ""
    return ('<meta property="og:type" content="website">\n<meta property="og:title" content="%s">\n'
            '<meta property="og:description" content="%s">\n<meta property="og:image" content="%smedia/capa-og.jpg">\n'
            '<meta name="twitter:card" content="summary_large_image">\n' % (e(titulo), e(descricao), curso["site"]))


def cabeca(titulo, descricao, extra=""):
    return (
        '<!doctype html>\n<html lang="pt-PT">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<title>%s</title>\n<meta name="description" content="%s">\n'
        '<meta name="author" content="%s">\n%s<link rel="icon" href="data:,">\n<link rel="stylesheet" href="css/estilo.css">\n%s</head>\n'
        % (e(titulo), e(descricao), e(AUTORES), partilha(titulo, descricao), extra)
    )


def barra(onde, direita=""):
    return (
        '<a class="saltar" href="#conteudo">Saltar para o conteúdo</a>\n'
        '<nav class="barra" aria-label="Recurso"><div class="conteudo"><a class="marca" href="index.html">%s</a>'
        '<span class="onde">%s</span>%s</div></nav>\n' % (e(curso["curto"]), onde, direita)
    )


def rodape():
    return (
        '<footer class="rodape"><div class="conteudo"><p><i>%s</i>, de %s (%s). Conteúdos com licença '
        '<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.pt">CC BY-SA 4.0</a>; código com licença MIT. '
        '<a href="index.html#sobre">Sobre este recurso</a> · <a href="index.html#exemplos">Exemplos</a> · '
        '<a href="glossario.html">Glossário</a> · <a href="guia-docente.html">Guia do docente</a></p></div></footer>\n'
        '<dialog class="lupa" aria-label="Imagem ampliada"><div class="lupa-img"></div><p></p>'
        '<form method="dialog"><button class="botao pequeno">Fechar</button></form></dialog>\n'
        '<script src="js/app.js"></script>\n</body>\n</html>\n' % (e(TITULO), e(AUTORES), curso["ano"])
    )


def quiz_html(mod):
    perguntas = quiz.get(mod) or []
    out = ['<section class="parte" id="autoavaliacao" aria-labelledby="t-quiz"><div class="parte-topo">'
           '<p class="rotulo">Autoavaliação</p><h2 id="t-quiz">Confirme o que ficou</h2>'
           '<p>%d perguntas de escolha múltipla, com resposta comentada. As respostas ficam apenas no seu navegador.</p></div>'
           '<form class="quiz" data-aula="%s">' % (len(perguntas), mod)]
    for i, q in enumerate(perguntas):
        ops = "".join('<label><input type="radio" name="q%d" value="%d"> <span>%s</span></label>' % (i, k, e(o)) for k, o in enumerate(q["o"]))
        out.append('<fieldset data-certa="%d"><legend>%d. %s</legend>%s<p class="retorno" hidden><strong class="veredicto"></strong>%s</p></fieldset>'
                   % (q["c"], i + 1, e(q["p"]), ops, e(q["r"])))
    out.append('<p><button class="botao cheio" type="submit">Ver o resultado</button> <button class="botao" type="reset">Limpar</button></p>'
               '<p class="resultado" role="status" aria-live="polite"></p></form></section>')
    return "".join(out)


def pagina_modulo(meta, modelo, anterior, seguinte):
    mod = meta["id"]
    capa, partes = organizar(modelo)
    total = sum(len(p["itens"]) for p in partes)
    sub = " ".join(b["html"] for b in capa["blocos"] if "tec" not in b.get("cls", ""))
    tec = " ".join(b["html"] for b in capa["blocos"] if "tec" in b.get("cls", ""))
    out = [cabeca("Módulo %s: %s · %s" % (meta["num"], sem_tags(meta["titulo"]), TITULO), meta["resumo"])]
    out.append('<body data-aula="%s">\n' % mod)
    out.append(barra("Módulo %s · %s" % (meta["num"], e(meta["titulo"])),
                     '<span class="progresso" role="status"><span class="trilho" aria-hidden="true"><span class="cheio"></span></span>'
                     '<span class="texto">0 de %d passos</span></span>'
                     '<button class="botao pequeno" type="button" id="modoPasso" aria-pressed="false">Passo a passo</button>' % total))
    out.append('<header class="capa"><div class="conteudo"><p class="sobre">%s · Módulo %s</p><h1>%s</h1>'
               '<p class="sub">%s</p><p class="tec">%s</p><ul class="ficha">%s</ul></div></header>\n'
               % (e(TITULO), meta["num"], capa["titulo"], sub, tec, "".join("<li>%s</li>" % e(x) for x in [meta["tipo"], meta["duracao"]] + meta["precisa"])))
    out.append('<div class="conteudo aula"><nav class="indice" aria-label="Índice do módulo">'
               '<h2>Neste módulo</h2><button class="botao pequeno abrir-indice" type="button" aria-expanded="false">Ver o índice</button><ol>')
    for p in partes:
        out.append('<li><a class="parte-lig" href="#%s">%s</a><ol>' % (p["id"], sem_tags(p["titulo"])))
        for s in p["itens"]:
            out.append('<li%s><a href="#%s">%s</a></li>' % (' class="cp"' if s["checkpoint"] else "", s["id"], sem_tags(s["titulo"])))
        out.append("</ol></li>")
    out.append('<li><a class="parte-lig" href="#autoavaliacao">Autoavaliação</a></li></ol></nav>\n<main id="conteudo">')
    out.append('<p id="continuar" class="caixa caixa-nota" hidden><a href="#"></a></p>')
    for p in partes:
        out.append('<section class="parte" id="%s" aria-labelledby="t-%s"><div class="parte-topo">' % (p["id"], p["id"]))
        if p["rotulo"]:
            out.append('<p class="rotulo">%s</p>' % p["rotulo"])
        out.append('<h2 id="t-%s">%s</h2>' % (p["id"], p["titulo"]))
        if p["intro"]:
            out.append('<p class="intro">%s</p>' % p["intro"])
        if p["descricao"]:
            out.append('<p><strong>Nesta parte:</strong> %s</p>' % e(p["descricao"][0].lower() + p["descricao"][1:]))
        n = len(p["itens"])
        out.append('<p class="tempo">%d %s · cerca de %s</p></div>' % (n, "passos" if n != 1 else "passo", minutos(p["tempo"])))
        for s in p["itens"]:
            out.append(passo_html(mod, s))
        out.append("</section>\n")
    out.append(quiz_html(mod))
    nav = []
    if anterior:
        nav.append('<a class="botao" href="%s">Módulo %s: %s</a>' % (anterior["ficheiro"], anterior["num"], e(anterior["titulo"])))
    nav.append('<a class="botao" href="index.html">Todos os módulos</a>')
    if seguinte:
        nav.append('<a class="botao cheio" href="%s">Módulo %s: %s</a>' % (seguinte["ficheiro"], seguinte["num"], e(seguinte["titulo"])))
    out.append('<nav class="passo-fim sem-impressao" aria-label="Outros módulos">%s</nav>' % "".join(nav))
    out.append("</main></div>\n")
    out.append(rodape())
    tempo = sum(p["tempo"] for p in partes)
    return "".join(out), {"total": total, "tempo": tempo, "checkpoints": sum(1 for p in partes for s in p["itens"] if s["checkpoint"])}


def pagina_glossario():
    termos = json.loads((DADOS / "glossario.json").read_text(encoding="utf-8"))
    out = [cabeca("Glossário · " + TITULO, "Glossário do recurso educativo aberto " + TITULO + ".")]
    out.append("<body>\n")
    out.append(barra("Glossário"))
    out.append('<main id="conteudo"><section class="bloco" aria-labelledby="t-glos"><div class="conteudo"><h1 id="t-glos">Glossário</h1>'
               '<p class="estreito">Os termos que aparecem nos quatro módulos, por ordem alfabética. Os nomes de elementos, atributos e eventos ficam como no código.</p>'
               '<dl class="glossario">%s</dl></div></section></main>\n'
               % "".join("<dt>%s</dt><dd>%s</dd>" % (e(t), e(d)) for t, d in sorted(termos, key=lambda x: x[0].lower())))
    out.append(rodape())
    return "".join(out)


FONTE = ["construir/gerar.py", "construir/paginas.py", "construir/empacotar.py", "construir/estilo.css", "construir/app.js",
         "construir/scorm.html", "construir/imagens.py", "construir/capa.py", "construir/cartaz.py", "construir/modelo3d.mjs",
         "construir/compilar.html", "construir/compilar.py", "construir/conteudo/base.py", "construir/conteudo/escrever.py",
         "construir/conteudo/m1.py", "construir/conteudo/m2.py", "construir/conteudo/m3.py", "construir/conteudo/m4.py"]


def construir():
    import paginas
    if SITE.exists():
        for f in SITE.iterdir():
            if f.name != "media":
                shutil.rmtree(f) if f.is_dir() else f.unlink()
    for d in ("css", "js", "fontes", "fonte/dados", "fonte/construir/conteudo"):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    for f in (BASE / "fontes").iterdir():
        shutil.copyfile(f, SITE / "fontes" / f.name)
    shutil.copyfile(AQUI / "estilo.css", SITE / "css" / "estilo.css")
    shutil.copyfile(AQUI / "app.js", SITE / "js" / "app.js")
    shutil.copyfile(AQUI / "scorm.html", SITE / "scorm.html")
    shutil.copytree(BASE / "exemplos", SITE / "exemplos")
    for rel in FONTE:
        if (BASE / rel).exists():
            shutil.copyfile(BASE / rel, SITE / "fonte" / rel)
    for f in DADOS.glob("*.json"):
        shutil.copyfile(f, SITE / "fonte" / "dados" / f.name)
    mods = curso["modulos"]
    for meta in mods:     # a duração vem da soma dos tempos dos passos, arredondada ao quarto de hora
        t = sum(p["tempo"] for p in organizar(MODELOS[meta["id"]])[1])
        meta["duracao"] = "cerca de " + minutos(int(round(t / 15.0)) * 15)
    numeros = {}
    for i, meta in enumerate(mods):
        pag, n = pagina_modulo(meta, MODELOS[meta["id"]], mods[i - 1] if i else None, mods[i + 1] if i + 1 < len(mods) else None)
        (SITE / meta["ficheiro"]).write_text(pag, encoding="utf-8")
        numeros[meta["id"]] = n
    g = sys.modules[__name__]
    (SITE / "index.html").write_text(paginas.inicio(g, numeros), encoding="utf-8")
    (SITE / "guia-docente.html").write_text(paginas.guia(g, numeros), encoding="utf-8")
    (SITE / "glossario.html").write_text(pagina_glossario(), encoding="utf-8")
    for nome, texto in paginas.textos(g, numeros).items():
        (SITE / nome).write_text(texto, encoding="utf-8")
    print("páginas:", ", ".join(sorted(f.name for f in SITE.glob("*.html"))), "|", numeros)


if __name__ == "__main__":
    construir()
