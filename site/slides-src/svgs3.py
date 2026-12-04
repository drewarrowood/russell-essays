"""Diagrams for lecture 7, Equals for Equals."""
from svgs1 import *

def box(x,y,w,h,col,fill=PANEL,rx=12,sw=2.5):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>'

def arrow(x1,y1,x2,y2,i,col=MUT,m='ah',sw=2.5,dash=''):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}"{d} marker-end="url(#{m}-{i})"/>'

def title_l7():
    b=''
    b+=T(170,70,'2 / 3 = 0',34,GOLD,cls='m')
    b+=T(170,104,'in ℕ, by rfl',18,MUT,style='italic')
    # 3-4-5 triangle
    s=40; ox,oy=80,320
    A=(ox+3*s*1.5,oy); C=(ox,oy-4*s*1.0)
    b+=f'<polygon points="{ox},{oy} {A[0]},{A[1]} {C[0]},{C[1]}" fill="rgba(127,196,180,.10)" stroke="{TEAL}" stroke-width="2.5"/>'
    b+=f'<path d="M{ox+18},{oy} L{ox+18},{oy-18} L{ox},{oy-18}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    b+=T((ox+A[0])/2,oy+28,'3',20,INK,cls='m')+T(ox-18,(oy+C[1])/2+6,'4',20,INK,cls='m')
    b+=T((A[0]+C[0])/2+18,(A[1]+C[1])/2-6,'5',20,GOLD,cls='m')
    return f'<svg viewBox="0 0 340 350" xmlns="http://www.w3.org/2000/svg">{b}</svg>'

def elab_pipeline():
    i='ep'; b=''
    stages=[(20,'You type','2 / 3',DIM),(240,'Parser','syntax tree',MUT),(460,'Elaborator','fills in the gaps',GOLD),(680,'Explicit term','@HDiv.hDiv Nat Nat Nat …',BLUE),(900,'Kernel','checks the term',TEAL)]
    for x,h,d,c in stages:
        b+=box(x,40,180,110,c)
        b+=T(x+90,84,h,23,INK,weight=600)+T(x+90,118,d,15 if len(d)>18 else 19,MUT,cls='m' if x in (20,680) else '',style='' if x in (20,680) else 'italic')
    for x in (200,420,640,860):
        b+=arrow(x+2,95,x+36,95,i)
    # what the elaborator does
    b+=f'<path d="M550,152 L550,186" stroke="{GOLD}" stroke-width="2.5" marker-end="url(#ahg-{i})"/>'
    b+=box(40,192,1020,230,GOLD,fill='#1b222c',sw=1.5)
    rows=[('numerals','2  ↦  OfNat.ofNat ?α 2','a request, not a number',GOLD),
          ('instances  [ ]','HDiv ?α ?β ?γ  ↦  instHDiv Nat.instDiv','found by the typeclass search; #synth shows it',BLUE),
          ('implicits  { }','@List.length ?α  ↦  @List.length Nat','solved by unification; @ shows them',TEAL),
          ('coercions  ↑','n + x  ↦  Nat.cast n + x','inserted where a type must rise',ROSE),
          ('defaults','?α still unknown  ↦  ℕ','why 2 / 3 = 0 with no annotation',VIO)]
    for k,(a,c2,d,col) in enumerate(rows):
        y=232+k*40
        b+=T(70,y,a,19,col,'start',weight=600)+T(250,y,c2,18,INK,'start',cls='m')+T(1035,y,d,17,MUT,'end',style='italic')
    b+=T(550,450,'set_option pp.all true prints the right-hand column in full.',19,MUT,style='italic')
    return svg(1100,462,b,i)

def rewrite_motive():
    i='rm'; b=''
    # left: the good rewrite
    b+=T(270,34,'A rewrite that works',22,TEAL,weight=600)
    b+=box(30,52,480,62,LINE); b+=T(270,92,'goal:  a = c      h₁ : a = b',20,INK,cls='m')
    b+=arrow(270,116,270,146,i)
    b+=box(30,150,480,62,GOLD,fill='rgba(214,178,110,.10)'); b+=T(270,178,'motive:  fun _a => _a = c',20,GOLD,cls='m')
    b+=T(270,202,'every a replaced by a variable',15,MUT,style='italic')
    b+=arrow(270,214,270,244,i)
    b+=box(30,248,480,62,LINE); b+=T(270,276,'congrArg motive h₁',19,INK,cls='m'); b+=T(270,300,': (a = c) = (b = c)',18,MUT,cls='m')
    b+=arrow(270,312,270,342,i)
    b+=box(30,346,480,80,TEAL); b+=T(270,378,'Eq.mpr  _  (proof of b = c)',19,INK,cls='m'); b+=T(270,408,': a = c        new goal:  b = c',18,TEAL,cls='m')
    # right: the bad rewrite
    b+=T(820,34,'A rewrite that is refused',22,ROSE,weight=600)
    b+=box(580,52,490,62,LINE); b+=T(825,92,'goal:  ↑v < n     v : Fin n',20,INK,cls='m')
    b+=arrow(825,116,825,146,i)
    b+=box(580,150,490,62,LINE); b+=T(825,178,'really:  @Fin.val n v < n',20,INK,cls='m'); b+=T(825,202,'pp.all shows the hidden n',15,MUT,style='italic')
    b+=arrow(825,214,825,244,i,ROSE,'ahr')
    b+=box(580,248,490,62,ROSE,fill='rgba(227,154,134,.10)'); b+=T(825,286,'fun _a => @Fin.val _a v < _a',20,ROSE,cls='m')
    b+=box(580,346,490,80,ROSE); b+=T(825,378,'v : Fin n,  but Fin _a is needed',19,INK,cls='m'); b+=T(825,408,'“motive is not type correct”',19,ROSE,style='italic')
    return svg(1100,440,b,i)

def calc_chain():
    i='cc'; b=''
    xs=[110,390,670,950]; labels=['a','b','c','10']
    rels=[('=','h₁'),('≤','h₂'),('<','h₃')]
    for k,x in enumerate(xs):
        b+=f'<circle cx="{x}" cy="120" r="40" fill="{PANEL}" stroke="{INK}" stroke-width="2"/>'+T(x,131,labels[k],30,INK,cls='m')
    for k,(r,h) in enumerate(rels):
        x1,x2=xs[k]+44,xs[k+1]-46
        b+=arrow(x1,120,x2,120,i)
        b+=T((x1+x2)/2,104,r,30,GOLD,cls='m')+T((x1+x2)/2,154,h,19,MUT,cls='m')
    # junctions
    j=[(390,'instTransEq','= then ≤ gives ≤'),(670,'Nat.instTransLeLt','≤ then < gives <')]
    for x,n,d in j:
        b+=arrow(x,168,x,218,i,BLUE,'ah',2,'5 5')
        b+=box(x-130,222,260,76,BLUE); b+=T(x,254,n,19,BLUE,cls='m')+T(x,282,d,17,MUT,style='italic')
    b+=f'<path d="M110,330 Q530,410 950,330" fill="none" stroke="{TEAL}" stroke-width="3" marker-end="url(#aht-{i})"/>'
    b+=T(530,400,'a < 10',26,TEAL,cls='m',weight=600)
    b+=T(1000,254,'≠ then ≠ ?',19,ROSE,cls='m')+T(1000,282,'no instance: refused',17,ROSE,style='italic')
    return svg(1100,430,b,i)

def right_triangle():
    i='rt'; b=''
    s=58; ox,oy=140,350
    A=(ox+3*s,oy); C=(ox,oy-4*s)
    for gx in range(4):
        b+=f'<line x1="{ox+gx*s}" y1="{oy}" x2="{ox+gx*s}" y2="{oy-4*s}" stroke="{LINE}" stroke-width="1"/>'
    for gy in range(5):
        b+=f'<line x1="{ox}" y1="{oy-gy*s}" x2="{ox+3*s}" y2="{oy-gy*s}" stroke="{LINE}" stroke-width="1"/>'
    b+=f'<polygon points="{ox},{oy} {A[0]},{A[1]} {C[0]},{C[1]}" fill="rgba(127,196,180,.12)" stroke="{TEAL}" stroke-width="3"/>'
    b+=f'<path d="M{ox+22},{oy} L{ox+22},{oy-22} L{ox},{oy-22}" fill="none" stroke="{INK}" stroke-width="2"/>'
    b+=T(ox-20,oy+62,'B = !₂[0, 0]',17,MUT,'start',cls='m')
    b+=T(A[0]-40,oy+62,'A = !₂[3, 0]',17,MUT,'start',cls='m')
    b+=T(C[0]-20,C[1]-14,'C = !₂[0, 4]',17,MUT,'start',cls='m')
    b+=T((ox+A[0])/2,oy+30,'3',22,INK,cls='m')+T(ox-26,(oy+C[1])/2+8,'4',22,INK,cls='m')
    b+=T((A[0]+C[0])/2+24,(A[1]+C[1])/2-14,'5',24,GOLD,cls='m',weight=600)
    b+=T(ox+30,oy-30,'π / 2',15,INK,'start',cls='m')
    # three readings
    rows=[('Numerals','(3 : ℕ) ^ 2 + 4 ^ 2 = 5 ^ 2','by decide in ℕ; by norm_num in ℝ',GOLD),
          ('Vectors','⟪x, y⟫_ℝ = 0 → ‖x + y‖ ^ 2 = ‖x‖ ^ 2 + ‖y‖ ^ 2','calc: rw [norm_add_sq_real], rw [h], ring',BLUE),
          ('Geometry','dist A C * dist A C = … ↔ ∠ A B C = π / 2','EuclideanSpace ℝ (Fin 2), PiLp.innerProductSpace',TEAL)]
    for k,(h,st,how,c) in enumerate(rows):
        y=40+k*135
        b+=box(450,y,630,112,c)
        b+=T(474,y+34,h,22,c,'start',weight=600)
        b+=T(474,y+68,st,17,INK,'start',cls='m')
        b+=T(474,y+96,how,16,MUT,'start',style='italic')
    return svg(1100,450,b,i)
