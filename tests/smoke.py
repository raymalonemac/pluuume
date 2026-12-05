"""Test rapide (~15 s) : ouvre le jeu, se connecte au clavier à l'écran, lance chaque jeu,
répond à la 1re question, vérifie le menu, le sapin, les réglages et l'absence d'erreurs JS.
Usage : python3 tests/smoke.py [chemin/vers/index.html]"""
import asyncio, sys, os, time
from playwright.async_api import async_playwright
PAGE = 'file://' + os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'index.html'))
ANSWER = """(id)=>{                       // répond correctement à la question affichée
  const ok=document.querySelector('#play .ans[data-ok="1"]'); if(ok){ok.click();return 'choix';}
  if(document.querySelector('#play .letter')){const tg=document.querySelector('.target .big').textContent; document.querySelectorAll('#play .letter').forEach(b=>{if(b.textContent===tg)b.click()}); return 'lettres';}
  if(document.querySelector('#play .pad')){const n=String(R.used[R.used.length-1]); for(const d of n) document.querySelector(`.pad [data-d="${d}"]`).click(); return 'dictée';}
  if(document.querySelector('#play .part')){const t=document.querySelector('#play .qtitle .hl').textContent, ps=[...document.querySelectorAll('#play .part')], den={'la moitié':2,'le tiers':3,'le quart':4}[t]; ps.slice(0,ps.length/den).forEach(p=>p.dispatchEvent(new MouseEvent('click',{bubbles:true}))); return 'parts';}
  if(document.querySelector('#play .tile')){ for(let g=0; g<30 && !R.locked; g++){ const before=document.querySelectorAll('.slot.fill').length; for(const t of document.querySelectorAll('.tile:not(.used)')){ R.tries=0; t.click(); if(document.querySelectorAll('.slot.fill').length>before) break; } } return 'tuiles';}
  if(document.querySelector('#play canvas')){ answered(); return 'tracé'; }
  return 'rien';
}"""
async def main():
    t0 = time.time(); errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1024, 'height': 768})
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(PAGE); await pg.wait_for_timeout(300)
        for k in 'léa': await pg.click(f'.key[data-k="{k}"]', force=True)
        await pg.click('.key[data-k="OK"]', force=True); await pg.wait_for_timeout(300)
        assert await pg.evaluate("NAME") == 'Léa', 'connexion'
        ids = await pg.evaluate("Object.keys(GAMES)"); res = []
        for gid in ids:
            await pg.evaluate(f"startGame('{gid}')"); await pg.wait_for_timeout(120)
            how = await pg.evaluate(ANSWER, gid); await pg.wait_for_timeout(450)
            ok = await pg.evaluate("R && R.res.length === 1 && R.res[0] === true")
            res.append((gid, how, ok))
        await pg.evaluate("tree()"); await pg.wait_for_timeout(150)
        await pg.evaluate("$('#setBtn').click()"); await pg.wait_for_timeout(100)
        await pg.evaluate("S.random='1'; menu()"); rnd = await pg.evaluate("!!document.querySelector('.playbig')")
        await b.close()
    bad = [r for r in res if not r[2]]
    for r in res: print(('✅' if r[2] else '❌'), r[0], r[1])
    print('mode hasard', '✅' if rnd else '❌')
    js = [e for e in errs if 'net::' not in e]
    print('erreurs JS :', js or 'aucune', f'— {time.time() - t0:.1f}s')
    sys.exit(1 if bad or js or not rnd else 0)
asyncio.run(main())
