"""Core: markdown code-block extraction, Lean highlighter, slide renderers."""
import re, html, os, pathlib

ART = pathlib.Path('/workspace/russell-likeness/articles')
OUT = pathlib.Path('/workspace/russell-essays-slides')
SERIES = 'Logic and Lean · eight lectures'

def blocks(md_name):
    """Return list of lean blocks: dict(lang, code, line, out) where out is an
    immediately following ```text block (Lean's printed output), if any.
    Also returns standalone text blocks under key 'texts' by order."""
    lines = (ART / md_name).read_text().split('\n')
    raw = []
    k = 0
    while k < len(lines):
        m = re.match(r'^```([\w-]*)\s*$', lines[k])
        if m and m.group(1):
            lang = m.group(1); start = k; body = []
            k += 1
            while not lines[k].startswith('```'):
                body.append(lines[k]); k += 1
            raw.append(dict(lang=lang, code='\n'.join(body), line=start + 1, end=k + 1))
        k += 1
    lean, texts = [], []
    for j, b in enumerate(raw):
        if b['lang'] in ('lean', 'lean-fails'):
            b['out'] = None
            lean.append(b)
        elif b['lang'] == 'text':
            prev = raw[j - 1] if j else None
            # attach output only if directly after a lean block (blank lines only between)
            if prev and prev['lang'] in ('lean', 'lean-fails'):
                gap = lines[prev['end']:b['line'] - 1]
                if all(not g.strip() for g in gap):
                    prev['out'] = b['code']; continue
            texts.append(b)
    return lean, texts

# ---------------- Lean highlighter ----------------
KW = set('''theorem lemma def example inductive structure class instance where match with fun by have show from
let in at namespace end open universe mutual termination_by decreasing_by extends calc if then else do return
set obtain using generalizing noncomputable private protected abbrev deriving nomatch'''.split())
TAC = set('''intro intros exact apply rfl simp simpa omega decide norm_num cases rcases rintro induction constructor left right
by_cases by_contra refine rw ring nlinarith aesop subst trivial contradiction assumption linarith exact? apply? simp_all
native_decide unfold'''.split())
SORT = {'Prop', 'Type', 'Sort'}
TOK = re.compile(r'''(?P<com>--[^\n]*|/-.*?-/)
 |(?P<str>"(?:[^"\\]|\\.)*")
 |(?P<cmd>\#[a-z]+)
 |(?P<ctor>(?<![\w.])\.[A-Za-z_][\w']*)
 |(?P<id>[A-Za-z_\u03b1-\u03c9\u0391-\u03a9\u2115\u2124\u211d][\w'.!?\u2080-\u2089\u03b1-\u03c9]*)
 |(?P<num>\b\d+\b)
 |(?P<sym>:=|=>|<;>|[→←↔∀∃λ∧∨¬⟨⟩⊢∣∑∈⊆∩≠≤≥×·⋯|])
 |(?P<ws>\s+)
 |(?P<other>.)''', re.S | re.X)

def hl(code):
    out = []
    for m in TOK.finditer(code):
        kind = m.lastgroup; t = m.group(); e = html.escape(t, quote=False)
        if kind == 'com': out.append(f'<span class="tk-com">{e}</span>')
        elif kind == 'str': out.append(f'<span class="tk-str">{e}</span>')
        elif kind == 'cmd': out.append(f'<span class="tk-attr">{e}</span>')
        elif kind == 'ctor': out.append(f'<span class="tk-ctor">{e}</span>')
        elif kind == 'num': out.append(f'<span class="tk-num">{e}</span>')
        elif kind == 'sym': out.append(f'<span class="tk-sym">{e}</span>')
        elif kind == 'id':
            # exact? / apply? : keep the ? with the tactic
            if t == 'sorry': out.append(f'<span class="tk-err">{e}</span>')
            elif t in KW: out.append(f'<span class="tk-kw">{e}</span>')
            elif t in TAC: out.append(f'<span class="tk-tac">{e}</span>')
            elif t in SORT: out.append(f'<span class="tk-sort">{e}</span>')
            elif t in ('ℕ', 'ℤ', 'ℝ') or (t[0].isupper() and t[0].isascii()): out.append(f'<span class="tk-ty">{e}</span>')
            else: out.append(e)
        else: out.append(e)
    return ''.join(out)

def inline(s):
    """caption markup: `code` -> <code>, **b** -> <b>, *i* -> <i>. Input is plain text."""
    s = html.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![\w*])\*([^*]+)\*(?!\w)', r'<i>\1</i>', s)
    return s

def split_code(code, maxl=16):
    ls = code.split('\n')
    if len(ls) <= maxl: return [code]
    chunks, cur = [], []
    paras, p = [], []
    for l in ls:
        if not l.strip():
            if p: paras.append(p); p = []
            paras.append([l])  # keep blank line as its own para
        else: p.append(l)
    if p: paras.append(p)
    for para in paras:
        if cur and len(cur) + len(para) > maxl:
            chunks.append(cur); cur = []
        while len(para) > maxl:
            chunks.append(para[:maxl]); para = para[maxl:]
        cur += para
    if cur: chunks.append(cur)
    # strip leading/trailing blank lines in chunks
    res = []
    for c in chunks:
        while c and not c[0].strip(): c = c[1:]
        while c and not c[-1].strip(): c = c[:-1]
        if c: res.append('\n'.join(c))
    return res

def font_for(lines_list, avail_h, avail_w=1040, maxf=30, minf=14):
    n = sum(len(x.split('\n')) for x in lines_list)
    w = max(len(l) for x in lines_list for l in x.split('\n'))
    f = min(maxf, avail_w / (max(w, 1) * 0.602), avail_h / (n * 1.38))
    return max(minf, int(f * 10) / 10)

def errors_from(code):
    """quoted error comment lines in a lean-fails block"""
    ls = code.split('\n'); res = []; on = False
    for l in ls:
        s = l.strip()
        if s.startswith('-- error'): on = True
        if on and s.startswith('--'): res.append(re.sub(r'^--\s?', '', s))
        elif on: on = False
    return '\n'.join(res)

# ---------------- slide renderers ----------------
class Deck:
    def __init__(self, num, slug, title, subtitle, by, src, title_svg=''):
        self.num, self.slug, self.title, self.subtitle, self.by, self.src = num, slug, title, subtitle, by, src
        self.title_svg = title_svg
        self.slides = []  # (kind, html)
        self.lean, self.texts = blocks(src)
        self.used = set(); self.ncode = 0; self.diagrams = []
    def add(self, kind, body, cls=''):
        self.slides.append((kind, body, cls))
    # ---
    def claims(self, heading, items, kicker='', tight=False):
        lis = ''.join(f'<li>{inline(x)}</li>' for x in items)
        k = f'<div class="kicker">{inline(kicker)}</div>' if kicker else ''
        self.add('claims', f'{k}<h2>{inline(heading)}</h2><ul class="claims{" tight" if tight else ""}">{lis}</ul>')
    def quote(self, heading, paras, kicker='', small=False):
        ps = ''.join(f'<p>{inline(p)}</p>' for p in paras)
        k = f'<div class="kicker">{inline(kicker)}</div>' if kicker else ''
        self.add('quote', f'{k}<h2>{inline(heading)}</h2><div class="quote{" small" if small else ""}">{ps}</div>')
    def closing(self, heading, paras, small=False):
        ps = ''.join(f'<p>{inline(p)}</p>' for p in paras)
        self.add('closing', f'<div class="kicker">In closing</div><h2>{inline(heading)}</h2><div class="quote{" small" if small else ""}">{ps}</div>', 'closing')
    def diagram(self, heading, svg, caption, name, kicker='Illustration'):
        self.diagrams.append(name)
        self.add('diagram', f'<div class="kicker">{inline(kicker)}</div><h2>{inline(heading)}</h2><div class="caption">{inline(caption)}</div><div class="diagram">{svg}</div>')
    def photo(self, img, alt, heading, paras, credit_html, kicker=''):
        ps = ''.join(f'<p style="margin:0 0 16px">{inline(p)}</p>' for p in paras)
        k = f'<div class="kicker">{inline(kicker)}</div>' if kicker else ''
        self.add('photo', f'<div class="photo"><img src="../assets/img/{img}" alt="{html.escape(alt)}"><div class="pt">{k}<h2>{inline(heading)}</h2><div class="quote small" style="margin-top:24px">{ps}</div><div class="credit">{credit_html}</div></div></div>', 'photo-slide')
    def text_block(self, idx, heading, caption):
        t = self.texts[idx]['code']
        f = font_for([t], 420)
        self.add('code', f'<div class="kicker">Lean prints</div><h2>{inline(heading)}</h2><div class="caption">{inline(caption)}</div><div class="outwrap"><span class="tag">Output</span><pre class="out" style="font-size:{f}px">{hl(t)}</pre></div>')
    def code(self, idx, heading, caption, err=None, err_label=None, err_note=None, maxl=16, strip_err=False, split_out=False):
        b = self.lean[idx]; self.used.add(idx)
        fails = b['lang'] == 'lean-fails'
        src = b['code']
        if fails and strip_err:
            ls = src.split('\n'); k = next((j for j, l in enumerate(ls) if l.strip().startswith('-- error')), len(ls))
            src = '\n'.join(ls[:k]).rstrip()
        parts = split_code(src, maxl)
        e = err if err is not None else (errors_from(b['code']) if fails else None)
        for pi, part in enumerate(parts):
            last = pi == len(parts) - 1
            h = heading + (f' ({pi+1}/{len(parts)})' if len(parts) > 1 else '')
            panels = [part]
            out = b['out'] if (last and not split_out) else None
            avail = 452 - (60 if (e and last) else 0)
            if out: panels.append(out); avail -= 40
            f = font_for(panels, avail)
            tag = 'Lean · fails' if fails else 'Lean'
            body = f'<div class="kicker">{"Lean rejects this" if fails else "Lean code"}</div><h2>{inline(h)}</h2><div class="caption">{inline(caption)}</div>'
            body += f'<div class="codewrap{" fails" if fails else ""}"><span class="tag">{tag}</span><pre class="lean" style="font-size:{f}px">{hl(part)}</pre></div>'
            if out:
                body += f'<div class="outwrap"><span class="tag">Lean prints</span><pre class="out" style="font-size:{f}px">{hl(out)}</pre></div>'
            if e and last:
                lab = err_label or 'Error, as quoted in the lecture'
                note = f'<div class="note">{inline(err_note)}</div>' if err_note else ''
                body += f'<div class="errwrap"><span class="tag">{inline(lab)}</span><pre style="font-size:{min(f,21)}px">{html.escape(e)}</pre>{note}</div>'
            self.add('code', body)
            self.ncode += 1
        if split_out and b['out']:
            t = b['out']; f = font_for([t], 440, maxf=26, minf=13)
            self.add('code', f'<div class="kicker">Lean prints</div><h2>{inline(heading)}: the output</h2><div class="caption">What Lean printed for the snippet on the previous slide.</div><div class="outwrap"><span class="tag">Lean prints</span><pre class="out" style="font-size:{f}px">{hl(t)}</pre></div>')
    def write(self):
        assert self.used == set(range(len(self.lean))), (self.slug, sorted(set(range(len(self.lean))) - self.used))
        n = len(self.slides) + 1
        out = []
        ttl = f'''<section class="slide title active" data-n="1"><div class="tl"><div class="series">{SERIES} · Lecture {self.num}</div>
<h1>{inline(self.title)}</h1><div class="sub">{inline(self.subtitle)}</div><div class="ornament"></div><div class="by">{inline(self.by)}</div></div>
<div class="tr">{self.title_svg}</div></section>'''
        out.append(ttl)
        for k, (kind, body, cls) in enumerate(self.slides, start=2):
            out.append(f'<section class="slide k-{kind} {cls}" data-n="{k}">{body}<div class="foot"><span class="rule"></span><span>Lecture {self.num} · {inline(self.title)}</span><span>{k} / {n}</span></div></section>')
        doc = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(self.title)} · Lecture {self.num} · Bertrand Russell on Logic and Lean</title>
<link rel="stylesheet" href="../assets/deck.css"></head>
<body><div class="stage">
{chr(10).join(out)}
</div>
<script src="../assets/deck.js"></script></body></html>
'''
        d = OUT / f'{self.num:02d}-{self.slug}'; d.mkdir(parents=True, exist_ok=True)
        (d / 'index.html').write_text(doc)
        return dict(path=str(d / 'index.html'), slides=n, code=self.ncode, diagrams=self.diagrams)
