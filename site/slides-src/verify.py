import json, sys, pathlib
from playwright.sync_api import sync_playwright
R = json.load(open('results.json'))
shots = pathlib.Path('shots'); shots.mkdir(exist_ok=True)
JS = r'''() => {
 const s = document.querySelector('.slide.active'); const probs = [];
 const foot = s.querySelector('.foot'); const fr = foot ? foot.getBoundingClientRect() : {top: 712};
 for (const el of s.querySelectorAll('*')) {
   if (foot && foot.contains(el)) continue;
   const r = el.getBoundingClientRect(); if (!r.width) continue;
   if (r.right > 1280 - 20 || r.bottom > fr.top - 6 || r.left < 20) probs.push(el.tagName + '.' + el.className.baseVal + el.className + ' r=' + Math.round(r.right) + ' b=' + Math.round(r.bottom));
   if ((el.tagName === 'PRE') && (el.scrollWidth > el.clientWidth + 1)) probs.push('PRE hscroll ' + el.scrollWidth + '>' + el.clientWidth);
 }
 return probs.slice(0, 4);
}'''
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1280, 'height': 720})
    allp = 0
    for r in R:
        url = 'file:///workspace/russell-essays/docs/slides/' + pathlib.Path(r['path']).parent.name + '/index.html'
        pg.goto(url + '#1'); pg.wait_for_selector('html.fitted'); pg.wait_for_timeout(200)
        fonts = pg.evaluate('''() => [document.fonts.check('30px "EB Garamond"'), document.fonts.check('20px "IBM Plex Mono"')]''')
        name = pathlib.Path(r['path']).parent.name
        print(name, 'fonts', fonts)
        for n in range(1, r['slides'] + 1):
            pg.evaluate(f'deck.show({n-1})'); pg.wait_for_timeout(60)
            pr = pg.evaluate(JS)
            if pr: allp += 1; print('  slide', n, pr)
            if '--shots' in sys.argv: pg.screenshot(path=str(shots / f'{name}-{n:02d}.png'))
    print('slides with problems:', allp)
    b.close()
