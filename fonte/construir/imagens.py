"""Converte as capturas para WebP, desenha o esquema do contínuo e escreve dados/imagens.json."""
import json
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parents[1]
MEDIA = BASE / "site" / "media"
CAP = BASE / "capturas"
FONTES = {
    "modulo2": {"cartaz": BASE / "exemplos" / "alvo" / "cartaz.png", "compilar": CAP / "w_compilar.png", "ex1": CAP / "w_exemplo-1-caixa.png"},
    "modulo3": {"ex2": CAP / "w_exemplo-2-modelo.png", "ex3": CAP / "w_exemplo-3-interacao_toque.png"},
    "modulo4": {"ex4": CAP / "w_ex4_entrada.png"},
}

CONTINUO = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 470" width="1200" height="470" font-family="Segoe UI, Arial, sans-serif">
<title>O contínuo realidade-virtualidade de Milgram e Kishino (1994)</title>
<rect width="1200" height="470" fill="#ffffff"/>
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#0f766e"/><stop offset="1" stop-color="#6d28d9"/></linearGradient></defs>
<text x="600" y="48" text-anchor="middle" font-size="30" font-weight="700" fill="#0e0d12">Realidade mista (RM)</text>
<path d="M240 70 V86 H960 V70" fill="none" stroke="#0e0d12" stroke-width="3"/>
<rect x="60" y="120" width="1080" height="56" rx="28" fill="url(#g)"/>
<circle cx="110" cy="148" r="16" fill="#ffffff" stroke="#0e0d12" stroke-width="3"/>
<circle cx="1090" cy="148" r="16" fill="#ffffff" stroke="#0e0d12" stroke-width="3"/>
<circle cx="390" cy="148" r="12" fill="#ffffff"/>
<circle cx="810" cy="148" r="12" fill="#ffffff"/>
<path d="M390 176 V284 M810 176 V284" stroke="#6b6779" stroke-width="2" stroke-dasharray="6 6"/>
<text x="110" y="222" text-anchor="middle" font-size="26" font-weight="700" fill="#0f766e">Ambiente real</text>
<text x="110" y="250" text-anchor="middle" font-size="19" fill="#3f3b4c">só objetos reais</text>
<text x="1090" y="222" text-anchor="middle" font-size="26" font-weight="700" fill="#6d28d9">Ambiente virtual</text>
<text x="1090" y="250" text-anchor="middle" font-size="19" fill="#3f3b4c">tudo sintetizado (RV)</text>
<text x="390" y="314" text-anchor="middle" font-size="26" font-weight="700" fill="#0e0d12">Realidade aumentada (RA)</text>
<text x="390" y="342" text-anchor="middle" font-size="19" fill="#3f3b4c">o mundo físico, com virtual acrescentado</text>
<text x="810" y="314" text-anchor="middle" font-size="26" font-weight="700" fill="#0e0d12">Virtualidade aumentada (VA)</text>
<text x="810" y="342" text-anchor="middle" font-size="19" fill="#3f3b4c">um mundo sintético, com real acrescentado</text>
<text x="600" y="400" text-anchor="middle" font-size="21" fill="#3f3b4c">Quanto mais à esquerda, mais o mundo físico é a base da experiência;</text>
<text x="600" y="428" text-anchor="middle" font-size="21" fill="#3f3b4c">quanto mais à direita, mais o ambiente é gerado por computador.</text>
<text x="1180" y="460" text-anchor="end" font-size="15" fill="#6b6779">Esquema a partir de Milgram e Kishino (1994). CC BY-SA 4.0</text>
</svg>
"""


def main():
    info = {}
    for mod, imgs in FONTES.items():
        (MEDIA / mod).mkdir(parents=True, exist_ok=True)
        info[mod] = {}
        for ident, origem in imgs.items():
            im = Image.open(origem).convert("RGB")
            destino = MEDIA / mod / (ident + ".webp")
            im.save(destino, "WEBP", quality=86, method=6)
            info[mod][ident] = {"ficheiro": destino.name, "w": im.width, "h": im.height}
    (MEDIA / "modulo1").mkdir(parents=True, exist_ok=True)
    (MEDIA / "modulo1" / "continuo.svg").write_text(CONTINUO, encoding="utf-8")
    info["modulo1"] = {"continuo": {"ficheiro": "continuo.svg", "w": 1200, "h": 470}}
    (BASE / "dados" / "imagens.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
