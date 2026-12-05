"""Gera a capa larga (Notion, README) e a imagem de partilha (og:image) do REA."""
import asyncio
from pathlib import Path
from PIL import Image
from playwright.async_api import async_playwright

AQUI = Path(__file__).resolve().parent
MODELO = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:SG;src:url(space-grotesk-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:SG;src:url(space-grotesk-latin-500-normal.woff2);font-weight:500}
html,body{margin:0;width:%(W)dpx;height:%(H)dpx;overflow:hidden;background:#0e0d12;font-family:SG,sans-serif}
.fundo{position:absolute;inset:0;background:
 radial-gradient(%(g1)s at 78%% 50%%, rgba(109,40,217,.6), transparent 70%%),
 radial-gradient(%(g2)s at 6%% 100%%, rgba(15,118,110,.5), transparent 70%%),
 linear-gradient(120deg,#0e0d12 0%%,#17112a 60%%,#0e0d12 100%%)}
.grelha{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:%(q)dpx %(q)dpx}
.texto{position:absolute;left:%(tx)dpx;top:%(ty)dpx;width:%(tw)dpx;color:#fff}
.k{font-weight:500;letter-spacing:.2em;font-size:%(fk)dpx;color:#c4b5fd;text-transform:uppercase;white-space:nowrap}
h1{font-weight:700;font-size:%(fh)dpx;line-height:1;margin:%(m1)dpx 0 %(m2)dpx;letter-spacing:-.02em;white-space:nowrap}
h1 span{background:linear-gradient(90deg,#a78bfa,#2dd4bf);-webkit-background-clip:text;color:transparent}
.s{font-weight:500;font-size:%(fs)dpx;line-height:1.3;color:#e4e1ee}
.cartaz{position:absolute;left:%(cx)dpx;top:%(cy)dpx;width:%(cw)dpx;transform:rotate(-8deg);border-radius:10px;box-shadow:0 30px 60px rgba(0,0,0,.6);opacity:.92}
.tel{position:absolute;left:%(px)dpx;top:%(py)dpx;width:%(pw)dpx;height:%(ph)dpx;border-radius:%(pr)dpx;background:#000;padding:%(pp)dpx;box-sizing:border-box;box-shadow:0 40px 80px rgba(0,0,0,.65),0 0 0 2px rgba(255,255,255,.18);transform:rotate(4deg)}
.tel img{width:100%%;height:100%%;object-fit:cover;object-position:50%% 35%%;border-radius:%(ir)dpx}
</style></head><body>
<div class="fundo"></div><div class="grelha"></div>
<img class="cartaz" src="cartaz.webp">
<div class="tel"><img src="ex2.webp"></div>
<div class="texto"><div class="k">Recurso educativo aberto</div>
<h1>Realidade aumentada<br><span>na Web com MindAR</span></h1>
<div class="s">Do cartaz impresso ao smartphone, sem instalar nada.</div></div>
</body></html>"""
CAPA = dict(W=2400, H=800, g1="900px 600px", g2="800px 500px", q=64, tx=300, ty=236, tw=1300, fk=28, fh=112, m1=18, m2=22, fs=38,
            cx=1640, cy=190, cw=300, px=1790, py=130, pw=400, ph=540, pr=48, pp=14, ir=36)
OG = dict(W=1200, H=630, g1="560px 460px", g2="480px 360px", q=48, tx=70, ty=190, tw=700, fk=19, fh=64, m1=14, m2=18, fs=25,
          cx=760, cy=140, cw=230, px=860, py=90, pw=290, ph=440, pr=40, pp=11, ir=30)


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for nome, d in (("capa-rea-v2", CAPA), ("capa-og", OG)):
            (AQUI / (nome + ".html")).write_text(MODELO % d, encoding="utf-8")
            pg = await b.new_page(viewport={"width": d["W"], "height": d["H"]})
            await pg.goto((AQUI / (nome + ".html")).as_uri()); await pg.wait_for_timeout(700)
            await pg.screenshot(path=str(AQUI / (nome + ".png"))); await pg.close()
            Image.open(AQUI / (nome + ".png")).convert("RGB").save(AQUI / (nome + ".jpg"), quality=86, optimize=True)
            print(nome, (AQUI / (nome + ".jpg")).stat().st_size)
        await b.close()

asyncio.run(main())
