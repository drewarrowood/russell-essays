"""Diagrams for lectures 1-4. Inline SVG, palette matches deck.css."""
INK='#efe6d2'; MUT='#a7aebb'; DIM='#6f7888'; GOLD='#d6b26e'; TEAL='#7fc4b4'; ROSE='#e39a86'; BLUE='#97b6e6'; LINE='#3a4454'; PANEL='#141921'; GREEN='#b7d48c'; VIO='#c8a6e8'

def defs(i, col=MUT):
    return f'''<defs><marker id="ah-{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker>
<marker id="ahg-{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{GOLD}"/></marker>
<marker id="ahr-{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{ROSE}"/></marker>
<marker id="aht-{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{TEAL}"/></marker></defs>'''

def svg(w, h, body, i):
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" role="img">{defs(i)}{body}</svg>'

def T(x, y, s, size=22, col=INK, anchor='middle', weight=400, style='', cls=''):
    c = f' class="{cls}"' if cls else ''
    st = f' font-style="{style}"' if style else ''
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-weight="{weight}"{st}{c}>{s}</text>'

# ---------------- Lecture 1 ----------------
def square_of_opposition():
    i='sq'
    x0,y0,x1,y1=250,70,850,370
    b=''
    # edges
    b+=f'<line x1="{x0+40}" y1="{y0}" x2="{x1-40}" y2="{y0}" stroke="{BLUE}" stroke-width="3"/>'
    b+=f'<line x1="{x0+40}" y1="{y1}" x2="{x1-40}" y2="{y1}" stroke="{TEAL}" stroke-width="3"/>'
    b+=f'<line x1="{x0+30}" y1="{y0+25}" x2="{x1-30}" y2="{y1-25}" stroke="{GOLD}" stroke-width="3"/>'
    b+=f'<line x1="{x1-30}" y1="{y0+25}" x2="{x0+30}" y2="{y1-25}" stroke="{GOLD}" stroke-width="3"/>'
    b+=f'<line x1="{x0}" y1="{y0+32}" x2="{x0}" y2="{y1-34}" stroke="{ROSE}" stroke-width="4" marker-end="url(#ahr-{i})"/>'
    b+=f'<line x1="{x1}" y1="{y0+32}" x2="{x1}" y2="{y1-34}" stroke="{ROSE}" stroke-width="4" marker-end="url(#ahr-{i})"/>'
    # corners
    for (x,y,L,s) in [(x0,y0,'A','Every S is P'),(x1,y0,'E','No S is P'),(x0,y1,'I','Some S is P'),(x1,y1,'O','Some S is not P')]:
        b+=f'<circle cx="{x}" cy="{y}" r="30" fill="{PANEL}" stroke="{INK}" stroke-width="2"/>'+T(x,y+11,L,32,INK,weight=600)
        dx = -50 if x==x0 else 50
        b+=T(x+dx,y+8,s,24,INK,'end' if x==x0 else 'start',style='italic')
    b+=T(550,y0-16,'contraries: not both true',22,BLUE)
    b+=T(550,y1+40,'subcontraries: not both false',22,TEAL)
    b+=f'<rect x="470" y="{y0+100}" width="160" height="64" rx="8" fill="#1c222c"/>'
    b+=T(550,y0+128,'contradictories',22,GOLD)
    b+=T(550,y0+154,'exactly one is true',20,MUT,style='italic')
    b+=T(x0-22,220,'subalternation',21,ROSE,'end')
    b+=T(x1+22,220,'subalternation',21,ROSE,'start')
    b+=T(550,y1+76,'Subalternation, A ⇒ I and E ⇒ O, is “where the trouble lives”.',20,MUT,style='italic')
    return svg(1100,460,b,i)

def barbara_sets():
    i='bar'
    b=''
    b+=f'<ellipse cx="330" cy="225" rx="290" ry="200" fill="rgba(151,182,230,.10)" stroke="{BLUE}" stroke-width="3"/>'
    b+=f'<ellipse cx="300" cy="245" rx="190" ry="135" fill="rgba(127,196,180,.12)" stroke="{TEAL}" stroke-width="3"/>'
    b+=f'<ellipse cx="275" cy="262" rx="95" ry="68" fill="rgba(214,178,110,.18)" stroke="{GOLD}" stroke-width="3"/>'
    b+=T(330,62,'P',34,BLUE,weight=600)+T(300,140,'M',34,TEAL,weight=600)+T(275,272,'S',34,GOLD,weight=600)
    b+=f'<circle cx="300" cy="300" r="7" fill="{INK}"/>'+T(318,306,'x',22,INK,'start',style='italic')
    tx=700
    b+=T(tx,110,'Every M is P',30,INK,'start')+T(tx,160,'Every S is M',30,INK,'start')
    b+=f'<line x1="{tx}" y1="180" x2="{tx+300}" y2="180" stroke="{MUT}" stroke-width="2"/>'
    b+=T(tx,222,'∴ Every S is P',30,GOLD,'start',weight=600)
    b+=T(tx,290,'In Lean the proof is a function:',22,MUT,'start',style='italic')
    b+=T(tx,328,'x is S  →  x is M  →  x is P',23,TEAL,'start',cls='m')
    b+=T(tx,380,'“nothing but function composition”',22,MUT,'start',style='italic')
    return svg(1100,450,b,i)

def darapti_countermodel():
    i='dar'
    b=''
    b+=f'<rect x="20" y="20" width="510" height="410" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
    b+=f'<rect x="570" y="20" width="510" height="410" rx="14" fill="{PANEL}" stroke="#7a4a44"/>'
    b+=T(275,60,'Aristotle: every term stands for something',22,GOLD)
    b+=f'<circle cx="215" cy="210" r="95" fill="rgba(151,182,230,.10)" stroke="{BLUE}" stroke-width="3"/>'
    b+=f'<circle cx="335" cy="210" r="95" fill="rgba(127,196,180,.10)" stroke="{TEAL}" stroke-width="3"/>'
    b+=f'<circle cx="275" cy="225" r="34" fill="rgba(214,178,110,.25)" stroke="{GOLD}" stroke-width="3"/>'
    b+=T(160,135,'P',28,BLUE,weight=600)+T(392,135,'S',28,TEAL,weight=600)+T(275,195,'M',24,GOLD,weight=600)
    b+=f'<circle cx="275" cy="236" r="6" fill="{INK}"/>'
    b+=T(275,345,'Take a witness for M: it is P and it is S,',21,INK)+T(275,375,'so some S is P. Darapti proves.',21,INK)
    b+=T(825,60,'The modern reading: M may be empty',22,ROSE)
    b+=f'<circle cx="725" cy="165" r="72" fill="rgba(151,182,230,.10)" stroke="{BLUE}" stroke-width="3"/>'
    b+=f'<circle cx="925" cy="165" r="72" fill="rgba(127,196,180,.10)" stroke="{TEAL}" stroke-width="3"/>'
    b+=T(725,173,'round',22,BLUE,weight=600)+T(925,173,'square',22,TEAL,weight=600)
    b+=f'<circle cx="825" cy="282" r="30" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="6 6"/>'+T(825,289,'M = ∅',19,GOLD)
    b+=T(825,346,'Every round square is round  ✓',20,INK)
    b+=T(825,374,'Every round square is square  ✓',20,INK)
    b+=T(825,408,'∴ something square is round  ✗',20,ROSE,weight=600)
    return svg(1100,450,b,i)

def two_barbaras():
    i='tb'
    b=''
    b+=f'<rect x="20" y="20" width="510" height="400" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
    b+=f'<rect x="570" y="20" width="510" height="400" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
    b+=T(275,62,'“Socrates is a man, and therefore mortal”',22,INK,style='italic')
    b+=f'<ellipse cx="275" cy="230" rx="200" ry="130" fill="rgba(151,182,230,.08)" stroke="{BLUE}" stroke-width="3"/>'
    b+=f'<ellipse cx="260" cy="245" rx="110" ry="72" fill="rgba(127,196,180,.12)" stroke="{TEAL}" stroke-width="3"/>'
    b+=f'<circle cx="250" cy="255" r="8" fill="{GOLD}"/>'+T(250,290,'Socrates',20,GOLD)
    b+=T(275,122,'mortal',22,BLUE)+T(260,200,'man',22,TEAL)
    b+=T(275,395,'membership: a property applied to an individual',20,MUT,style='italic')
    b+=T(825,62,'“Greeks are men, and therefore mortal”',22,INK,style='italic')
    b+=f'<ellipse cx="825" cy="230" rx="200" ry="130" fill="rgba(151,182,230,.08)" stroke="{BLUE}" stroke-width="3"/>'
    b+=f'<ellipse cx="810" cy="245" rx="125" ry="82" fill="rgba(127,196,180,.12)" stroke="{TEAL}" stroke-width="3"/>'
    b+=f'<ellipse cx="800" cy="260" rx="58" ry="38" fill="rgba(214,178,110,.2)" stroke="{GOLD}" stroke-width="3"/>'
    b+=T(825,122,'mortal',22,BLUE)+T(810,190,'men',22,TEAL)+T(800,268,'Greeks',20,GOLD)
    b+=T(825,395,'inclusion: one class contained in another',20,MUT,style='italic')
    return svg(1100,440,b,i)

def title_l1():
    b=f'<ellipse cx="170" cy="170" rx="150" ry="120" fill="none" stroke="{BLUE}" stroke-width="2.5"/><ellipse cx="160" cy="182" rx="95" ry="76" fill="none" stroke="{TEAL}" stroke-width="2.5"/><ellipse cx="152" cy="192" rx="44" ry="34" fill="rgba(214,178,110,.2)" stroke="{GOLD}" stroke-width="2.5"/>'
    b+=T(170,330,'Every S is M · every M is P',18,MUT,style='italic')
    return f'<svg viewBox="0 0 340 350" xmlns="http://www.w3.org/2000/svg">{b}</svg>'

# ---------------- Lecture 2 ----------------
def bool_vs_prop():
    i='bp'
    b=''
    b+=f'<rect x="20" y="30" width="420" height="390" rx="14" fill="{PANEL}" stroke="{BLUE}" stroke-width="2"/>'
    b+=T(230,72,'Bool : Type',30,BLUE,weight=600,cls='m')
    b+=f'<circle cx="160" cy="150" r="40" fill="rgba(151,182,230,.15)" stroke="{BLUE}" stroke-width="2"/>'+T(160,158,'true',22,INK,cls='m')
    b+=f'<circle cx="300" cy="150" r="40" fill="rgba(151,182,230,.15)" stroke="{BLUE}" stroke-width="2"/>'+T(300,158,'false',22,INK,cls='m')
    for k,s in enumerate(['a type of data: stored, compared, returned','a function may examine it','excluded middle: a theorem, by cases','an answer']):
        b+=T(40,240+k*40,'· '+s,21,INK,'start')
    b+=f'<rect x="660" y="30" width="420" height="390" rx="14" fill="{PANEL}" stroke="{ROSE}" stroke-width="2"/>'
    b+=T(870,72,'Prop  (the bottom universe)',28,ROSE,weight=600)
    b+=f'<ellipse cx="870" cy="150" rx="185" ry="44" fill="rgba(227,154,134,.10)" stroke="{ROSE}" stroke-width="2"/>'+T(870,157,'p, q, ¬p, p ∨ q, …',19,INK,cls='m')
    for k,s in enumerate(['impredicative','proof irrelevance: proofs say that, not how','excluded middle: Classical.em, from choice','a mere assertion']):
        b+=T(680,240+k*40,'· '+s,21,INK,'start')
    b+=f'<path d="M655,150 C600,110 500,110 445,150" fill="none" stroke="{GOLD}" stroke-width="3" marker-end="url(#ahg-{i})"/>'
    b+=T(550,100,'decide',24,GOLD,weight=600,cls='m')+T(550,128,'decidable p only',18,MUT,style='italic')
    b+=f'<path d="M655,330 C600,370 500,370 445,330" fill="none" stroke="{ROSE}" stroke-width="2.5" stroke-dasharray="7 6"/>'
    b+=T(550,345,'✗',30,ROSE,weight=600)+T(550,395,'no computing a Bool',18,MUT,style='italic')+T(550,415,'from a proof of p ∨ q',18,MUT,style='italic')
    return svg(1100,440,b,i)

def case_tree():
    i='ct'
    b=''
    root=(550,40)
    b+=f'<rect x="330" y="14" width="440" height="48" rx="10" fill="{PANEL}" stroke="{GOLD}"/>'+T(550,46,'(!(a &amp;&amp; b)) = (!a || !b)',22,INK,cls='m')
    mids=[(300,'a = false'),(800,'a = true')]
    for x,l in mids:
        b+=f'<line x1="550" y1="62" x2="{x}" y2="118" stroke="{MUT}" stroke-width="2"/>'
        b+=f'<rect x="{x-90}" y="118" width="180" height="40" rx="8" fill="{PANEL}" stroke="{TEAL}"/>'+T(x,145,'cases a: '+l.split()[2],19,TEAL,cls='m')
    leaves=[(170,'false','false','!false','true || true'),(430,'false','true','!false','true || false'),(670,'true','false','!false','false || true'),(930,'true','true','!true','false || false')]
    for x,a,bb,l,r in leaves:
        px=300 if a=='false' else 800
        b+=f'<line x1="{px}" y1="158" x2="{x}" y2="215" stroke="{MUT}" stroke-width="2"/>'
        val='false' if (a=='true' and bb=='true') else 'true'
        b+=f'<rect x="{x-115}" y="215" width="230" height="170" rx="10" fill="{PANEL}" stroke="{LINE}"/>'
        b+=T(x,245,f'b = {bb}',19,TEAL,cls='m')
        b+=T(x,285,l,19,INK,cls='m')+T(x,310,'=',19,MUT)+T(x,335,r,19,INK,cls='m')
        b+=T(x,370,f'both: {val}   rfl ✓',19,GOLD,cls='m')
    b+=T(550,425,'cases a &lt;;&gt; cases b &lt;;&gt; rfl : four goals, each closed by computation',20,MUT,style='italic')
    return svg(1100,440,b,i)

def frege_lean():
    i='fr'
    b=''
    rows=[('1879','Frege, Begriffsschrift','judgement stroke + content stroke: the vertical stroke asserts'),
          ('','Principia (Whitehead and Russell)','we kept the sign ⊢ and lost the doctrine of the True and the False'),
          ('Lean','the kernel accepts  theorem t : p := proof','a judgement that p is proved: not itself an element of any type')]
    for k,(d,a,c) in enumerate(rows):
        y=50+k*130
        b+=f'<rect x="20" y="{y}" width="1060" height="105" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
        b+=T(80,y+62,d,26,GOLD,weight=600)
        # glyph
        gx=170
        if k==0:
            b+=f'<line x1="{gx}" y1="{y+30}" x2="{gx}" y2="{y+75}" stroke="{INK}" stroke-width="4"/><line x1="{gx}" y1="{y+52}" x2="{gx+70}" y2="{y+52}" stroke="{INK}" stroke-width="4"/>'+T(gx+88,y+60,'A',26,INK,style='italic')
        elif k==1:
            b+=T(gx+40,y+66,'⊢ p',34,INK,cls='m')
        else:
            b+=T(gx+40,y+64,'✓',38,TEAL)
        b+=T(310,y+44,a,24,INK,'start',weight=600)
        b+=T(310,y+80,c,21,MUT,'start',style='italic')
    b+=T(550,440,'Calculation lives in Bool; assertion lives in the kernel’s acceptance of a proof.',21,GOLD)
    return svg(1100,455,b,i)

def title_l2():
    b=f'<circle cx="110" cy="150" r="62" fill="rgba(151,182,230,.12)" stroke="{BLUE}" stroke-width="2.5"/><circle cx="240" cy="150" r="62" fill="rgba(151,182,230,.12)" stroke="{BLUE}" stroke-width="2.5"/>'
    b+=T(110,158,'true',22,INK,cls='m')+T(240,158,'false',22,INK,cls='m')+T(175,270,'x · x = x',30,GOLD,style='italic')
    return f'<svg viewBox="0 0 350 320" xmlns="http://www.w3.org/2000/svg">{b}</svg>'

# ---------------- Lecture 3 ----------------
def deep_embedding():
    i='de'
    b=f'<rect x="20" y="20" width="1060" height="420" rx="18" fill="rgba(20,25,33,.7)" stroke="{GOLD}" stroke-width="2"/>'
    b+=T(50,62,'Lean’s own logic: dependent type theory, higher-order and far stronger',23,GOLD,'start',weight=600)
    b+=f'<rect x="60" y="95" width="640" height="300" rx="14" fill="{PANEL}" stroke="{TEAL}" stroke-width="2"/>'
    b+=T(80,130,'First-order logic as data (a deep embedding)',22,TEAL,'start',weight=600)
    chips=[('Lang',90,160),('Term',250,160),('Formula',410,160),('Model',90,250),('sat : … → Prop',250,250),('Proves : … → Prop',90,330)]
    for s,x,y in chips:
        w=150 if len(s)<9 else 250
        b+=f'<rect x="{x}" y="{y}" width="{w}" height="52" rx="8" fill="#1b222c" stroke="{LINE}"/>'+T(x+w/2,y+33,s,20,INK,cls='m')
    b+=T(470,360,'syntax · semantics · proof',19,MUT,style='italic')
    b+=f'<line x1="705" y1="245" x2="770" y2="245" stroke="{GOLD}" stroke-width="3" marker-start="url(#ahg-{i})"/>'
    for k,s in enumerate(['soundness','completeness (Henkin)','compactness, Löwenheim–Skolem',' … are theorems of Lean','about the datatype']):
        b+=T(790,200+k*34,s,21,INK if k<3 else MUT,'start',style='' if k<3 else 'italic')
    b+=T(550,428,'Only formulas that are data can be enumerated: the decisive argument for the deep embedding.',19,MUT,style='italic')
    return svg(1100,460,b,i)

def debruijn():
    i='db'
    b=f'<rect x="20" y="20" width="1060" height="140" rx="14" fill="{PANEL}" stroke="#7a4a44"/>'
    b+=T(50,58,'With names: substituting y for x must not capture',22,ROSE,'start',weight=600)
    b+=T(140,118,'∀y. x &lt; y',32,INK,cls='m')
    b+=f'<line x1="260" y1="108" x2="420" y2="108" stroke="{MUT}" stroke-width="2.5" marker-end="url(#ah-{i})"/>'+T(340,96,'[y / x]',20,MUT,cls='m')
    b+=T(540,118,'∀y. y &lt; y',32,INK,cls='m')+T(700,118,'✗  captured',24,ROSE,'start')
    b+=f'<rect x="20" y="185" width="1060" height="260" rx="14" fill="{PANEL}" stroke="{TEAL}"/>'
    b+=T(50,222,'With de Bruijn indices: a variable counts the binders outward',22,TEAL,'start',weight=600)
    code='.all (.eq (mulT eT (.var 0)) (.var 0))'
    b+=T(560,330,code,30,INK,cls='m')
    # arrows from var 0 positions back to .all  (approx char positions at 30px mono: 18.07px/char; text centred at 560)
    cw=18.07; x0=560-len(code)*cw/2
    allx=x0+2*cw
    for pos in [code.index('.var 0'), code.rindex('.var 0')]:
        vx=x0+(pos+4)*cw
        b+=f'<path d="M{vx},300 C{vx},250 {allx+20},250 {allx},300" fill="none" stroke="{GOLD}" stroke-width="2.5" marker-end="url(#ahg-{i})"/>'
    b+=T(560,390,'leftId: “for all x, e · x = x”.  var 0 under one all is the variable that quantifier binds.',20,MUT,style='italic')
    b+=T(560,422,'Free and bound variables are told apart by arithmetic.',20,MUT,style='italic')
    return svg(1100,460,b,i)

def henkin():
    i='hk'
    b=T(550,40,'Suppose Γ does not prove φ. Then Γ with “not φ” is consistent; build a model of it out of syntax.',21,MUT,style='italic')
    steps=[('1','Witnesses','a fresh constant for every existential formula'),('2','Lindenbaum','extend to a maximal consistent theory'),('3','Term model','closed terms, quotiented by provable equality'),('4','Truth lemma','induction on formulas')]
    for k,(n,h,d) in enumerate(steps):
        x=30+k*268
        hot = k==1
        b+=f'<rect x="{x}" y="70" width="240" height="200" rx="14" fill="{PANEL}" stroke="{ROSE if hot else TEAL}" stroke-width="{3 if hot else 2}"/>'
        b+=T(x+120,118,n,34,GOLD,weight=600)+T(x+120,158,h,25,INK,weight=600)
        words=d.split(); l1=' '.join(words[:len(words)//2+1]); l2=' '.join(words[len(words)//2+1:])
        b+=T(x+120,200,l1,18,MUT,style='italic')+T(x+120,224,l2,18,MUT,style='italic')
        if k<3: b+=f'<line x1="{x+242}" y1="170" x2="{x+266}" y2="170" stroke="{MUT}" stroke-width="2.5" marker-end="url(#ah-{i})"/>'
    b+=f'<path d="M418,272 L418,310" stroke="{ROSE}" stroke-width="2.5" marker-end="url(#ahr-{i})"/>'
    b+=f'<rect x="80" y="315" width="940" height="125" rx="12" fill="#2a1b1b" stroke="#7a4a44"/>'
    b+=T(110,350,'The obstacles sit in step 2.',22,ROSE,'start',weight=600)
    b+=T(110,382,'· The classical step: “the result is consistent” is not decidable, so the definition is noncomputable.',19,INK,'start')
    b+=T(110,410,'· Countable language: no choice needed. Uncountable: Zorn’s lemma or the ultrafilter lemma.',19,INK,'start')
    b+=T(110,434,'· Constructively, the theorem fails as stated.',19,INK,'start')
    return svg(1100,455,b,i)

def title_l3():
    b=f'<rect x="20" y="20" width="300" height="260" rx="14" fill="none" stroke="{GOLD}" stroke-width="2"/><rect x="70" y="80" width="200" height="150" rx="10" fill="none" stroke="{TEAL}" stroke-width="2"/>'
    b+=T(170,175,'∀ φ',46,INK,cls='m')+T(170,62,'Lean',20,GOLD)+T(170,318,'a small logic inside a large one',17,MUT,style='italic')
    return f'<svg viewBox="0 0 340 330" xmlns="http://www.w3.org/2000/svg">{b}</svg>'

# ---------------- Lecture 4 ----------------
def kripke_frame():
    i='kf'
    W={'w':(170,230),'v1':(470,110),'v2':(470,350),'u':(770,110)}
    b=''
    def edge(a,c,col=MUT):
        (x1,y1),(x2,y2)=W[a],W[c]
        import math
        d=math.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/d,(y2-y1)/d
        return f'<line x1="{x1+ux*48}" y1="{y1+uy*48}" x2="{x2-ux*50}" y2="{y2-uy*50}" stroke="{col}" stroke-width="3" marker-end="url(#ah-{i})"/>'
    b+=edge('w','v1')+edge('w','v2')+edge('v1','u')
    labels={'w':('w','¬p'),'v1':('v₁','p'),'v2':('v₂','p'),'u':('u','¬p')}
    for k,(x,y) in W.items():
        p = labels[k][1]=='p'
        b+=f'<circle cx="{x}" cy="{y}" r="46" fill="{"rgba(127,196,180,.18)" if p else PANEL}" stroke="{TEAL if p else LINE}" stroke-width="2.5"/>'
        b+=T(x,y-4,labels[k][0],26,INK,style='italic')+T(x,y+24,labels[k][1],20,TEAL if p else DIM,cls='m')
    b+=T(320,150,'R',22,MUT,style='italic')+T(320,320,'R',22,MUT,style='italic')+T(620,96,'R',22,MUT,style='italic')
    b+=f'<rect x="640" y="210" width="440" height="220" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
    b+=T(665,250,'At w:  □p is true',23,GOLD,'start',weight=600)
    b+=T(665,280,'p holds at every world w sees',19,MUT,'start',style='italic')
    b+=T(665,320,'At w:  ◇p is true, though p is false',21,INK,'start')
    b+=T(665,365,'At v₁:  □p is false',23,ROSE,'start',weight=600)
    b+=T(665,395,'v₁ sees u, where p fails',19,MUT,'start',style='italic')
    return svg(1100,450,b,i)

def correspondence():
    i='co'
    b=''
    items=[('T','□φ → φ','reflexive','what is necessary is true'),('4','□φ → □□φ','transitive','necessarily necessary'),('B','φ → □◇φ','symmetric','necessarily possible'),('5','◇φ → □◇φ','euclidean','possible ⇒ necessarily possible')]
    for k,(n,f,prop,read) in enumerate(items):
        x=20+k*270; cx=x+125
        b+=f'<rect x="{x}" y="20" width="250" height="420" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
        b+=T(cx,66,n,34,GOLD,weight=600)+T(cx,104,f,22,INK,cls='m')
        def node(px,py,l): return f'<circle cx="{px}" cy="{py}" r="18" fill="#1b222c" stroke="{TEAL}" stroke-width="2"/>'+T(px,py+6,l,17,INK,style='italic')
        def ar(x1,y1,x2,y2,dash=False,col=MUT): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2.5" {"stroke-dasharray='6 5'" if dash else ""} marker-end="url(#ah{"g" if dash else ""}-{i})"/>'
        g=''
        if n=='T':
            g+=node(cx,230,'w')+f'<path d="M{cx-12},214 C{cx-50},150 {cx+50},150 {cx+12},213" fill="none" stroke="{GOLD}" stroke-width="2.5" marker-end="url(#ahg-{i})"/>'
        elif n=='4':
            g+=node(cx-70,280,'a')+node(cx,170,'b')+node(cx+70,280,'c')
            g+=ar(cx-60,264,cx-11,186)+ar(cx+11,186,cx+60,264)+ar(cx-50,280,cx+48,280,True)
        elif n=='B':
            g+=node(cx-60,230,'a')+node(cx+60,230,'b')
            g+=f'<line x1="{cx-40}" y1="222" x2="{cx+40}" y2="222" stroke="{MUT}" stroke-width="2.5" marker-end="url(#ah-{i})"/>'
            g+=f'<line x1="{cx+40}" y1="240" x2="{cx-40}" y2="240" stroke="{GOLD}" stroke-width="2.5" stroke-dasharray="6 5" marker-end="url(#ahg-{i})"/>'
        else:
            g+=node(cx,170,'w')+node(cx-70,285,'u')+node(cx+70,285,'v')
            g+=ar(cx-10,186,cx-60,268)+ar(cx+10,186,cx+60,268)+ar(cx-50,285,cx+48,285,True)
        b+=g
        b+=T(cx,360,prop,24,TEAL,weight=600)+T(cx,395,read,17,MUT,style='italic')
    b+=T(550,470,'Dashed gold: the edge the frame condition demands.',19,MUT,style='italic')
    return svg(1100,480,b,i)

def filtration():
    i='fi'
    import random
    random.seed(4)
    cols=[TEAL,GOLD,BLUE,ROSE]
    b=f'<rect x="20" y="40" width="400" height="360" rx="16" fill="{PANEL}" stroke="{LINE}"/>'
    b+=T(220,30,'any model, perhaps infinite',21,MUT,style='italic')
    for k in range(46):
        x=random.randint(50,390); y=random.randint(70,370); c=cols[k%4]
        b+=f'<circle cx="{x}" cy="{y}" r="9" fill="{c}" opacity=".85"/>'
    b+=f'<line x1="440" y1="230" x2="670" y2="230" stroke="{GOLD}" stroke-width="3" marker-end="url(#ahg-{i})"/>'
    b+=T(555,160,'identify worlds',19,INK)+T(555,184,'that agree on every',19,INK)+T(555,208,'formula in Σ',19,INK)
    b+=T(555,262,'Σ: the subformulas',17,MUT,style='italic')+T(555,284,'of φ, n of them',17,MUT,style='italic')
    b+=f'<rect x="690" y="40" width="390" height="360" rx="16" fill="{PANEL}" stroke="{TEAL}"/>'
    b+=T(885,30,'at most 2ⁿ worlds',21,TEAL,weight=600)
    pos=[(785,130),(985,130),(785,300),(985,300)]
    for (x,y),c in zip(pos,cols):
        b+=f'<circle cx="{x}" cy="{y}" r="40" fill="{c}" opacity=".3" stroke="{c}" stroke-width="2.5"/>'
    b+=f'<line x1="827" y1="130" x2="941" y2="130" stroke="{MUT}" stroke-width="2.5" marker-end="url(#ah-{i})"/>'
    b+=f'<line x1="785" y1="172" x2="785" y2="256" stroke="{MUT}" stroke-width="2.5" marker-end="url(#ah-{i})"/>'
    b+=f'<line x1="815" y1="275" x2="955" y2="160" stroke="{MUT}" stroke-width="2.5" marker-end="url(#ah-{i})"/>'
    b+=T(550,440,'Finite model property → decidability: on a finite model forcing is computable, and a Bool can be computed in place of the Prop.',19,MUT,style='italic')
    return svg(1100,455,b,i)

def title_l4():
    b=f'<circle cx="80" cy="180" r="38" fill="none" stroke="{TEAL}" stroke-width="2.5"/><circle cx="250" cy="90" r="38" fill="rgba(127,196,180,.18)" stroke="{TEAL}" stroke-width="2.5"/><circle cx="250" cy="270" r="38" fill="rgba(127,196,180,.18)" stroke="{TEAL}" stroke-width="2.5"/>'
    b+=f'<line x1="114" y1="162" x2="214" y2="108" stroke="{MUT}" stroke-width="2.5"/><line x1="114" y1="198" x2="214" y2="252" stroke="{MUT}" stroke-width="2.5"/>'
    b+=T(80,190,'w',26,INK,style='italic')+T(170,340,'□φ: φ at every world w sees',16,MUT,style='italic')
    return f'<svg viewBox="0 0 330 360" xmlns="http://www.w3.org/2000/svg">{b}</svg>'
