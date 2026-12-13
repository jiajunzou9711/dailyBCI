"""Build the journal-club deck for Ghaderi, Crochet & Petersen 2026 (Nat Commun 17:5982).

Each slide: assertion title (always visible), section label, figures and highlight
boxes revealed click by click, one key line last. Speaker notes carry the details.
Run: python3 build_jc_deck.py   (writes ghaderi2026_contextual_gating_JC.pptx next to this file)
"""
import copy
from pathlib import Path
from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

HERE = Path(__file__).parent
FIG = HERE / "figs"
import os
QA = os.environ.get("QA") == "1"
HANDOUT = os.environ.get("HANDOUT") == "1"
OUT = HERE / ("_qa.pptx" if QA else "_handout.pptx" if HANDOUT else "ghaderi2026_contextual_gating_JC.pptx")

NAVY = RGBColor(0x1E, 0x27, 0x61)
BODY = RGBColor(0x2D, 0x37, 0x48)
MUTED = RGBColor(0x64, 0x74, 0x8B)
ACCENT = RGBColor(0xB0, 0x3A, 0x2E)
HL = RGBColor(0xE5, 0x39, 0x35)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Arial"

SW, SH = 13.333, 7.5
AREA = (0.5, 1.45, 12.33, 4.75)  # x, y, w, h available for figures (inches)

# ---------------------------------------------------------------- animation
NS = "http://schemas.openxmlformats.org/presentationml/2006/main"


class Anim:
    """Collects (click, shape_id, kind) and writes <p:timing>."""

    def __init__(self):
        self.events = []  # (click, spid, 'in'|'out')

    def add(self, click, shape, kind="in"):
        self.events.append((click, shape.shape_id, kind))

    def write(self, slide):
        if not self.events:
            return
        ids = iter(range(3, 100000))
        clicks = sorted({c for c, _, _ in self.events})
        par_xml = []
        for c in clicks:
            effects = []
            first = True
            for cc, spid, kind in self.events:
                if cc != c:
                    continue
                node = "clickEffect" if first else "withEffect"
                first = False
                cls = "entr" if kind == "in" else "exit"
                val = "visible" if kind == "in" else "hidden"
                effects.append(
                    f'<p:par><p:cTn id="{next(ids)}" presetID="1" presetClass="{cls}" presetSubtype="0" '
                    f'fill="hold" nodeType="{node}"><p:stCondLst><p:cond delay="0"/></p:stCondLst>'
                    f'<p:childTnLst><p:set><p:cBhvr><p:cTn id="{next(ids)}" dur="1" fill="hold">'
                    f'<p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
                    f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst>'
                    f'<p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>'
                    f'<p:to><p:strVal val="{val}"/></p:to></p:set></p:childTnLst></p:cTn></p:par>'
                )
            par_xml.append(
                f'<p:par><p:cTn id="{next(ids)}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/>'
                f'</p:stCondLst><p:childTnLst><p:par><p:cTn id="{next(ids)}" fill="hold"><p:stCondLst>'
                f'<p:cond delay="0"/></p:stCondLst><p:childTnLst>{"".join(effects)}</p:childTnLst>'
                f'</p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
            )
        xml = (
            f'<p:timing xmlns:p="{NS}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" '
            f'nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" '
            f'dur="indefinite" nodeType="mainSeq"><p:childTnLst>{"".join(par_xml)}</p:childTnLst>'
            f'</p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl>'
            f'</p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl>'
            f'<p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par>'
            f'</p:tnLst></p:timing>'
        )
        el = etree.fromstring(xml)
        sld = slide._element
        old = sld.find(f"{{{NS}}}timing")
        if old is not None:
            sld.remove(old)
        # timing must come after clrMapOvr if present, else after cSld
        sld.append(el)


# ---------------------------------------------------------------- helpers
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(SW), Inches(SH)
BLANK = prs.slide_layouts[6]
slide_no = [0]


def textbox(slide, x, y, w, h, text, size=18, bold=False, color=BODY, align=PP_ALIGN.LEFT,
            anchor=MSO_ANCHOR.TOP, italic=False):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05)
    lines = text if isinstance(text, list) else [text]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run()
        r.text = line
        f = r.font
        f.name, f.size, f.bold, f.italic = FONT, Pt(size), bold, italic
        f.color.rgb = color
    return tb


def new_slide(title, section=None, notes=""):
    s = prs.slides.add_slide(BLANK)
    slide_no[0] += 1
    if section:
        textbox(s, 0.5, 0.22, 9, 0.35, section, size=12, color=MUTED, bold=True)
    textbox(s, 0.5, 0.52, 12.33, 0.85, title, size=28, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
    textbox(s, 12.33, 7.05, 0.6, 0.3, str(slide_no[0]), size=10, color=MUTED, align=PP_ALIGN.RIGHT)
    if notes:
        s.notes_slide.notes_text_frame.text = notes
    return s


class Placed:
    def __init__(self, shape, px_w, px_h):
        self.shape, self.pw, self.ph = shape, px_w, px_h

    def box(self, x0, y0, x1, y1):
        """pixel box -> inches (x, y, w, h)"""
        sx = self.shape.width / self.pw
        sy = self.shape.height / self.ph
        return (Emu(self.shape.left + int(x0 * sx)), Emu(self.shape.top + int(y0 * sy)),
                Emu(int((x1 - x0) * sx)), Emu(int((y1 - y0) * sy)))


def picture(slide, name, x, y, w, h, crop=None):
    """Fit image (optionally a pixel crop) into box, centered. Returns Placed."""
    src = FIG / f"{name}.png"
    im = Image.open(src)
    if crop:
        im = im.crop(crop)
        src = FIG / "_cuts" / f"{name}_{'_'.join(map(str, crop))}.png"
        src.parent.mkdir(exist_ok=True)
        im.save(src)
    pw, ph = im.size
    scale = min(w / pw, h / ph)
    ww, hh = pw * scale, ph * scale
    shp = slide.shapes.add_picture(str(src), Inches(x + (w - ww) / 2), Inches(y + (h - hh) / 2),
                                   Inches(ww), Inches(hh))
    return Placed(shp, pw, ph)


def highlight(slide, placed, px):
    x, y, w, h = placed.box(*px)
    r = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    r.fill.background()
    r.line.color.rgb = HL
    r.line.width = Pt(3)
    r.shadow.inherit = False
    return r


def cover(slide, placed, px):
    x, y, w, h = placed.box(*px)
    r = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    if HANDOUT:
        r.fill.background(); r.line.fill.background()
    elif QA:
        r.fill.background(); r.line.color.rgb = RGBColor(0, 0x99, 0xFF); r.line.dash_style = 4
    else:
        r.fill.solid()
        r.fill.fore_color.rgb = WHITE
        r.line.fill.background()
    r.shadow.inherit = False
    return r


def keyline(slide, text, y=6.4):
    return textbox(slide, 0.5, y, 12.33, 0.6, text, size=20, bold=True, color=ACCENT,
                   align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def caption(slide, text, x, y, w):
    return textbox(slide, x, y, w, 0.3, text, size=11, color=MUTED, italic=True)


# ================================================================ slides
SEC_T = "Task"
SEC1 = "Q1 · Which areas are necessary?"
SEC2 = "Q2 · How is the context held over the delay?"
SEC3 = "Q3 · Where do context and touch meet?"
SEC4 = "Q4 · How does it become a lick?"

# ---- 1 title
s = prs.slides.add_slide(BLANK)
slide_no[0] += 1
bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
bg.fill.solid(); bg.fill.fore_color.rgb = NAVY; bg.line.fill.background()
textbox(s, 0.8, 1.6, 11.7, 1.8, ["Contextual gating of whisker-evoked responses",
                                  "by frontal cortex supports flexible decision making"],
        size=34, bold=True, color=WHITE)
textbox(s, 0.8, 3.7, 11.7, 0.5, "Parviz Ghaderi, Sylvain Crochet & Carl C. H. Petersen",
        size=20, color=RGBColor(0xCA, 0xDC, 0xFC))
textbox(s, 0.8, 4.2, 11.7, 0.5, "Nature Communications 17:5982 (2026) · EPFL", size=16,
        color=RGBColor(0xCA, 0xDC, 0xFC))
textbox(s, 0.8, 6.3, 11.7, 0.5, "Journal club", size=14, color=RGBColor(0xCA, 0xDC, 0xFC))
s.notes_slide.notes_text_frame.text = (
    "Mouse study, head-fixed. Acute Neuropixels recordings in 5 cortical areas plus VGAT-ChR2 "
    "optogenetic inactivation. Laboratory of Sensory Processing, EPFL (Petersen lab).")

# ---- 2 opening
s = new_slide("Same touch, different actions", notes=(
    "CLICK 1: the question - the identical whisker deflection leads to licking or not, depending on "
    "a tone heard 1 s earlier. So something must hold the context across the delay.\n"
    "CLICK 2: second half - once the touch arrives, where is it combined with the context?\n"
    "CLICK 3: the answer in one line, which the rest of the talk unpacks in four questions: "
    "which areas are necessary (Fig 2), how the context is held (Figs 3-6), where context and touch "
    "meet (Fig 7), how that becomes a lick (Fig 8).\n"
    "Keep the claim modest: integration in wM2 is shown by timing and decoding, not by a causal test."))
a = Anim()
a.add(1, textbox(s, 1.0, 1.8, 11.3, 0.8, "Where is a tone-defined context held for 1 s?", size=26, color=BODY))
a.add(2, textbox(s, 1.0, 2.7, 11.3, 0.8, "Where does it meet the touch, and how does that become a lick?",
                 size=26, color=BODY))
box = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(4.1), Inches(11.3), Inches(1.6))
box.fill.solid(); box.fill.fore_color.rgb = RGBColor(0xF1, 0xF5, 0xF9); box.line.color.rgb = NAVY
box.shadow.inherit = False
tf = box.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
r = p.add_run(); r.text = ("Frontal wM2 and ALM hold the context as a stable state;\n"
                           "within 30 ms of touch, wM2 activity predicts the upcoming lick.")
r.font.name, r.font.size, r.font.bold, r.font.color.rgb = FONT, Pt(24), True, NAVY
a.add(3, box)
a.write(s)

# ---- 3 task
s = new_slide("Lick only if a Go tone preceded the touch", SEC_T, notes=(
    "CLICK 1: five randomly interleaved trial types, 20% each. 100 ms tone (4 or 8 kHz, Go/Nogo "
    "assignment randomly selected per mouse, p.2), 1 s delay, then a brief C2 whisker deflection.\n"
    "CLICK 2: the two rows to compare - Go-tone Whisker is rewarded, Nogo-tone Whisker is not. "
    "The whisker stimulus is identical.\n"
    "CLICK 3: key line. The rule is set by the tone; the mouse has to carry it over the delay. (p.2, Fig 1b)"))
a = Anim()
pl = picture(s, "fig1b", 3.6, 1.45, 6.1, 4.85)
a.add(1, pl.shape)
a.add(2, highlight(s, pl, (0, 8, 570, 170)))
a.add(2, highlight(s, pl, (0, 335, 570, 492)))
a.add(3, keyline(s, "Same C2 deflection; the tone 1 s earlier sets the rule."))
a.write(s)

# ---- 4 behaviour
s = new_slide("Mice use the tone: 78% vs 13% licks to the same touch", SEC_T, notes=(
    "CLICK 1: lick probability for the five trial types, n = 35 sessions, 14 mice.\n"
    "CLICK 2: Go-tone Whisker 78 +/- 2%, Nogo-tone Whisker 13%. Same touch, different response.\n"
    "The other three types (Go-tone no whisker ~10%, No-tone whisker ~15%, Nogo no whisker ~1%) show "
    "the mice need both the Go tone and the touch. (p.3, Fig 1c)\n"
    "CLICK 3: key line."))
a = Anim()
pl = picture(s, "fig1c", 3.9, 1.45, 5.5, 4.85)
a.add(1, pl.shape)
a.add(2, highlight(s, pl, (132, 225, 212, 800)))
a.add(2, highlight(s, pl, (292, 680, 372, 800)))
a.add(3, keyline(s, "Licking is most likely when both cues are present."))
a.write(s)

# ---- 5 recordings + quiet trials
s = new_slide("Recordings across five areas, with movements tracked on video", SEC_T, notes=(
    "CLICK 1: acute Neuropixels probes in A1, wS1, wS2, wM2 and ALM; 10,294 neurons, 14 mice. Up to "
    "five areas simultaneously; 12 sessions covered all five (p.5, p.15).\n"
    "CLICK 2: whisker, jaw and tongue tracked on video. Mice also move after the tone.\n"
    "CLICK 3: so delay analyses use 'quiet' trials: no whisker or jaw movement in the last 200 ms of "
    "the delay (gray bar). Right panel: after the touch, whisker movement starts around 30 ms, jaw and "
    "tongue later (p.3, Fig 1d-f). Remember this 30 ms - it bounds the later analyses.\n"
    "CLICK 4: key line."))
a = Anim()
p1 = picture(s, "fig3a-probes", 0.5, 1.45, 3.4, 4.85)
p2 = picture(s, "ghaderi-fig1def", 4.1, 1.75, 8.7, 4.2)
a.add(1, p1.shape)
a.add(2, p2.shape)
a.add(3, highlight(s, p2, (1105, 180, 1170, 745)))
a.add(3, highlight(s, p2, (1690, 180, 1800, 730)))
a.add(4, keyline(s, "Quiet trials limit movement confounds; movements start ~30 ms after touch."))
a.write(s)

# ---- 6 opto design
s = new_slide("Silence one area during one task epoch", SEC1, notes=(
    "CLICK 1: VGAT-ChR2 mice; blue light activates inhibitory neurons and silences the local cortex. "
    "Six areas (A1, wS1, wS2, wM2, ALM, fpS1 as control) x three windows: auditory (-0.05-0.3 s), "
    "delay (0.4-0.85 s), whisker (0.95-1.2 s). Each window is followed by a 100 ms linear ramp-down (p.15). "
    "Inactivation only after mice were expert; masking light on all trials (p.3-4, Fig 2a).\n"
    "CLICK 2: key line - readout is the lick probability on Go-tone Whisker trials."))
a = Anim()
pl = picture(s, "fig2a", 2.6, 1.45, 8.1, 4.85)
a.add(1, pl.shape)
a.add(2, keyline(s, "6 areas × 3 epochs; readout: licking on Go-tone Whisker trials."))
a.write(s)

# ---- 7 opto results, column by column
s = new_slide("Frontal activity is necessary for the context-dependent lick", SEC1, notes=(
    "Columns revealed in task order.\n"
    "CLICK 1: auditory epoch. wM2 -33% vs ALM -8%; the wM2-ALM difference is significant "
    "(FDR-corrected p = 0.009). A1 -39% is expected: the tone must be heard. (p.3)\n"
    "CLICK 2: delay epoch. wM2 -45 +/- 7%, ALM -32 +/- 5%, wS1 -16%; A1, wS2, fpS1 not significant. "
    "Light ends before the touch: the delay-epoch effect is consistent with a role in context maintenance. No video during opto, so decision vs motor failures cannot be separated (p.3).\n"
    "CLICK 3: whisker epoch. Large effects in wM2, ALM, wS1, wS2 - but here decision and motor "
    "execution cannot be separated (no video in opto sessions).\n"
    "CLICK 4: key line, back to the delay result: this motivates looking at delay activity in wM2/ALM."))
a = Anim()
pl = picture(s, "fig2b", 3.3, 1.45, 6.7, 4.85)
c_del = cover(s, pl, (372, 95, 600, 870))
c_wh = cover(s, pl, (601, 95, 835, 870))
for sh in (pl.shape, c_del, c_wh):
    a.add(1, sh)
h_aud = highlight(s, pl, (142, 440, 372, 668)); a.add(1, h_aud)
a.add(2, c_del, "out"); a.add(2, h_aud, "out")
h_del = highlight(s, pl, (372, 440, 600, 668)); a.add(2, h_del)
a.add(3, c_wh, "out"); a.add(3, h_del, "out")
h_wh = highlight(s, pl, (600, 102, 832, 776)); a.add(3, h_wh)
a.add(4, h_wh, "out")
h_del2 = highlight(s, pl, (372, 440, 600, 668)); a.add(4, h_del2)
a.add(4, keyline(s, "Delay activity in wM2 and ALM is required; wM2 already during the tone."))
a.write(s)

# ---- 8 mean firing 5a
s = new_slide("After a Go tone, wM2 and ALM fire more throughout the delay", SEC2, notes=(
    "Go minus Nogo firing, correct trials (Hit vs Nogo CR), quiet trials.\n"
    "CLICK 1: population average. Black (wM2) and red (ALM) stay above zero through the delay and "
    "ramp up; sensory areas near zero. But the average is only ~1 Hz.\n"
    "CLICK 2: per neuron, last 200 ms of the delay. In wM2, 20% increase (~8 Hz) and ~15% decrease "
    "(~3 Hz; text says 14%, pie 15%). Opposing changes partly cancel in the average.\n"
    "CLICK 3: key line. (p.6-8, Fig 5a)"))
a = Anim()
p1 = picture(s, "fig5a", 0.5, 1.6, 4.4, 4.6, crop=(0, 70, 790, 794))
p2 = picture(s, "fig5a", 5.0, 1.6, 7.8, 4.6, crop=(800, 85, 2258, 794))
a.add(1, p1.shape)
a.add(2, p2.shape)
a.add(2, highlight(s, p2, (890, 0, 1450, 709)))
a.add(3, keyline(s, "Opposing changes partly cancel in the population average."))
a.write(s)

# ---- 9 decoding 5b
s = new_slide("Single trials: wM2 64%, ALM 61%, sensory areas 52%", SEC2, notes=(
    "Linear SVM, 50 simultaneously recorded neurons per area, Go vs Nogo correct trials, chance 50%.\n"
    "CLICK 1: time course. A1 is highest in the first ~100 ms after the tone (it hears it), then falls; "
    "wM2 and ALM rise through the delay.\n"
    "CLICK 2: last 200 ms of the delay: wM2 64 +/- 1%, ALM 61 +/- 1%, A1/wS1/wS2 52%. (p.8-9, Fig 5b)\n"
    "CLICK 3: key line."))
a = Anim()
p1 = picture(s, "fig5b", 0.8, 1.45, 6.0, 4.85, crop=(0, 75, 700, 804))
p2 = picture(s, "fig5b", 7.0, 1.45, 5.5, 4.85, crop=(700, 75, 1381, 804))
a.add(1, p1.shape)
a.add(2, p2.shape)
a.add(2, highlight(s, p2, (440, 5, 640, 625)))
a.add(3, keyline(s, "The context is readable trial by trial in wM2 and ALM."))
a.write(s)

# ---- 10 null space 5d
s = new_slide("Context remains decodable in the movement-null subspace", SEC2, notes=(
    "Control for movement. Now trials WITH movements are included; neural activity is projected onto "
    "the subspace orthogonal to movement-related activity ('movement null space'; movement defined "
    "from video, p.9, p.17-18).\n"
    "CLICK 1: time course in the null space.\n"
    "CLICK 2: last 200 ms of the delay: wM2 74 +/- 2%, ALM 71 +/- 3%; A1 not significant. "
    "(p.9, Fig 5d)\n"
    "Caveat: this removes movement dimensions that were measured; it cannot exclude unmeasured ones.\n"
    "CLICK 3: key line."))
a = Anim()
p1 = picture(s, "fig5d", 0.8, 1.45, 6.0, 4.85, crop=(0, 0, 760, 733))
p2 = picture(s, "fig5d", 7.0, 1.45, 5.5, 4.85, crop=(760, 0, 1443, 733))
a.add(1, p1.shape)
a.add(2, p2.shape)
a.add(2, highlight(s, p2, (440, 10, 660, 560)))
a.add(3, keyline(s, "Movement trials included: wM2 74%, ALM 71%."))
a.write(s)

# ---- 11 PCA 6a
s = new_slide("Correct Go trajectories stabilize within ~200 ms in wM2 and ALM", SEC2, notes=(
    "PCA per area on trial-averaged activity, tone to touch (0-1 s, dots dark to light = time).\n"
    "CLICK 1: sensory areas: trajectories return near the start for all trial types.\n"
    "CLICK 2: wM2 and ALM: after the Go tone, Hit and No-whisker CR trajectories move away within "
    "~200 ms and stay at an apparent fixed point until the touch; Nogo CR and Miss stay near the start.\n"
    "Caveats: only the first 2 PCs; the code and Methods fit PCs on all four trial types (the legend "
    "says Hit and Nogo CR), so Miss is not a held-out test (p.9-10, p.18, Fig 6a).\n"
    "CLICK 3: key line."))
a = Anim()
pl = picture(s, "fig6a-2rows", 3.0, 1.45, 7.3, 4.85)
cv = cover(s, pl, (0, 480, 730, 900))
a.add(1, pl.shape); a.add(1, cv)
a.add(2, cv, "out")
a.add(2, highlight(s, pl, (0, 490, 690, 900)))
a.add(3, keyline(s, "Hit and No-whisker CR converge; Nogo CR and Miss do not."))
a.write(s)

# ---- 12 temporal correlation 6c
s = new_slide("Miss trials lack the sustained Go-state correlation", SEC2, notes=(
    "Temporal correlation of the population state between 10 ms bins, relative to baseline. "
    "A red block = the state at one time resembles the state at another: a persistent state.\n"
    "CLICK 1: Hit trials. In wM2 and ALM a red block from the tone to the touch.\n"
    "CLICK 2: Nogo CR - no block.\n"
    "CLICK 3: Go tone, no whisker, no lick - the block is there: it needs the Go tone, not the touch "
    "or the lick.\n"
    "CLICK 4: Miss trials (Go tone, touch, no lick) - the block is weak. Correlational: entering the "
    "state goes with using the context. (p.9-11, Fig 6c)\n"
    "CLICK 5: key line."))
a = Anim()
pl = picture(s, "fig6c", 1.6, 1.45, 10.1, 4.85)
covers = [cover(s, pl, (0, 400, 1800, 735)), cover(s, pl, (0, 738, 1800, 1072)),
          cover(s, pl, (0, 1078, 1800, 1425))]
a.add(1, pl.shape)
for c in covers:
    a.add(1, c)
h1 = highlight(s, pl, (1150, 105, 1775, 395)); a.add(1, h1)
a.add(2, covers[0], "out")
a.add(3, covers[1], "out")
h3 = highlight(s, pl, (1150, 780, 1775, 1068)); a.add(3, h3)
a.add(4, covers[2], "out")
h4 = highlight(s, pl, (1150, 1118, 1775, 1405)); a.add(4, h4)
a.add(5, keyline(s, "The sustained Go state is weak on Miss trials."))
a.write(s)

# ---- 13a sensory responses 7b
s = new_slide("Context only briefly modulates early sensory responses", SEC3, notes=(
    "Now the touch. Baseline-subtracted (50 ms before touch), 5 ms bins, Hit vs Nogo CR.\n"
    "CLICK 1: single-neuron average, Go minus Nogo, with p-values on top. wS1 and wS2 show a transient "
    "reduction around 15 ms on Go trials; after ~30 ms most areas increase, likely with orofacial "
    "movements that begin then (p.11, Fig 7b).\n"
    "CLICK 2: key line - next we ask whether the sensory representation itself differs."))
a = Anim()
pl = picture(s, "fig7b", 1.5, 1.45, 10.3, 4.85)
a.add(1, pl.shape)
a.add(2, keyline(s, "Go trials show a brief wS1/wS2 reduction at ~15 ms."))
a.write(s)

# ---- 13b whisker coding direction 7c
s = new_slide("Along the whisker axis, Go and Nogo responses overlap", SEC3, notes=(
    "CLICK 1: projection on the whisker coding direction, defined from No-tone whisker trials without "
    "licking (first 30 ms). Blue Go and red Nogo overlap in all five areas; no significant difference "
    "(p.11-13, Fig 7c).\n"
    "Caveat: CD Whisker was orthogonalized to CD Context (Gram-Schmidt, Methods p.18), so this axis "
    "excludes the context dimension by construction; 'no difference' = not detected here, no "
    "equivalence test.\n"
    "CLICK 2: key line."))
a = Anim()
pl = picture(s, "fig7c", 0.8, 1.8, 11.7, 4.3)
a.add(1, pl.shape)
a.add(2, keyline(s, "No significant context difference along the whisker axis."))
a.write(s)

# ---- 14 decoding latency 7d
s = new_slide("Touch responses carry context from 20 ms (wM2) and 25 ms (ALM)", SEC3, notes=(
    "SVM decoding of Go vs Nogo in 5 ms bins after the touch, baseline-subtracted.\n"
    "CLICK 1: heat map of p-values (yellow = significant) and accuracy.\n"
    "CLICK 2: A1 and wS2 have one significant bin at 15 ms only.\n"
    "CLICK 3: persistent significance from 20 ms in wM2 and 25 ms in ALM, before movements begin "
    "(~30 ms). The 5 ms wM2-ALM difference was not tested statistically. (p.11, Fig 7d)\n"
    "CLICK 4: key line - the transition: Hit vs CR also differ in the upcoming lick, so context and "
    "action are confounded here. Error trials are needed."))
a = Anim()
pl = picture(s, "fig7d", 1.9, 1.45, 9.5, 4.85)
a.add(1, pl.shape)
h = highlight(s, pl, (845, 95, 905, 265)); a.add(2, h)
a.add(3, h, "out")
a.add(3, highlight(s, pl, (895, 255, 1748, 368)))
a.add(4, keyline(s, "But correct trials confound context with the upcoming lick."))
a.write(s)

# ---- 15 trajectories 8a
s = new_slide("At 30 ms, wM2 trajectories split by the upcoming lick", SEC4, notes=(
    "Define the axes first. CD Context = Go minus Nogo population difference over the last 200 ms of the "
    "delay (Fig 6b, p.11). CD Whisker = whisker response axis from Fig 7c. First 30 ms after touch. Dark = lick trials (Hit, False Alarm), light = no-lick (CR, Miss); "
    "colors = Go / Nogo / No tone.\n"
    "CLICK 1: A1, wS1, wS2: lick and no-lick overlap. ALM: Hit separates, other lick trials not yet.\n"
    "CLICK 2: wM2: two clusters by lick outcome, mainly along the context axis (p.11, Fig 8a).\n"
    "CLICK 3: key line."))
a = Anim()
pl = picture(s, "fig8a", 0.5, 2.2, 12.33, 3.6)
a.add(1, pl.shape)
a.add(2, highlight(s, pl, (1650, 20, 2110, 500)))
a.add(3, keyline(s, "Only wM2 separates lick from no-lick, mainly along the context axis."))
a.write(s)

# ---- 16 lick axis 8b
s = new_slide("At 30 ms, only wM2 also separates false alarms", SEC4, notes=(
    "Independent axis: CD Lick defined from spontaneous licks outside the task (Methods p.18).\n"
    "CLICK 1: time course along CD Lick.\n"
    "CLICK 2: at 30 ms. wM2: all lick trials (Go = Hit, Nogo = False Alarm, No tone) above no-lick "
    "trials. False alarms matter because the Nogo context predicts no lick, so the separation follows "
    "the upcoming action, not the context.\n"
    "CLICK 3: ALM: only Hit trials are higher; false alarms not different at 30 ms. Later "
    "(0.2-0.4 s) ALM shows the largest lick effect (Suppl Fig 18) - that is an effect-size window, "
    "not an onset. (p.11, Fig 8b)\n"
    "CLICK 4: key line."))
a = Anim()
p1 = picture(s, "fig8b", 0.5, 1.45, 12.33, 2.35, crop=(0, 0, 2640, 720))
p2 = picture(s, "fig8b", 0.5, 3.85, 12.33, 2.45, crop=(0, 720, 2640, 1461))
a.add(1, p1.shape)
a.add(2, p2.shape)
a.add(2, highlight(s, p2, (1680, 30, 2030, 530)))
a.add(3, highlight(s, p2, (2170, 250, 2580, 530)))
a.add(4, keyline(s, "Lick axis from spontaneous licks: wM2 tracks the upcoming action.", y=6.35))
a.write(s)

# ---- 17 model 8c
s = new_slide("Model: wM2 combines context and touch to guide licking", notes=(
    "CLICK 1: authors' model (Fig 8c). Context (green) is held in wM2/ALM; the touch (orange) passes "
    "through wS1 -> wS2 largely unchanged; wM2 combines both and recruits ALM, which drives licking. "
    "Dashed arrows with '?' = proposed top-down effects, not tested.\n"
    "CLICK 2: key line - what is shown vs proposed. Shown: necessity (inactivation), delay state, "
    "timing and decoding. Not shown: a causal test of the wM2 -> ALM step."))
a = Anim()
pl = picture(s, "fig8c", 1.2, 1.45, 10.9, 4.8)
a.add(1, pl.shape)
a.add(2, keyline(s, "Authors' model; the wM2 → ALM step is not tested causally."))
a.write(s)

# ---- 18 limitations
s = new_slide("Limitations", notes=(
    "One per click.\n"
    "1 The Go tone also predicts reward, so 'context' and reward expectation are confounded "
    "(authors acknowledge, peer review).\n"
    "2 Integration and lick prediction (Figs 7-8) are correlational.\n"
    "3 The attractor-like state is shown in 2 PCs and correlations; no perturbation-recovery test.\n"
    "4 The 20-30 ms window touches whisker-movement onset (~30 ms)."))
a = Anim()
items = ["Context vs reward expectation: the Go tone predicts both.",
         "Integration in wM2 is correlational; wM2 → ALM not tested causally.",
         "Recovery of the stable state after perturbation is untested.",
         "The 20–30 ms window is close to movement onset (~30 ms)."]
for i, t in enumerate(items):
    a.add(i + 1, textbox(s, 1.0, 1.7 + i * 1.05, 11.3, 0.9, f"{i + 1}.  {t}", size=24, color=BODY))
a.write(s)

# ---- 19 take-home
s = new_slide("Take-home", notes=(
    "Three points, then two questions for discussion.\n"
    "Q1: open question - how to separate context from reward expectation (no example given; a block "
    "rule switch still co-varies the two).\n"
    "Q2: would silencing wM2 only in the 20-30 ms window after the touch abolish context-dependent "
    "licking?"))
a = Anim()
pts = ["Frontal wM2 and ALM hold the context as a stable delay state.",
       "Whisker-axis responses in sensory cortex largely overlap across contexts.",
       "Within 30 ms of touch, wM2 activity predicts the upcoming lick."]
for i, t in enumerate(pts):
    a.add(i + 1, textbox(s, 1.0, 1.6 + i * 0.95, 11.3, 0.85, f"{i + 1}.  {t}", size=24, bold=True, color=NAVY))
a.add(4, textbox(s, 1.0, 4.75, 11.3, 1.5,
                 ["Discussion", "· How to separate context from reward expectation?",
                  "· Would silencing wM2 at 20–30 ms after touch remove the context effect?"],
                 size=20, color=ACCENT))
a.write(s)

# ---- backup
s = new_slide("Backup: wM2 delay activity is concentrated in deep layers", "Backup", notes=(
    "Fig 3d: firing vs cortical depth, Go-tone Whisker trials. wM2 delay activity in infragranular "
    "layers, not superficial (p.6). Output-layer interpretation is ours; projection targets not tested."))
pl = picture(s, "ghaderi-fig3d", 0.5, 1.45, 12.33, 4.85)
s = new_slide("Backup: Go-excited delay clusters are enriched in wM2 and ALM", "Backup", notes=(
    "Fig 4: 29 clusters from each neuron's response profile. Clusters #11 and #25 (mainly wM2, ALM) fire "
    "during the delay of Go trials only; removing #11 lowers decoding by 3.8% (wM2) and 4.5% (ALM) "
    "(p.7-9, Fig 5c)."))
p1 = picture(s, "ghaderi-fig4a", 0.5, 1.45, 5.4, 4.85)
p2 = picture(s, "ghaderi-fig4b", 6.1, 1.45, 6.7, 4.85)

prs.save(OUT)
print("saved", OUT, "slides:", len(prs.slides))
