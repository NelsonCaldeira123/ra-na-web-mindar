#!/usr/bin/env python3
"""
Realidade aumentada na Web com MindAR: cria os dois pacotes de distribuição a partir da pasta do recurso.

  RA_na_Web_MindAR_v<versão>.zip           pacote web: descomprime-se e abre-se index.html
  RA_na_Web_MindAR_v<versão>_SCORM12.zip   o mesmo conteúdo, com imsmanifest.xml, para um LMS (Moodle, por exemplo)

Uso:  python fonte/construir/empacotar.py [pasta_de_destino]
      Sem argumento, os pacotes ficam ao lado da pasta do recurso.

Código: licença MIT (c) 2026 Armando Almeida, Lara Rocha e Nelson Caldeira.
"""
import json
import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

AQUI = Path(__file__).resolve().parent
if (AQUI.parent.parent / "index.html").exists():     # dentro do pacote: fonte/construir/empacotar.py
    RAIZ, DADOS = AQUI.parent.parent, AQUI.parent / "dados"
else:                                                # no repositório: construir/empacotar.py e site/
    RAIZ, DADOS = AQUI.parent / "site", AQUI.parent / "dados"
CURSO = json.loads((DADOS / "curso.json").read_text(encoding="utf-8"))
VERSAO = CURSO["versao"]
TITULO = "%s: %s" % (CURSO["titulo"], CURSO["subtitulo"][0].lower() + CURSO["subtitulo"][1:])
IGNORAR = {"__pycache__", ".git", ".DS_Store", "Thumbs.db", "desktop.ini"}
DATA_FIXA = (2026, 11, 30, 12, 0, 0)   # data gravada nos ZIP, para pacotes iguais de cada vez


def ficheiros(scorm):
    lista = []
    for p in sorted(RAIZ.rglob("*"), key=lambda q: q.relative_to(RAIZ).as_posix()):
        rel = p.relative_to(RAIZ)
        if not p.is_file() or (set(rel.parts) & IGNORAR) or p.suffix == ".pyc":
            continue
        if not scorm and rel.as_posix() == "scorm.html":
            continue
        lista.append(p)
    return lista


def manifesto(lista):
    itens = "\n".join('      <file href="%s"/>' % escape(p.relative_to(RAIZ).as_posix(), {'"': "&quot;"}) for p in lista)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<manifest identifier="ra-na-web-mindar-v{VERSAO.replace('.', '-')}" version="{VERSAO}"
  xmlns="http://www.imsproject.org/xsd/imscp_rootv1p1p2"
  xmlns:adlcp="http://www.adlnet.org/xsd/adlcp_rootv1p2"
  xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
  xsi:schemaLocation="http://www.imsproject.org/xsd/imscp_rootv1p1p2 imscp_rootv1p1p2.xsd http://www.adlnet.org/xsd/adlcp_rootv1p2 adlcp_rootv1p2.xsd">
  <metadata>
    <schema>ADL SCORM</schema>
    <schemaversion>1.2</schemaversion>
  </metadata>
  <organizations default="org-ra-web">
    <organization identifier="org-ra-web">
      <title>{escape(TITULO)}</title>
      <item identifier="item-ra-web" identifierref="res-ra-web" isvisible="true">
        <title>{escape(TITULO)}</title>
      </item>
    </organization>
  </organizations>
  <resources>
    <resource identifier="res-ra-web" type="webcontent" adlcp:scormtype="sco" href="scorm.html">
{itens}
    </resource>
  </resources>
</manifest>
"""


def acrescentar(z, nome, dados, comprimir=True):
    info = zipfile.ZipInfo(nome, DATA_FIXA)
    info.compress_type = zipfile.ZIP_DEFLATED if comprimir else zipfile.ZIP_STORED
    info.external_attr = 0o644 << 16
    z.writestr(info, dados, compresslevel=9 if comprimir else None)


def criar(destino, scorm):
    lista = ficheiros(scorm)
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        if scorm:
            acrescentar(z, "imsmanifest.xml", manifesto(lista).encode("utf-8"))
        for p in lista:
            rel = p.relative_to(RAIZ).as_posix()
            ja_comprimido = p.suffix.lower() in (".webp", ".woff2", ".zip", ".jpg", ".png", ".mp4")
            acrescentar(z, rel if scorm else "RA_na_Web_MindAR/" + rel, p.read_bytes(), comprimir=not ja_comprimido)
    with zipfile.ZipFile(destino) as z:
        assert z.testzip() is None
        print(f"{destino.name}: {len(z.namelist())} ficheiros, {destino.stat().st_size / 1e6:.2f} MB")


def main():
    pasta = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else RAIZ.parent
    pasta.mkdir(parents=True, exist_ok=True)
    criar(pasta / f"RA_na_Web_MindAR_v{VERSAO}.zip", scorm=False)
    criar(pasta / f"RA_na_Web_MindAR_v{VERSAO}_SCORM12.zip", scorm=True)


if __name__ == "__main__":
    main()
