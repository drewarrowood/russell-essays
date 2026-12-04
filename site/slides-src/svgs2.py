"""Diagrams for lectures 5-7."""
from svgs1 import *
import math

# ---------------- Lecture 5 ----------------
def trust_stack():
    i='ts'
    layers=[('Independent checkers replay the exported proof','“They are the point.”',TEAL),
            ('native_decide (optional): trusts the compiler','an added axiom: compiled code computes what the kernel would',ROSE),
            ('The kernel’s implementation','a program; this summer the community found real kernel bugs',GOLD),
            ('Three axioms: propext · Quot.sound · Classical.choice','Classical.em is a theorem, from choice (Diaconescu)',BLUE),
            ('The rules of the type theory','what the kernel checks every derivation against',MUT)]
    b=''
    for k,(h,d,c) in enumerate(layers):
        y=20+k*86; w=760-k*0; x=20
        b+=f'<rect x="{x}" y="{y}" width="{w}" height="74" rx="10" fill="{PANEL}" stroke="{c}" stroke-width="2"/>'
        b+=T(x+24,y+32,h,22,INK,'start',weight=600)+T(x+24,y+60,d,18,MUT,'start',style='italic')
    b+=f'<rect x="820" y="20" width="260" height="418" rx="12" fill="#1b222c" stroke="{LINE}"/>'
    b+=T(950,70,'#print axioms',24,GOLD,cls='m')
    for k,s in enumerate(['tells you exactly','which axioms a','theorem depends on.','','A list of premises','is not a justification','of them.']):
        b+=T(950,120+k*34,s,21,INK if k<3 else MUT,style='' if k<3 else 'italic')
    b+=f'<line x1="790" y1="420" x2="790" y2="40" stroke="{GOLD}" stroke-width="2" marker-end="url(#ahg-{i})"/>'
    return svg(1100,450,b,i)

def where_judgement_lives():
    i='wj'
    b=''
    boxes=[(20,'Intention','in a human being',DIM),(300,'Formal statement','definitions, read by people',GOLD),(580,'Proof','tactic script / term',BLUE),(860,'Kernel','accepts or rejects',TEAL)]
    for x,h,d,c in boxes:
        b+=f'<rect x="{x}" y="70" width="220" height="130" rx="14" fill="{PANEL}" stroke="{c}" stroke-width="2.5"/>'
        b+=T(x+110,122,h,25,INK,weight=600)+T(x+110,158,d,18,MUT,style='italic')
    for x in (240,520,800):
        b+=f'<line x1="{x+2}" y1="135" x2="{x+56}" y2="135" stroke="{MUT}" stroke-width="2.5" marker-end="url(#ah-{i})"/>'
    # braces
    b+=f'<path d="M30,230 Q30,250 50,250 L490,250 Q510,250 510,270" fill="none" stroke="{ROSE}" stroke-width="2.5"/>'
    b+=f'<path d="M590,230 Q590,250 610,250 L1050,250 Q1070,250 1070,270" fill="none" stroke="{TEAL}" stroke-width="2.5"/>'
    b+=T(270,305,'Checked by people reading definitions:',21,ROSE,weight=600)+T(270,334,'“the same kind of check a referee does”',20,MUT,style='italic')
    b+=T(830,305,'Checked by the machine:',21,TEAL,weight=600)+T(830,334,'the proof proves the statement',20,MUT,style='italic')
    b+=T(550,400,'The machine has moved the place where judgement is needed, from the proof to the statement,',21,INK)
    b+=T(550,430,'and made it much smaller. It has not abolished it.',21,INK)
    return svg(1100,450,b,i)

def godel_ladder():
    i='gl'
    b=''
    rungs=['Lean','Lean + “Lean is consistent”','… + “that is consistent”','… and so on without end']
    for k,s in enumerate(rungs):
        y=390-k*86; x=120+k*120
        b+=f'<rect x="{x}" y="{y}" width="360" height="66" rx="10" fill="{PANEL}" stroke="{GOLD if k==0 else LINE}" stroke-width="2"/>'
        b+=T(x+180,y+41,s,22,INK,weight=600 if k==0 else 400)
        if k<3: b+=f'<line x1="{x+180}" y1="{y-2}" x2="{x+290}" y2="{y-18}" stroke="{MUT}" stroke-width="2.5" marker-end="url(#ah-{i})"/>'
        b+=T(x+380,y+40,'its own unprovable statement' if k<3 else '',18,ROSE,'start',style='italic')
    b+=T(40,36,'Gödel, 1931',26,GOLD,'start',weight=600)
    b+=T(40,66,'If Lean’s logic is consistent, it cannot prove its own consistency.',20,INK,'start')
    b+=T(40,94,'Consistency strength: near ZFC with countably many inaccessible cardinals (Carneiro).',18,MUT,'start',style='italic')
    return svg(1100,460,b,i)

def title_l5():
    b=f'<rect x="60" y="40" width="220" height="210" rx="14" fill="none" stroke="{TEAL}" stroke-width="2.5"/>'+T(170,170,'✓',90,TEAL)
    b+=f'<circle cx="170" cy="300" r="5" fill="{GOLD}"/><circle cx="150" cy="300" r="5" fill="{GOLD}"/><circle cx="190" cy="300" r="5" fill="{GOLD}"/>'
    b+=T(170,345,'checked is not understood',17,MUT,style='italic')
    return f'<svg viewBox="0 0 340 360" xmlns="http://www.w3.org/2000/svg">{b}</svg>'

# ---------------- Lecture 6 ----------------
def search_tree():
    i='st'
    b=f'<rect x="10" y="10" width="560" height="440" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
    b+=f'<rect x="590" y="10" width="500" height="440" rx="14" fill="{PANEL}" stroke="{GOLD}"/>'
    b+=T(290,46,'A machine enumerates within a space',22,TEAL,weight=600)
    b+=T(290,72,'someone has defined',22,TEAL,weight=600)
    # tree: root at (290,110), 5 children, each 4 grandchildren
    root=(290,110)
    b+=f'<circle cx="{root[0]}" cy="{root[1]}" r="11" fill="{INK}"/>'
    best=[2,1]
    for c in range(5):
        cx=90+c*100; cy=200
        hot = c==best[0]
        b+=f'<line x1="290" y1="121" x2="{cx}" y2="{cy-9}" stroke="{TEAL if hot else LINE}" stroke-width="{3 if hot else 1.6}"/>'
        b+=f'<circle cx="{cx}" cy="{cy}" r="8" fill="{TEAL if hot else MUT}"/>'
        for g in range(4):
            gx=cx-33+g*22; gy=290
            h2 = hot and g==best[1]
            b+=f'<line x1="{cx}" y1="{cy+8}" x2="{gx}" y2="{gy-6}" stroke="{TEAL if h2 else LINE}" stroke-width="{3 if h2 else 1.2}"/>'
            b+=f'<circle cx="{gx}" cy="{gy}" r="5" fill="{TEAL if h2 else DIM}"/>'
            if h2:
                b+=f'<line x1="{gx}" y1="{gy+5}" x2="{gx}" y2="{gy+50}" stroke="{TEAL}" stroke-width="3" stroke-dasharray="4 5"/>'
                b+=T(gx,gy+76,'no goals',18,TEAL,cls='m')
    b+=T(290,405,'≈ 20 moves per state, 10 steps: 20¹⁰,',19,INK)
    b+=T(290,430,'roughly ten trillion paths if the search is blind',19,MUT,style='italic')
    b+=T(840,46,'A person changes the space',22,GOLD,weight=600)
    b+=f'<circle cx="760" cy="130" r="11" fill="{INK}"/>'
    for c in range(3):
        cx=680+c*80
        b+=f'<line x1="760" y1="141" x2="{cx}" y2="212" stroke="{LINE}" stroke-width="1.6"/><circle cx="{cx}" cy="220" r="8" fill="{MUT}"/>'
    b+=f'<rect x="900" y="170" width="160" height="56" rx="10" fill="rgba(214,178,110,.15)" stroke="{GOLD}" stroke-width="2.5"/>'+T(980,206,'n! + 1',24,GOLD,cls='m')
    b+=f'<path d="M771,128 C850,100 930,120 975,166" fill="none" stroke="{GOLD}" stroke-width="2.5" stroke-dasharray="7 6" marker-end="url(#ahg-{i})"/>'
    for k,s in enumerate(['invent an auxiliary object (n! + 1)','generalise the statement (generalizing q)','choose the shape: induct at all','read a failed attempt as information']):
        b+=T(615,300+k*36,'· '+s,19,INK,'start')
    return svg(1100,460,b,i)

def toolbox():
    i='tbx'
    tools=[('Decision procedures','decide · norm_num · omega','no search at all',TEAL),
           ('Rewriting','simp','very few choices, a fixed direction',BLUE),
           ('Library lookup','exact?','lemmas others have already proved',BLUE),
           ('Best-first search','aesop','priorities and backtracking',VIO),
           ('Learned guesses','AlphaProof · DeepSeek-Prover-V2','statistical judgement, learned from people',ROSE),
           ('A person','induction · n! + 1 · generalizing','changes the space',GOLD)]
    b=''
    for k,(h,t,d,c) in enumerate(tools):
        y=14+k*72
        b+=f'<rect x="120" y="{y}" width="960" height="62" rx="10" fill="{PANEL}" stroke="{c}" stroke-width="2"/>'
        b+=T(145,y+39,h,23,INK,'start',weight=600)+T(470,y+39,t,19,c,'start',cls='m')+T(1060,y+39,d,18,MUT,'end',style='italic')
    b+=f'<line x1="60" y1="20" x2="60" y2="440" stroke="{GOLD}" stroke-width="3" marker-end="url(#ahg-{i})"/>'
    b+=f'<text x="40" y="230" font-size="19" fill="{MUT}" text-anchor="middle" transform="rotate(-90 40 230)" font-style="italic">more search, less known in advance</text>'
    return svg(1100,455,b,i)

def odd_squares():
    i='os'
    cols=[GOLD,TEAL,BLUE,ROSE]
    b=''
    s=46
    for n in range(1,5):
        ox=40+(n-1)*(n)*s/2+ (n-1)*60
        ox=[40,150,320,550][n-1]; oy=360
        for r in range(n):
            for c in range(n):
                layer=max(r,c)
                b+=f'<rect x="{ox+c*s}" y="{oy-(r+1)*s}" width="{s-6}" height="{s-6}" rx="6" fill="{cols[layer]}" opacity=".8"/>'
        terms=' + '.join(str(2*k+1) for k in range(n))
        b+=T(ox+n*s/2-3,oy+36,terms,20,INK,cls='m')+T(ox+n*s/2-3,oy+64,f'= {n*n}',20,GOLD,cls='m')
    b+=f'<rect x="790" y="120" width="300" height="240" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
    b+=T(940,170,'sum for n + 1',22,INK)+T(940,200,'= sum for n + (2n + 1)',22,INK)
    b+=T(940,250,'n² + 2n + 1 = (n + 1)²',22,GOLD,cls='m')
    b+=T(940,310,'“The choice of induction',19,MUT,style='italic')+T(940,336,'was the whole discovery.”',19,MUT,style='italic')
    return svg(1100,440,b,i)

def title_l6():
    b=f'<circle cx="170" cy="50" r="9" fill="{INK}"/>'
    for c in range(4):
        x=60+c*73
        b+=f'<line x1="170" y1="59" x2="{x}" y2="140" stroke="{LINE if c!=1 else TEAL}" stroke-width="2"/><circle cx="{x}" cy="146" r="7" fill="{MUT if c!=1 else TEAL}"/>'
        for g in range(3):
            gx=x-20+g*20
            b+=f'<line x1="{x}" y1="152" x2="{gx}" y2="220" stroke="{LINE}" stroke-width="1.3"/><circle cx="{gx}" cy="224" r="4" fill="{DIM}"/>'
    b+=f'<rect x="200" y="250" width="120" height="44" rx="8" fill="rgba(214,178,110,.15)" stroke="{GOLD}" stroke-width="2"/>'+T(260,279,'n! + 1',19,GOLD,cls='m')
    b+=T(170,335,'looking is not checking',17,MUT,style='italic')
    return f'<svg viewBox="0 0 340 350" xmlns="http://www.w3.org/2000/svg">{b}</svg>'

# ---------------- Lecture 7 ----------------
def universes():
    i='un'
    b=''
    lv=[('Prop','Sort 0',ROSE),('Type','Sort 1',BLUE),('Type 1','Sort 2',BLUE),('Type 2','Sort 3',BLUE)]
    for k,(a,s,c) in enumerate(lv):
        y=380-k*100
        b+=f'<rect x="60" y="{y}" width="250" height="64" rx="10" fill="{PANEL}" stroke="{c}" stroke-width="2.5"/>'
        b+=T(150,y+41,a,26,INK,weight=600,cls='m')+T(250,y+40,s,17,MUT,cls='m')
        if k<3:
            b+=f'<line x1="185" y1="{y-2}" x2="185" y2="{y-34}" stroke="{MUT}" stroke-width="2.5" marker-end="url(#ah-{i})"/>'
            b+=T(200,y-12,':',22,GOLD,'start',cls='m')
    b+=T(185,70,'⋮',30,MUT)
    b+=f'<path d="M312,400 C380,400 380,440 312,432" fill="none" stroke="{ROSE}" stroke-width="2.5" marker-end="url(#ahr-{i})"/>'
    b+=T(400,412,'∀ p : Prop, p → p  :  Prop',21,INK,'start',cls='m')
    b+=T(400,440,'impredicative: quantifying over propositions stays a proposition',18,ROSE,'start',style='italic')
    b+=f'<path d="M312,300 C380,300 380,220 314,216" fill="none" stroke="{BLUE}" stroke-width="2.5" marker-end="url(#ah-{i})"/>'
    b+=T(400,256,'(α : Type) → α → α  :  Type 1',21,INK,'start',cls='m')
    b+=T(400,284,'predicative: quantifying over types lands one level up',18,BLUE,'start',style='italic')
    b+=f'<rect x="400" y="40" width="680" height="150" rx="12" fill="#1b222c" stroke="{LINE}"/>'
    b+=T(425,78,'Not cumulative: a Type is not automatically a Type 1.',20,INK,'start')
    b+=T(425,108,'The remedy is an explicit lift, ULift.',20,MUT,'start',style='italic')
    b+=T(425,146,'Type : Type is not an axiom, because it is inconsistent',20,INK,'start')
    b+=T(425,174,'(Girard, against Martin-Löf’s 1971 theory).',20,MUT,'start',style='italic')
    return svg(1100,460,b,i)

def nat_rec():
    i='nr'
    b=''
    xs=[110,330,550,770]
    for k,x in enumerate(xs):
        b+=f'<circle cx="{x}" cy="250" r="36" fill="{PANEL}" stroke="{TEAL}" stroke-width="2.5"/>'+T(x,259,str(k) if k<3 else 't',26,INK,cls='m')
        b+=f'<rect x="{x-80}" y="80" width="160" height="56" rx="10" fill="rgba(214,178,110,.12)" stroke="{GOLD}" stroke-width="2"/>'+T(x,116,f'motive {k if k<3 else "t"}',21,GOLD,cls='m')
        b+=f'<line x1="{x}" y1="212" x2="{x}" y2="140" stroke="{GOLD}" stroke-width="2" stroke-dasharray="5 5" marker-end="url(#ahg-{i})"/>'
        if k<3:
            nx=xs[k+1]
            b+=f'<line x1="{x+38}" y1="250" x2="{nx-40}" y2="250" stroke="{MUT}" stroke-width="2.5" marker-end="url(#ah-{i})"/>'
            b+=T((x+nx)/2,238,'succ',18,MUT,cls='m') if k<2 else T((x+nx)/2,238,'⋯',22,MUT)
            if k<2: b+=f'<path d="M{x+80},100 C{x+110},60 {nx-110},60 {nx-82},100" fill="none" stroke="{GOLD}" stroke-width="2" marker-end="url(#ahg-{i})"/>'
    b+=T(220,52,'step: motive n → motive (n + 1)',19,GOLD,cls='m')
    b+=T(110,320,'zero case',19,TEAL,style='italic')
    b+=f'<rect x="900" y="70" width="190" height="230" rx="12" fill="#1b222c" stroke="{LINE}"/>'
    b+=T(995,108,'Example',20,GOLD,weight=600)
    for k,s in enumerate(['0 ↦ 0','1 ↦ 2','2 ↦ 4','3 ↦ 6']): b+=T(995,150+k*34,s,21,INK,cls='m')
    b+=T(995,288,'(adds two each step)',16,MUT,style='italic')
    b+=f'<rect x="20" y="350" width="520" height="95" rx="12" fill="{PANEL}" stroke="{ROSE}"/>'
    b+=T(280,388,'motive returns a proposition',21,ROSE,weight=600)+T(280,420,'→ the induction principle',20,INK)
    b+=f'<rect x="570" y="350" width="520" height="95" rx="12" fill="{PANEL}" stroke="{BLUE}"/>'
    b+=T(830,388,'motive returns a type of data',21,BLUE,weight=600)+T(830,420,'→ definition by recursion',20,INK)
    return svg(1100,460,b,i)

def large_elim():
    i='le'
    b=''
    b+=f'<rect x="40" y="60" width="200" height="60" rx="10" fill="{PANEL}" stroke="{TEAL}"/>'+T(140,98,'Or.inl _',22,INK,cls='m')
    b+=f'<rect x="40" y="240" width="200" height="60" rx="10" fill="{PANEL}" stroke="{TEAL}"/>'+T(140,278,'Or.inr _',22,INK,cls='m')
    b+=f'<ellipse cx="460" cy="180" rx="120" ry="60" fill="rgba(227,154,134,.12)" stroke="{ROSE}" stroke-width="2.5"/>'+T(460,175,'one proof of',19,MUT,style='italic')+T(460,203,'a ∨ b',24,INK,cls='m')
    b+=f'<line x1="242" y1="95" x2="345" y2="160" stroke="{MUT}" stroke-width="2.5" marker-end="url(#ah-{i})"/><line x1="242" y1="265" x2="345" y2="200" stroke="{MUT}" stroke-width="2.5" marker-end="url(#ah-{i})"/>'
    b+=T(290,180,'proof irrelevance',17,ROSE,style='italic')
    b+=f'<rect x="780" y="60" width="150" height="60" rx="10" fill="{PANEL}" stroke="{BLUE}"/>'+T(855,98,'true',22,INK,cls='m')
    b+=f'<rect x="780" y="240" width="150" height="60" rx="10" fill="{PANEL}" stroke="{BLUE}"/>'+T(855,278,'false',22,INK,cls='m')
    b+=f'<line x1="582" y1="165" x2="775" y2="95" stroke="{ROSE}" stroke-width="2.5" stroke-dasharray="7 6"/><line x1="582" y1="195" x2="775" y2="265" stroke="{ROSE}" stroke-width="2.5" stroke-dasharray="7 6"/>'
    b+=T(690,190,'✗',44,ROSE,weight=600)
    b+=T(1010,185,'then true',21,ROSE,style='italic')+T(1010,212,'= false',21,ROSE,style='italic')
    b+=f'<rect x="40" y="340" width="500" height="100" rx="12" fill="{PANEL}" stroke="{TEAL}"/>'
    b+=T(290,378,'may eliminate into data:',20,TEAL,weight=600)+T(290,414,'Eq · And · False · Acc',22,INK,cls='m')
    b+=f'<rect x="560" y="340" width="520" height="100" rx="12" fill="{PANEL}" stroke="#7a4a44"/>'
    b+=T(820,378,'only into Prop:',20,ROSE,weight=600)+T(820,414,'Or (two constructors) · Exists',22,INK,cls='m')
    return svg(1100,460,b,i)

def curry_howard():
    i='ch'
    rows=[('proposition','type'),('proof','term'),('implication  p → q','function type'),('∀ n, P n','Pi type  (n : ℕ) → P n'),('simplifying a proof','evaluating a program'),('proof by induction','a term built from Nat.rec')]
    b=T(300,42,'Logic',26,GOLD,weight=600)+T(800,42,'Lean',26,TEAL,weight=600)
    for k,(a,c) in enumerate(rows):
        y=66+k*62
        b+=f'<rect x="80" y="{y}" width="440" height="50" rx="8" fill="{PANEL}" stroke="{LINE}"/>'+T(300,y+33,a,21,INK)
        b+=f'<rect x="580" y="{y}" width="440" height="50" rx="8" fill="{PANEL}" stroke="{LINE}"/>'+T(800,y+33,c,21,INK,cls='m' if k in (3,5) else '')
        b+=T(550,y+34,'↔',24,GOLD)
    b+=T(550,450,'“In Lean this is not an analogy.”',20,MUT,style='italic')
    return svg(1100,465,b,i)

def timeline():
    i='tl'
    ev=[('1903','Russell:','doctrine of types','Principles, App. B'),('1908','Russell:','ramified theory,','reducibility'),
        ('1925–26','Ramsey, Chwistek:','drop the','ramification'),('1935','Kleene–Rosser:','Church’s λ-logic','inconsistent'),
        ('1940','Church:','simple theory','of types'),('1950','Henkin:','general models,','completeness'),
        ('1958','Gödel: system T,','a recursor at','every type'),
        ('1969 / 80','Howard:','formulae-as-types',''),('1971 / 72','Martin-Löf;','Girard’s paradox;','then predicative'),
        ('1985–88','Coquand–Huet:','Calculus of','Constructions'),('1988–90','Coquand–Paulin:','inductive types','(CIC)'),
        ('2013–14','de Moura:','Lean begun;','0.1 in 2014'),('2017','Mathlib begins','on Lean 3',''),('2021 / 23','Lean 4 public;','4.0.0 release','')]
    b=''
    for row in range(2):
        ym=70+row*215
        items=ev[row*7:(row+1)*7]
        b+=f'<line x1="20" y1="{ym}" x2="1080" y2="{ym}" stroke="{GOLD}" stroke-width="3"/>'
        for k,(d,t0,t1,t2) in enumerate(items):
            x=95+k*152
            c = GOLD if (row==0 and k<2) else (TEAL if row==0 else (BLUE if k>=5 else TEAL))
            b+=f'<circle cx="{x}" cy="{ym}" r="8" fill="{c}"/>'
            b+=T(x,ym-18,d,21,c,weight=600)
            b+=T(x,ym+36,t0,17,INK,weight=600)+T(x,ym+60,t1,17,INK)+T(x,ym+84,t2,17,MUT,style='italic')
    b+=T(550,465,'“Nobody got it right at the first attempt, and that includes me.”',18,MUT,style='italic')
    return svg(1100,480,b,i)

def title_l7():
    b=''
    for k,(a,c) in enumerate([('Prop',ROSE),('Type',BLUE),('Type 1',BLUE),('Type 2',BLUE)]):
        y=270-k*70
        b+=f'<rect x="90" y="{y}" width="160" height="48" rx="8" fill="none" stroke="{c}" stroke-width="2.2"/>'+T(170,y+32,a,21,INK,cls='m')
    b+=T(170,330,'Prop : Type : Type 1 : …',17,MUT,cls='m')
    return f'<svg viewBox="0 0 340 350" xmlns="http://www.w3.org/2000/svg">{b}</svg>'
