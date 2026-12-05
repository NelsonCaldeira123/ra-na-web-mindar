"""Blocos para escrever o conteúdo do REA em Python. Cada módulo devolve o mesmo modelo que o gerador usa."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


def P(html, cls=""):
    return {"t": "p", "cls": cls, "html": html}


def L(itens, ordenada=False):
    return {"t": "lista", "ordenada": ordenada, "itens": list(itens)}


def T(cab, linhas):
    out = [{"cab": True, "cls": [], "celulas": list(cab)}] if cab else []
    out += [{"cab": False, "cls": [], "celulas": list(l)} for l in linhas]
    return {"t": "tabela", "larguras": [], "linhas": out}


def C(tipo, html):
    """tipo: nota, aviso ou certo"""
    return {"t": "caixa", "tipo": tipo, "html": html}


def F(ident, alt, w, h, legenda=""):
    return {"t": "figura", "img": {"id": ident, "alt": alt, "w": w, "h": h}, "legenda": legenda}


def CODIGO(titulo, texto=None, ficheiro=None, de=None, ate=None):
    if ficheiro:
        linhas = (RAIZ / ficheiro).read_text(encoding="utf-8").splitlines()
        if de or ate:
            linhas = linhas[(de or 1) - 1:ate]
        texto = "\n".join(linhas)
    return {"t": "pre", "titulo": titulo, "texto": texto.strip("\n"), "inicio": (de or 1) if ficheiro else None,
            "ficheiro": ficheiro}


def V(pergunta, resposta):
    """Ponto de verificação, com a resposta escondida."""
    return {"t": "verifica", "pergunta": pergunta, "resposta": resposta}


def BOTAO(href, texto):
    return P('<a class="botao" href="%s" target="_blank" rel="noopener">%s</a>' % (href, texto))


def passo(ident, rotulo, titulo, blocos, tempo=None, notas="", cp=False, tipo="passo"):
    return {"id": ident, "tipo": tipo, "oculto": False, "rotulo": rotulo, "titulo": titulo, "checkpoint": cp,
            "blocos": blocos, "notas": notas, "tempo": tempo, "desconhecidos": []}


def seccao(ident, rotulo, titulo, intro):
    return passo(ident, rotulo, titulo, [P(intro)], tipo="sec")


def capa(titulo, sub, tec):
    return passo("capa", "", titulo, [P(sub, "sub"), P(tec, "capa-tec")], tipo="capa")


def parte(ident, descricao, passos):
    return {"id": ident, "descricao": descricao, "passos": passos}
