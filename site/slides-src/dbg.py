from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1280, 'height': 720})
    pg.goto('file:///workspace/russell-essays-slides/06-two-ways-to-look-for-a-proof/index.html#1'); pg.wait_for_selector('html.fitted')
    print(pg.evaluate('''()=>{const s=document.querySelectorAll('.slide')[20];s.classList.add('active');const pr=s.querySelector('pre');const f=s.querySelector('.foot');
    const r={fs:pr.style.fontSize, sw:pr.scrollWidth, cw:pr.clientWidth, foot:f.offsetTop, kids:[...s.children].map(c=>[c.className,c.offsetTop,c.offsetHeight])};
    pr.style.fontSize='19.1px'; r.sw2=pr.scrollWidth; r.cw2=pr.clientWidth; r.kids2=[...s.children].map(c=>[c.className,c.offsetTop,c.offsetHeight]); return r}'''))
    b.close()
