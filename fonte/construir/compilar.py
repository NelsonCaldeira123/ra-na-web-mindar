import asyncio, base64, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pg = await b.new_page()
        msgs = []; pg.on("console", lambda m: msgs.append(m.text)); pg.on("pageerror", lambda e: msgs.append("ERRO " + str(e)))
        await pg.goto("http://127.0.0.1:8790/construir/compilar.html"); await pg.wait_for_function("window.pronto === true", timeout=60000)
        r = await pg.evaluate("compilar('../exemplos/alvo/cartaz.png')")
        open(sys.argv[1], "wb").write(base64.b64decode(r["b64"]))
        print("progresso", r["progresso"], "bytes", r["bytes"], "| consola:", [m for m in msgs if 'ERRO' in m or 'rror' in m][:3])
        await b.close()
asyncio.run(main())
