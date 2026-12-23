# By Bruno Mota - METAbio
"""Figura da Lista 0: a tela do applet, tirada do applet de verdade.

Uso:  python3 figs.py [endereco ou pasta]

Sem argumento, abre o applet publicado (ENDERECO).  Com uma pasta, que deve conter o index.html do applet (um clone
do repositorio w40n5k1/vetores-matrizes), serve a pasta por um servidor local e abre essa copia.

Precisa do Playwright para Python e do Chrome.  Grava figs/applet.png com a fileira dos tres paineis, no estado em
que o applet abre.  A janela (1360 x 800) e a escala (1,5) fixam o tamanho da figura: 1992 x 1023 pixels.
"""
import asyncio, pathlib, shutil, subprocess, sys
from playwright.async_api import async_playwright

ENDERECO = 'https://w40n5k1.github.io/vetores-matrizes/'
PORTA = 8791
JANELA = {'width': 1360, 'height': 800}
ESCALA = 1.5

async def fotografa(endereco):
    async with async_playwright() as p:
        chrome = shutil.which('google-chrome')
        navegador = await p.chromium.launch(executable_path=chrome, args=['--no-sandbox']) if chrome else await p.chromium.launch()
        pagina = await navegador.new_page(viewport=JANELA, device_scale_factor=ESCALA, color_scheme='light', locale='pt-BR')
        await pagina.goto(endereco)
        await pagina.wait_for_timeout(1500)
        pathlib.Path('figs').mkdir(exist_ok=True)
        await pagina.locator('.topo').screenshot(path='figs/applet.png')
        await navegador.close()

async def main():
    origem = sys.argv[1] if len(sys.argv) > 1 else ENDERECO
    if origem.startswith('http'):
        await fotografa(origem)
        return
    pasta = pathlib.Path(origem).resolve()
    if not (pasta / 'index.html').is_file():
        sys.exit(f'figs.py: nao ha index.html em {pasta}')
    servidor = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORTA), '--bind', '127.0.0.1'], cwd=pasta, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    await asyncio.sleep(0.8)
    try:
        await fotografa(f'http://127.0.0.1:{PORTA}/index.html')
    finally:
        servidor.terminate()

asyncio.run(main())
