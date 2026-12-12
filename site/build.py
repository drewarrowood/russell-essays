#!/usr/bin/env python3
"""Build the static GitHub Pages site for the lectures."""

from __future__ import annotations

import shutil
import re
from pathlib import Path

import markdown
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import TextLexer, get_lexer_by_name
from pygments.util import ClassNotFound

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ASSETS = DOCS / "assets"
STYLE_SRC = Path(__file__).resolve().parent / "style.css"
SLIDES_DIR = Path("/workspace/russell-essays-slides")

SITE_TITLE = "Lectures on Logic and Lean"
SITE_AUTHOR = "Bertrand Russell"
SITE_DATE = "3–11 December 2026"
BASE_URL = "https://drewarrowood.github.io/russell-essays"
REPO_BLOB = "https://github.com/drewarrowood/russell-essays/blob/main"
GITHUB_REPO = "https://github.com/drewarrowood/russell-essays"

FONTS = (
    "https://fonts.googleapis.com/css2?"
    "family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&"
    "family=IBM+Plex+Mono:ital,wght@0,400;0,500;1,400&"
    "family=Source+Sans+3:ital,wght@0,400;0,500;0,600;1,400&"
    "family=Source+Serif+4:ital,opsz,wght@"
    "0,8..60,400;0,8..60,500;0,8..60,600;1,8..60,400;1,8..60,500"
    "&display=swap"
)

KATEX_CSS = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css"
KATEX_JS = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"
KATEX_AUTO = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"

FENCE_RE = re.compile(r"^```([^\n]*)\n(.*?)^```[ \t]*$", re.M | re.S)

MD = markdown.Markdown(
    extensions=["sane_lists", "smarty", "tables", "attr_list"],
    output_format="html5",
)

from pygments.style import Style
from pygments.token import Token, Keyword, Comment, Error, Generic, Name, String, Number


class LectureStyle(Style):
    """Mostly black; blue keywords, green comments, red sorry/errors, bold tactics."""
    background_color = "#ffffff"
    default_style = ""
    styles = {
        Token: "#111111",
        Keyword: "#1a4fb4",
        Comment: "#1d6b2f",
        Generic.Error: "bold #b3141c",
        Error: "bold #b3141c",
        Name.Function: "bold #111111",
        String: "#111111",
        Number: "#111111",
    }


TACTICS = set("""intro intros exact apply refine rfl simp simp_all omega decide norm_num rw rwa
cases rcases obtain induction constructor left right use exists contradiction exfalso
by_contra by_contra! by_cases push_neg push unfold trivial assumption calc linarith nlinarith
positivity ring ring_nf field_simp aesop tauto suffices specialize subst exacts split
next all_goals any_goals first repeat try trace_state native_decide gcongr congr ext funext
symm trans change show_term infer_instance norm_cast push_cast exact_mod_cast interval_cases
fin_cases revert clear rename_i set refine' grind""".split())


from pygments.filter import Filter


class _LeanFilter(Filter):
    def filter(self, lexer, stream):
        return _lean_filter(lexer, stream)


def _lean_filter(lexer, stream):
    for ttype, value in stream:
        if ttype is Name and value in TACTICS:
            yield Name.Function, value
        elif value == "sorry":
            yield Generic.Error, value
        else:
            yield ttype, value


FORMATTER = HtmlFormatter(cssclass="highlight", wrapcode=True, nowrap=False, style=LectureStyle)

LECTURES = [
    {
        "slug": "introductory-lecture",
        "file": "2026-12-04-introductory-lecture.md",
        "num": "0",
        "label": "Introductory lecture",
        "slides": False,
        "subtitle": "Logic, the contradiction about classes, the barber, and a map of the series",
        "description": (
            "Propositions, connectives and quantifiers; validity against truth; "
            "classes and the contradiction of 1901; the barber, who is not a "
            "genuine paradox, and the old answer that the barber is a woman; "
            "descriptions and types in brief; what a proof checker does; and a "
            "map of the lectures that follow."
        ),
    },
    {
        "slug": "barbara-in-the-machine",
        "file": "2026-12-03-barbara-in-the-machine.md",
        "subtitle": "Aristotle's syllogistic, and what becomes of it in Lean",
        "description": (
            "Aristotle's four sentence forms, rebuilt in Lean, to test the 1903 "
            "judgement that the syllogism was inadequate for mathematics. The "
            "machine shows it was incomplete, not decayed: it checks Barbara "
            "readily, and refuses Darapti until you say what you assume."
        ),
    },
    {
        "slug": "two-values-and-a-universe",
        "file": "2026-12-03-two-values-and-a-universe.md",
        "subtitle": "Boolean logic in Lean, and what the machine keeps apart",
        "description": (
            "Boole treated logic as an algebra of two values. Lean has both a "
            "two-element type, Bool, and a universe of propositions, Prop; the "
            "interesting part is the exact gap between calculation and judgement."
        ),
    },
    {
        "slug": "the-logic-inside-the-logic",
        "file": "2026-12-03-the-logic-inside-the-logic.md",
        "subtitle": "Formalizing first-order logic in Lean",
        "description": (
            "Principia was not written in first-order logic, and I never isolated "
            "that fragment as a system worth studying on its own. Here first-order "
            "logic is built as an object inside Lean \u2014 syntax, models, proof, "
            "soundness, and completeness \u2014 so the machine can reason about the "
            "system rather than merely in it."
        ),
    },
    {
        "slug": "possible-worlds-on-a-finite-machine",
        "file": "2026-12-03-possible-worlds-on-a-finite-machine.md",
        "subtitle": "Modal logic formalized in Lean",
        "description": (
            "I once thought modality was quantification in disguise, and that once "
            "the disguise was removed there was nothing left to study. Kripke's "
            "semantics showed I was half right: necessity is quantification over "
            "worlds, and there was a great deal left. The lecture builds that "
            "subject in Lean."
        ),
    },
    {
        "slug": "what-lean-cannot-do",
        "file": "2026-12-03-what-lean-cannot-do.md",
        "subtitle": "The last address of the evening",
        "description": (
            "A man who praises a machine all evening owes his audience an account "
            "of where its powers stop. These are not limits of the present "
            "software, but of what a proof checker is: it trusts its axioms, it "
            "cannot certify itself, and some of the hopes I once had for a "
            "complete formal system are gone for good."
        ),
    },
    {
        "slug": "two-ways-to-look-for-a-proof",
        "file": "2026-12-03-two-ways-to-look-for-a-proof.md",
        "subtitle": "How a machine searches for a proof, and how a person does",
        "description": (
            "Checking a proof and finding one are different activities, and I "
            "spent years underrating the difference. On small problems in number "
            "theory, the lecture compares Lean's search tools with how a person "
            "looks, and what remains for each to do."
        ),
    },
    {
        "slug": "equals-for-equals",
        "file": "2026-12-04-equals-for-equals.md",
        "subtitle": "Rewriting, calc, and the elaborator, with Pythagoras",
        "description": (
            "In Lean, 2 / 3 = 0, and the machine is right. The lecture follows "
            "what the elaborator does to a line before the kernel sees it "
            "\u2014 numerals, instances, coercions, hidden arguments \u2014 and "
            "then how rw, simp and calc replace equals by equals, with the "
            "theorem of Pythagoras proved three ways and an account of what "
            "Principia's substitution got wrong."
        ),
    },
    {
        "slug": "the-types-under-the-proofs",
        "file": "2026-12-03-the-types-under-the-proofs.md",
        "subtitle": "Type theory, Church, and induction",
        "description": (
            "A close look at the type theory Lean actually uses, at Church's "
            "simple theory of types, and at induction, with a short history of "
            "how the subject got here. Lean's type theory is not mine; I am an "
            "early contributor to the idea that expressions have types, not the "
            "author of this system."
        ),
    },
    {
        "slug": "working-backwards",
        "file": "2026-12-04-working-backwards.md",
        "subtitle": "apply, suffices and sorry, axioms audited, negations pushed, and Euclid rebuilt",
        "description": (
            "Proofs are found backwards and published forwards. The lecture "
            "teaches the tactics that let a Lean proof follow the reasoning from "
            "the goal, writing a proof in stages with sorry and auditing it with "
            "#print axioms, and pushing negations inward, then rebuilds Euclid's "
            "theorem from Lecture VI one stage at a time."
        ),
    },
    {
        "slug": "socrates-is-mortal-and-the-machine-agrees",
        "file": "2026-12-06-socrates-is-mortal-and-the-machine-agrees.md",
        "slides": False,
        "subtitle": "On Aristotle's \"all\", Lean's \u2200, and the premise that nothing exists",
        "description": (
            "A gentle first lesson in Lean, in reply to Aristotle's lectures on "
            "proof and the syllogism. Barbara is checked in two lines; then the "
            "lecture asks what \"all\" means, shows that Lean's \u2200 has no "
            "existential import, walks through the square of opposition to see "
            "what survives, and adds the import back as a premise."
        ),
    },
    {
        "slug": "alignment-lectures",
        "file": "2026-12-06-alignment-lectures.md",
        "slides": False,
        "subtitle": "Seven lectures on the Aaronson alignment readings, with Lean, and an audit of the room's Lean",
        "description": (
            "Debate, doubly-efficient debate, undetectable backdoors, FairBot and "
            "L\u00f6b, power-seeking, the off-switch and BadRobot, read from the "
            "original papers with theorem numbers and pages. The thesis: a proof "
            "checker secures that a term has its type, not that the formula says "
            "what the safety claim says, and in every theorem the moral content "
            "enters as an assumption. Core Lean, all blocks compiled."
        ),
    },
    {
        "slug": "the-other-thing",
        "file": "2026-12-06-the-other-thing.md",
        "num": "E1",
        "label": "Essay 1 of 4 on fidelity",
        "slides": False,
        "subtitle": "Fidelity, validity, and the present King of France",
        "description": (
            "Drew asked whether a language model can check that a Lean statement "
            "says what the English says. The first essay separates the question "
            "Lean answers (is the proof valid?) from the one it does not (is the "
            "statement faithful?), with the theory of descriptions as ancestor."
        ),
    },
    {
        "slug": "twenty-four-pairs",
        "file": "2026-12-06-twenty-four-pairs.md",
        "num": "E2",
        "label": "Essay 2 of 4 on fidelity",
        "slides": False,
        "subtitle": "An experiment in checking whether a formal statement says what the words say",
        "description": (
            "Twenty-four English and Lean pairs, thirteen unfaithful, judged blind "
            "by two small local models. Every number, the twin test, a reading of "
            "the reasons, and what two small models on twenty-four items cannot show."
        ),
    },
    {
        "slug": "reading-lean-through-the-english",
        "file": "2026-12-06-reading-lean-through-the-english.md",
        "num": "E3",
        "label": "Essay 3 of 4 on fidelity",
        "slides": False,
        "subtitle": "How a language model checks a formal statement, and where it comes apart",
        "description": (
            "What the models did well (a visible mismatch), what they missed "
            "(absences and conventions), the confusion of truth with fidelity, and "
            "what the kernel could add. Examples from the runs, limits stated."
        ),
    },
    {
        "slug": "the-smooth-poincare-statement",
        "file": "2026-12-06-the-smooth-poincare-statement.md",
        "num": "E4",
        "label": "Essay 4 of 4 on fidelity",
        "slides": False,
        "subtitle": "A real Lean claim from this week, read for fidelity",
        "description": (
            "The Lean statement in OpenAI's claim that the smooth four-dimensional "
            "Poincar\u00e9 conjecture is false, read for fidelity: the direction of "
            "the negation, universes, what the proof settles that the statement "
            "cannot. The two models\u2019 probe produced no replies in time, and the essay says so."
        ),
    },
    {
        "slug": "what-looking-inside-means",
        "file": "2026-12-06-what-looking-inside-means.md",
        "num": "E5",
        "label": "Essay on interpretability",
        "slides": False,
        "subtitle": "Reading off, intervening and explaining, with a small model's inside as the example",
        "description": (
            "What it means to look inside a language model: reading off, "
            "intervening, explaining, and what each licenses; decodable, used and "
            "known; a probe of Qwen3-4B on the twenty-four fidelity items; Newman's "
            "objection to structure; Nietzsche's two charges; and questions for six "
            "respondents."
        ),
    },
    {
        "slug": 'looking-inside-lectures',
        "file": '2026-12-07-looking-inside-lectures.md',
        "num": 'L',
        "label": 'Looking Inside: the series page',
        "slides": False,
        "subtitle": 'How the artificial neuron began, how to wire up, measure and experiment on a real model, and what that tells us',
        "description": (
            "The series page for seven lectures extending E5: a one-line thesis for each lecture, the experiment queue proposed by E5's six respondents, and how to read the numbers."
        ),
    },
    {
        "slug": 'neuron-as-proposition',
        "file": '2026-12-07-L1-neuron-as-proposition.md',
        "num": 'L1',
        "label": 'Looking Inside, lecture I of VII',
        "slides": False,
        "subtitle": 'McCulloch and Pitts, 1943, and the notation they borrowed from Principia',
        "description": (
            "The 1943 neuron as a proposition written partly in Principia's notation; the five assumptions and the code; logical atomism as analogy; Pitts, Wiener and von Neumann; and why meanings that were assigned are now meant to be found."
        ),
    },
    {
        "slug": 'rosenblatt-minsky-backprop',
        "file": '2026-12-07-L2-rosenblatt-minsky-backprop.md',
        "num": 'L2',
        "label": 'Looking Inside, lecture II of VII',
        "slides": False,
        "subtitle": 'Rosenblatt, Minsky and Papert, backpropagation, and how the winter story is told',
        "description": (
            'The perceptron as a brain model, what Perceptrons proved about restricted perceptrons, the folklore of the winter, and the 1986 paper in which hidden units come to represent; with a perceptron that never learns parity and a network that does.'
        ),
    },
    {
        "slug": 'wiring-up',
        "file": '2026-12-07-L3-wiring-up.md',
        "num": 'L3',
        "label": 'Looking Inside, lecture III of VII',
        "slides": False,
        "subtitle": 'From a four-unit network to a four-billion-parameter judge, with hooks',
        "description": (
            'Hooks in a toy network, then Qwen3-4B run layer by layer on a shared CPU machine, a hand-written last-token layer for patching checked against the library, and a 1.17-nat error from 16-bit arithmetic.'
        ),
    },
    {
        "slug": 'measuring',
        "file": '2026-12-07-L4-measuring.md',
        "num": 'L4',
        "label": 'Looking Inside, lecture IV of VII',
        "slides": False,
        "subtitle": 'Probes, lenses and attributions, and what each one measures about itself',
        "description": (
            'Baselines, probes with leave-one-category-out and permutation nulls, the logit lens, gradient-times-input attribution, and the King of France: the verdict is decodable, the right answer is not.'
        ),
    },
    {
        "slug": 'experiments',
        "file": '2026-12-07-L5-experiments.md',
        "num": 'L5',
        "label": 'Looking Inside, lecture V of VII',
        "slides": False,
        "subtitle": "Patching, steering and ablation with controls; Minsky's two tests; Leibniz's mill",
        "description": (
            "Activation patching from twins and controls, rank-one patches and steering against random directions, group and single-component ablations, and the mill test, with every n and p."
        ),
    },
    {
        "slug": 'redundancy-and-persuasion',
        "file": '2026-12-07-L6-redundancy-and-persuasion.md',
        "num": 'L6',
        "label": 'Looking Inside, lecture VI of VII',
        "slides": False,
        "subtitle": "Von Neumann's independence, Wittgenstein's outward criterion, Gödel's self-reference, and the sycophancy nudges",
        "description": (
            "Correlated errors across restatements, a judge that describes a gap and then judges there is none, self-referential items, and how a stated opinion moves the verdict."
        ),
    },
    {
        "slug": 'what-would-change-my-mind',
        "file": '2026-12-07-L7-what-would-change-my-mind.md',
        "num": 'L7',
        "label": 'Looking Inside, lecture VII of VII',
        "slides": False,
        "subtitle": 'Decodable, used, known; Newman against the dictionaries; Gödel on machines that cannot understand themselves',
        "description": (
            "What the series established and what it did not, the state of the field compressed, Newman's 1928 objection turned on sparse dictionaries, Gödel's Gibbs Lecture on empirical certainty, and a list of results that would change my mind."
        ),
    },
    {
        "slug": 'plato-amicus-lectures',
        "file": '2026-12-11-plato-amicus-lectures.md',
        "num": 'P',
        "label": 'Plato Is a Friend: the series page',
        "slides": False,
        "subtitle": "A reply to Nietzsche's Basel counter-course on the second Archytas and its seventeen Lean theorems",
        "description": (
            "The series page for four lectures answering Nietzsche's ten Basel hours on Plato's second Archytas: a thesis for each lecture, how the Lean was checked, and the sources."
        ),
    },
    {
        "slug": 'writing-that-keeps-silent',
        "file": '2026-12-11-P1-writing-that-keeps-silent.md',
        "num": 'P1',
        "label": 'Plato Is a Friend, lecture I of IV',
        "slides": False,
        "subtitle": 'The Phaedrus, the frozen score, and a cycle of three tragedians',
        "description": (
            "Why a cyclic agon has no numerical ranking, why a table can still store it, and why a writing given the hour answers twice."
        ),
    },
    {
        "slug": 'shadows-and-schools',
        "file": '2026-12-11-P2-shadows-and-schools.md',
        "num": 'P2',
        "label": 'Plato Is a Friend, lecture II of IV',
        "slides": False,
        "subtitle": "The Gram-matrix theorems, the perspectives, and Newman's objection",
        "description": (
            "Equal similarity tables cannot tell a Form from a curriculum; why that is Newman's point about structure, why the Gram test is congruence, and the even weighting that ties."
        ),
    },
    {
        "slug": 'the-library-and-the-witnesses',
        "file": '2026-12-11-P3-the-library-and-the-witnesses.md',
        "num": 'P3',
        "label": 'Plato Is a Friend, lecture III of IV',
        "slides": False,
        "subtitle": "The Alexandrian filter, and Nietzsche's Aristotle, Gödel and Heidegger",
        "description": (
            "The filter theorems are the two branches of a definition that never generalises; Aristotle on poetic metaphor, Gödel's theorem without heaven or art, and Heidegger's destining against named decisions."
        ),
    },
    {
        "slug": 'what-the-return-test-proves',
        "file": '2026-12-11-P4-what-the-return-test-proves.md',
        "num": 'P4',
        "label": 'Plato Is a Friend, lecture IV of IV',
        "slides": False,
        "subtitle": 'Eternal return in Lean, The Birth of Tragedy against Socrates, and where I stand',
        "description": (
            "The return test holds for any predicate, and under 'is odd' the affirming valuation fails it; why ethics is not proved in Lean, why I will not join the attack on Socratic reason, and what Lean settles."
        ),
    },
]

REFERENCES = [
    {
        "slug": "lean-glossary",
        "file": "reference/lean-glossary.md",
        "subtitle": "A semantic reference for the eight lectures",
        "description": (
            "Every piece of Lean the lectures use, from commands and universes to "
            "tactics and Mathlib lemmas: what each one means, what it amounts to for "
            "the elaborator or the kernel, a minimal example that compiles, and the "
            "lectures where it appears."
        ),
    },
    {
        "slug": "what-the-lectures-left-out",
        "file": "reference/what-the-lectures-left-out.md",
        "subtitle": "The Lean needed for long proofs that the lectures never use",
        "description": (
            "Judged against the glossary rather than a generic list: the tactics, "
            "habits and library machinery a person needs to write complex proofs, "
            "ranked, each with a compiled example and the place in the lectures "
            "where it would have helped."
        ),
    },
    {
        "slug": "looking-inside-glossary",
        "file": "reference/looking-inside/glossary.md",
        "subtitle": "The words of interpretability, defined, with where each comes from",
        "description": (
            "Residual stream, feature, probe, lens, attribution, patching, circuit, "
            "dictionary, attribution graph, steering, causal abstraction, "
            "faithfulness, and decodable against used against known: each defined "
            "narrowly, with its source, and with the places where usage is loose or disputed."
        ),
    },
    {
        "slug": "looking-inside-literature",
        "file": "reference/looking-inside/literature.md",
        "subtitle": "Probes, lenses, patches, features, graphs and their critics, read from the sources",
        "description": (
            "A review of interpretability from Alain and Bengio to December 2026, "
            "every source located and opened, quotations checked against the fetched "
            "text, and a list of what could not be verified."
        ),
    },
    {
        "slug": "looking-inside-state-of-the-field",
        "file": "reference/looking-inside/state-of-the-field.md",
        "subtitle": "What is agreed, what is argued over, and what has failed, December 2026",
        "description": (
            "Sparse autoencoders and transcoders, attribution graphs, patching, steering, "
            "probes, chain-of-thought faithfulness, model diffing, benchmarks, and "
            "interpretability in lab safety policy, each ending in a verdict, with the "
            "negative results in one table and every source opened."
        ),
    },
]

INTRO = (
    "These lectures were written between the 3rd and 7th of December 2026. They are "
    "about logic as it now stands in a machine. An introductory lecture sets out "
    "the basic ideas and the contradiction about classes. Then come Aristotle's "
    "syllogistic, Boole's two values, first-order logic, possible worlds, what a "
    "proof assistant cannot do, how a machine looks for a proof and how a person "
    "does, how the machine reads a line and replaces equals by equals, the type "
    "theory under all of it, and how to write a long proof backwards from the "
    "goal. A last lecture, for students who have never seen Lean, answers Aristotle on what \"all\" means. They are meant to be read in that order. After them come four essays (E1 to E4) on whether a language model can check that a Lean statement says what the English says, with an experiment, and a fifth (E5) on what it means to look inside a language model, with a glossary and a literature review. Last come six lectures (L1 to L6, 7 December) that extend E5: the history of the artificial neuron from McCulloch and Pitts, and how to wire up, measure and experiment on a real model, with a review of the state of the field. Last, four lectures (P1 to P4, 11 December) reply to Nietzsche's Basel counter-course on Plato's second Archytas and audit its seventeen Lean theorems."
)

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]


def lec_num(lectures, i: int) -> str:
    """Display number: the introductory lecture is 0, the rest I, II, ..."""
    lec = lectures[i]
    if "num" in lec:
        return lec["num"]
    offset = sum(1 for l in lectures[:i] if "num" in l)
    return ROMAN[i - offset]


def slides_href(lectures, i: int, prefix: str) -> str | None:
    lec = lectures[i]
    if not lec.get("slides", True):
        return None
    offset = sum(1 for l in lectures[:i] if "num" in l)
    path = f"slides/{i - offset + 1:02d}-{lec['slug']}/"
    if SLIDES_DIR.exists() and not (SLIDES_DIR / f"{i - offset + 1:02d}-{lec['slug']}").exists():
        return None
    return prefix + path


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def title_from(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    raise ValueError("no title")


def word_count(text: str) -> int:
    return len(text.split())


def lexer_for(lang: str):
    key = {"lean": "lean4", "lean-fails": "lean4", "lean-sorry": "lean4", "text": "text"}.get(lang, lang)
    if not key:
        return TextLexer()
    try:
        lx = get_lexer_by_name(key)
        if key == "lean4":
            lx.add_filter(_LeanFilter())
        return lx
    except ClassNotFound:
        return TextLexer()


def render_code(lang: str, code: str) -> str:
    code = code.replace("\r\n", "\n")
    if code.startswith("\n"):
        code = code[1:]
    code = code.rstrip("\n") + "\n"
    html = highlight(code, lexer_for(lang), FORMATTER)
    classes = ["code-block"]
    label = None
    if lang == "lean-fails":
        classes.append("is-fails")
        label = "Does not compile"
    elif lang == "lean-sorry":
        classes.append("is-sorry")
        label = "Deliberate stage: compiles with sorry"
    elif lang == "text":
        classes.append("is-output")
        label = "Output"
    label_html = f'<div class="code-label">{esc(label)}</div>' if label else ""
    return f'<div class="{" ".join(classes)}">{label_html}{html}</div>\n'


def render_markdown(text: str) -> str:
    MD.reset()
    return MD.convert(text)


def md_to_html(text: str) -> str:
    pieces: list[str] = []
    pos = 0
    for m in FENCE_RE.finditer(text):
        if m.start() > pos:
            pieces.append(render_markdown(text[pos : m.start()]))
        info = m.group(1).strip()
        lang = info.split()[0] if info else ""
        pieces.append(render_code(lang, m.group(2)))
        pos = m.end()
    if pos < len(text):
        pieces.append(render_markdown(text[pos:]))
    return "\n".join(pieces)


def page_shell(*, title, description, canonical, css_prefix, body_class, body, article=False):
    ogtype = "article" if article else "website"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="author" content="{esc(SITE_AUTHOR)}">
  <link rel="canonical" href="{esc(canonical)}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:type" content="{ogtype}">
  <meta property="og:url" content="{esc(canonical)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="{FONTS}">
  <link rel="stylesheet" href="{css_prefix}assets/style.css">
  <link rel="stylesheet" href="{css_prefix}assets/pygments.css">
  <link rel="stylesheet" href="{KATEX_CSS}">
</head>
<body class="{body_class}">
  <a class="skip" href="#main">Skip to content</a>
  {body}
  <script defer src="{KATEX_JS}"></script>
  <script defer src="{KATEX_AUTO}"></script>
  <script>
    document.addEventListener("DOMContentLoaded", function () {{
      if (window.renderMathInElement) {{
        renderMathInElement(document.body, {{
          delimiters: [
            {{left: "$$", right: "$$", display: true}},
            {{left: "\\\\[", right: "\\\\]", display: true}},
            {{left: "$", right: "$", display: false}},
            {{left: "\\\\(", right: "\\\\)", display: false}}
          ],
          throwOnError: false,
          ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code"]
        }});
      }}
    }});
  </script>
</body>
</html>
"""


def site_bar(home_href: str) -> str:
    return f"""<header class="site-bar">
    <a class="brand" href="{home_href}">{esc(SITE_TITLE)}</a>
    <span>{esc(SITE_AUTHOR)}</span>
  </header>"""


def site_footer() -> str:
    src = f'<a href="{GITHUB_REPO}">Source on GitHub</a>'
    return f"""<footer class="site-footer">
    <p>{esc(SITE_AUTHOR)} \u00b7 {esc(SITE_DATE)} \u00b7 Written for Drew Arrowood \u00b7 {src}</p>
  </footer>"""


def pager(lectures, i: int) -> str:
    prev = lectures[i - 1] if i > 0 else None
    nxt = lectures[i + 1] if i < len(lectures) - 1 else None
    prev_html = (
        f'<a class="prev" href="../{prev["slug"]}/"><span class="dir">Previous</span><span class="title">{esc(prev["title"])}</span></a>'
        if prev
        else '<span class="prev disabled"></span>'
    )
    next_html = (
        f'<a class="next" href="../{nxt["slug"]}/"><span class="dir">Next</span><span class="title">{esc(nxt["title"])}</span></a>'
        if nxt
        else '<span class="next disabled"></span>'
    )
    return f"""<nav class="pager" aria-label="Lecture">
    {prev_html}
    <a class="home" href="../">Contents</a>
    {next_html}
  </nav>"""


def build_index(lectures, references=()) -> str:
    items = []
    for i, lec in enumerate(lectures):
        sh = slides_href(lectures, i, "")
        slides_html = f'\n      <p class="meta slides-link"><a href="{sh}">Slides for this lecture</a></p>' if sh else ""
        items.append(
            f"""<li>
      <a href="{lec['slug']}/">
        <span class="num">{lec_num(lectures, i)}</span>
        <div>
          <h2>{esc(lec['title'])}</h2>
          <p class="sub">{esc(lec['subtitle'])}</p>
          <p class="desc">{esc(lec['description'])}</p>
          <p class="meta">{lec['words']:,} words</p>
        </div>
      </a>{slides_html}
    </li>"""
        )
    body = f"""{site_bar("./")}
  <main id="main">
    <header class="masthead">
      <p class="kicker">{esc(SITE_AUTHOR)}</p>
      <h1>{esc(SITE_TITLE)}</h1>
      <p class="dateline">{esc(SITE_DATE)}</p>
    </header>
    <p class="intro">{esc(INTRO)}</p>
    <ol class="lectures">
      {''.join(items)}
    </ol>
    {build_reference_list(references)}
  </main>
  {site_footer()}
"""
    return page_shell(
        title=f"{SITE_TITLE} \u00b7 {SITE_AUTHOR}",
        description=INTRO,
        canonical=f"{BASE_URL}/",
        css_prefix="",
        body_class="home",
        body=body,
        article=False,
    )


def build_lecture(lectures, i: int) -> str:
    lec = lectures[i]
    article = md_to_html(lec["text"])
    numbered = [l for l in lectures if "num" not in l]
    n = lec.get("label") or f"Lecture {lec_num(lectures, i)} of {ROMAN[len(numbered)-1]}"
    sh = slides_href(lectures, i, "../")
    slides_part = f' \u00b7 <a href="{sh}">Slides</a>' if sh else ""
    body = f"""{site_bar("../")}
  {pager(lectures, i)}
  <main id="main" class="lecture-wrap">
    <article class="lecture">
      {article}
    </article>
  </main>
  {pager(lectures, i)}
  <p class="lecture-foot">{n} \u00b7 {lec['words']:,} words{slides_part} \u00b7 <a href="{REPO_BLOB}/{lec['file']}">{esc(lec['file'])}</a></p>
  {site_footer()}
"""
    return page_shell(
        title=f"{lec['title']} \u00b7 {SITE_TITLE}",
        description=lec["description"],
        canonical=f"{BASE_URL}/{lec['slug']}/",
        css_prefix="../",
        body_class="lecture-page",
        body=body,
        article=True,
    )


def build_reference_list(references) -> str:
    if not references:
        return ""
    items = []
    for j, ref in enumerate(references):
        items.append(
            f"""<li>
      <a href="{ref['slug']}/">
        <span class="num">{"ABCDEFGH"[j]}</span>
        <div>
          <h2>{esc(ref['title'])}</h2>
          <p class="sub">{esc(ref['subtitle'])}</p>
          <p class="desc">{esc(ref['description'])}</p>
          <p class="meta">Reference \u00b7 {ref['words']:,} words</p>
        </div>
      </a>
    </li>"""
        )
    return f"""<h2 class="section-head">Reference</h2>
    <ol class="lectures references">
      {''.join(items)}
    </ol>"""


def ref_nav(references, j: int) -> str:
    other = references[(j + 1) % len(references)] if len(references) > 1 else None
    other_html = (
        f'<a class="next" href="../{other["slug"]}/"><span class="dir">Reference</span><span class="title">{esc(other["title"])}</span></a>'
        if other
        else '<span class="next disabled"></span>'
    )
    return f"""<nav class="pager" aria-label="Reference">
    <span class="prev disabled"></span>
    <a class="home" href="../">Contents</a>
    {other_html}
  </nav>"""


def build_reference(references, j: int) -> str:
    ref = references[j]
    article = md_to_html(ref["text"])
    body = f"""{site_bar("../")}
  {ref_nav(references, j)}
  <main id="main" class="lecture-wrap">
    <article class="lecture reference">
      {article}
    </article>
  </main>
  {ref_nav(references, j)}
  <p class="lecture-foot">Reference \u00b7 {ref['words']:,} words \u00b7 <a href="{REPO_BLOB}/{ref['file']}">{esc(ref['file'])}</a> \u00b7 {('<a href="' + GITHUB_REPO + '/tree/main/reference/lean">Lean check files</a>') if 'looking-inside' not in ref['file'] else ('Sources fetched 6–7 December 2026' if 'state-of-the-field' in ref['file'] else 'Sources fetched 6 December 2026')}</p>
  {site_footer()}
"""
    return page_shell(
        title=f"{ref['title']} \u00b7 {SITE_TITLE}",
        description=ref["description"],
        canonical=f"{BASE_URL}/{ref['slug']}/",
        css_prefix="../",
        body_class="lecture-page",
        body=body,
        article=True,
    )


def build_404() -> str:
    body = f"""{site_bar("./")}
  <main id="main">
    <header class="masthead">
      <p class="kicker">Not found</p>
      <h1>This page is not here</h1>
      <p class="dateline"><a href="./">Return to the lectures</a></p>
    </header>
  </main>
  {site_footer()}
"""
    return page_shell(
        title=f"Not found \u00b7 {SITE_TITLE}",
        description="This page is not in the lecture series.",
        canonical=f"{BASE_URL}/404.html",
        css_prefix="",
        body_class="home",
        body=body,
    )


def main() -> None:
    lectures = []
    for spec in LECTURES:
        text = (ROOT / spec["file"]).read_text(encoding="utf-8")
        item = dict(spec)
        item["text"] = text
        item["title"] = title_from(text)
        item["words"] = word_count(text)
        lectures.append(item)

    if DOCS.exists():
        shutil.rmtree(DOCS)
    ASSETS.mkdir(parents=True)
    shutil.copyfile(STYLE_SRC, ASSETS / "style.css")
    shutil.copytree(STYLE_SRC.parent / "fonts", ASSETS / "fonts")
    (ASSETS / "pygments.css").write_text("\n".join(l for l in FORMATTER.get_style_defs(".highlight").splitlines() if "linenos" not in l and ".hll" not in l), encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    references = []
    for spec in REFERENCES:
        text = (ROOT / spec["file"]).read_text(encoding="utf-8")
        item = dict(spec)
        item["text"] = text
        item["title"] = title_from(text)
        item["words"] = word_count(text)
        references.append(item)
    (DOCS / "index.html").write_text(build_index(lectures, references), encoding="utf-8")
    for j, ref in enumerate(references):
        d = DOCS / ref["slug"]
        d.mkdir()
        (d / "index.html").write_text(build_reference(references, j), encoding="utf-8")
        print(f"wrote {ref['slug']} ({ref['words']} words, title={ref['title']})")
    (DOCS / "404.html").write_text(build_404(), encoding="utf-8")
    for i, lec in enumerate(lectures):
        d = DOCS / lec["slug"]
        d.mkdir()
        (d / "index.html").write_text(build_lecture(lectures, i), encoding="utf-8")
        print(f"wrote {lec['slug']} ({lec['words']} words, title={lec['title']})")
    SLIDES_SRC = SLIDES_DIR
    if SLIDES_SRC.exists():
        for sub in SLIDES_SRC.iterdir():
            if sub.is_dir() and (sub.name == "assets" or sub.name[:2].isdigit()):
                shutil.copytree(sub, DOCS / "slides" / sub.name)
    MEDIA_SRC = ROOT / "site" / "media"
    if MEDIA_SRC.exists():
        shutil.copytree(MEDIA_SRC, DOCS / "media")
    print(f"built {len(lectures)} lectures into {DOCS}")


if __name__ == "__main__":
    main()
