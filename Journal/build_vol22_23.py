#!/usr/bin/env python3
"""Build Imaginary Origin Vol. 22 (19 Dec 2026) and Vol. 23 (26 Dec 2026).

Head, CSS, navigation script and the "Filed since" block are taken from vol21.html
unchanged. Pages 1-5 are written here. Page 6 (The Reading Room) is typeset from the
serial's source files; the build asserts that the printed text equals the source text
word for word (typographic quotes aside), so the serial is never composed here.
"""
import re, sys, html
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIT = Path.home() / "Desktop" / "b3s" / "assignments" / "literature"
V21 = (HERE / "vol21.html").read_text(encoding="utf-8")

T22 = "The Arithmetic of Contraction, the Ternary Tower, and the Distance to One Half"
T23 = "What a Checked Fact Costs, the Book of the Programme, and Claims Held at Arm&#8217;s Length"
T21 = "Knowledge as Capital, a Norm the Step Does Not Keep, and Another Lab&#8217;s Claim"

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

# ---------------------------------------------------------------- serial
def smarten(p):
    p = re.sub(r'"(?=[^\s])', "\u201c", p)
    p = p.replace('"', "\u201d")
    p = re.sub(r"(?<=[A-Za-z0-9])'(?=[A-Za-z])", "\u2019", p)
    p = re.sub(r"'(?=[^\s])", "\u2018", p)
    p = p.replace("'", "\u2019")
    return p

def inline(p):
    p = esc(p)
    p = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", p)
    p = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", p)
    return p

def typeset_story(path):
    raw = path.read_text(encoding="utf-8").strip().split("\n")
    title = raw[0].lstrip("# ").strip()
    blocks, buf = [], []
    for ln in raw[1:]:
        st = ln.strip()
        if re.fullmatch(r"[-*_]{3,}", st):
            if buf: blocks.append(("p", " ".join(buf))); buf = []
            blocks.append(("br", ""))
        elif st:
            buf.append(st)
        elif buf:
            blocks.append(("p", " ".join(buf))); buf = []
    if buf: blocks.append(("p", " ".join(buf)))
    dateline = blocks.pop(0)[1]
    out = [f'    <p style="font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;margin:0 0 8px;opacity:.75;">{smarten(esc(dateline))}</p>']
    first = True
    plain = [dateline]
    for kind, t in blocks:
        if kind == "br":
            out.append('    <div style="border-top:1px solid #c9b9a0;margin:12px 0 8px;"></div>')
            continue
        plain.append(t)
        h = smarten(inline(t))
        if first:
            # drop cap on the first letter of the first paragraph
            m = re.match(r"(<[^>]+>)*([^<\s&])", h)
            if m:
                i = m.end() - 1
                h = h[:i] + (f'<span style="float:left;font-family:Georgia,serif;font-size:34px;'
                             f'line-height:.8;padding:2px 6px 0 0;">{h[i]}</span>') + h[i+1:]
            first = False
        out.append(f'    <p style="font-size:12.5px;text-align:justify;margin:0 0 8px;">{h}</p>')
    body = "\n".join(out)
    # verbatim check: words of printed text == words of source (ignoring quote style)
    def words(s):
        s = re.sub(r"<[^>]+>", "", s)
        s = html.unescape(s)
        s = s.replace("*", "").replace("\u201c", '"').replace("\u201d", '"').replace("\u2018", "'").replace("\u2019", "'")
        return re.findall(r"\S+", s)
    src_words = words(" ".join(plain).replace("&", "&"))
    got_words = words(body)
    assert [w for w in src_words] == [w for w in got_words], f"verbatim check failed for {path.name}"
    return title, body, len(src_words)

# --------------------------------------------------------------- ledgers
LEDGER = {
16: ("What the Margin Was For", """
      <p style="font-size:11px;margin:0 0 6px;"><b>Documented.</b> In 1632 the Society of Jesus, through its Revisors General under Jacob Bidermann, forbade the teaching of indivisibles in its colleges; in the same year Galileo Galilei was summoned to Rome, abjured in 1633 and remained under house arrest until his death in 1642; in 1651 the Society placed indivisibles among the permanently forbidden doctrines. Fermat published almost nothing in his lifetime. After his death in 1665 his son Cl&#233;ment-Samuel inherited his offices, spent the next five years assembling his papers and in 1670 published the margin note about the space being too small for the proof.</p>
      <p style="font-size:11px;margin:0 0 6px;"><b>Invented.</b> That Fermat is alive in Maranh&#227;o; that he taught the infinitely small aloud, to people who could not write, and recorded none of it; and everything said and done under the tree.</p>
      <p style="font-size:11px;margin:0;"><b>Cost.</b> Fermat had been married to Louise de Long for thirty-four years and had five adult children. The fiction requires that he let her become a widow and them orphans on purpose, and never send word. The series does not soften that.</p>"""),
17: ("What Arrived Without Its Head", """
      <p style="font-size:11px;margin:0 0 6px;"><b>Documented.</b> Descartes died at Stockholm in 1650 in the service of Queen Christina. In 1666, the year after Fermat&#8217;s death, his remains were exhumed and carried to France for reburial; the chevalier de Terlon, who negotiated it, took a finger openly as a souvenir. The skull did not travel with the body: one said to be his surfaced later at a Swedish auction, passed through the chemist Berzelius and is held today at the Mus&#233;e de l&#8217;Homme in Paris. <b>Accounts disagree</b> on when the head was taken, in Sweden before the journey or in Paris during the Revolutionary transfers, and specialists dispute whether the Paris skull is Descartes&#8217; at all. The chapter carries the disagreement and does not choose. In 1653 Bernard Medon told Nicolas Heinsius that Fermat had died, and withdrew it in the next letter.</p>
      <p style="font-size:11px;margin:0 0 6px;"><b>Invented.</b> The Dutch trader under the tamarind and the way the news reaches S&#227;o Lu&#237;s; the night Fermat tells Marie; the conversation about the margin and about what his son will publish. No story of a missing head attaches to Fermat&#8217;s own remains: he was buried at Castres, and the family tomb is at the Augustins in Toulouse.</p>
      <p style="font-size:11px;margin:0;"><b>Cost.</b> As before: a wife of thirty-four years, five children, and a son who published the silence while, in the story, the father was elsewhere breaking it.</p>"""),
}

def page6(n, part, week):
    fn = {16: "what_the_margin_was_for.md", 17: "what_arrived_without_its_head.md"}[part]
    title, body, nw = typeset_story(LIT / fn)
    ltitle, ltxt = LEDGER[part]
    return f'''<section class="pg is-right" style="background:#f0e6d2;">
  <div class="runhead" style="padding:6px 18px 0;"><span>Imaginary Origin · The Reading Room</span><span>Page 6</span></div>

  <div style="display:flex;align-items:flex-end;justify-content:space-between;gap:10px;padding:12px 18px 0;">
    <div style="font-family:Georgia,'Iowan Old Style',serif;line-height:.86;color:#221a14;">
      <span style="font-size:12px;letter-spacing:.02em;">The</span>
      <span style="font-size:30px;letter-spacing:-.02em;">Reading Room</span>
    </div>
    <div style="font-family:Georgia,serif;font-size:10px;color:#b5321f;text-align:right;letter-spacing:.04em;padding-bottom:3px;white-space:nowrap;">
      A Serial in 18 Parts · Part {part} of 18<br>Week of {week}
    </div>
  </div>
  <div style="padding:0 18px;"><div aria-hidden="true" style="border-top:2px solid #221a14;border-bottom:1px solid #221a14;height:3px;margin:0 0 10px;"></div></div>

  <div style="padding:0 18px 16px;">
    <div style="font-family:Georgia,'Iowan Old Style',serif;font-size:26px;line-height:1.1;color:#221a14;margin-bottom:2px;">No. {part} {esc(title)}</div>
    <div style="font-family:Georgia,serif;font-style:italic;font-size:12.5px;color:#3a3a40;margin-bottom:10px;">
      Pierre et Mademoiselle, by Pablo Nogueira Grossi  · 
      <span style="font-size:11px;">See the note on fact &amp; fiction, below</span></div>

<!--PART{part}:BEGIN-->
{body}
<!--PART{part}:END-->

    <div style="border-top:1px solid #c9b9a0;margin:12px 0 8px;"></div>
    <p style="font-size:10.5px;color:#3a3a40;font-style:italic;margin:0 0 10px;">Part {part} of 18  ·  Fiction, drawn from the documented world; the ledger below says which is which. Set from its source file, as written ({nw} words).</p>
    <p style="font-size:10.5px;color:#8a2f2f;margin:0 0 10px;border:1px solid #c9b9a0;background:#fdf6e8;padding:7px 9px;">
    <b>Rights notice.</b> <i>Pierre et Mademoiselle</i> is <b>not</b> covered by this issue&#8217;s
    CC&nbsp;BY&nbsp;4.0 licence. The serial and the work it belongs to &#8212; a limited series in
    development &#8212; are <b>&#169; 2026 Pablo Nogueira Grossi / G6 LLC, all rights reserved</b>.
    No licence to reproduce, adapt, translate or perform it is granted here.</p>

    <div style="border:1px solid #c9b9a0;background:#f7f0e2;padding:10px 12px;">
      <div style="font-family:Georgia,serif;font-size:10px;color:#b5321f;letter-spacing:.06em;text-transform:uppercase;margin-bottom:6px;">Fact &amp; Fiction &#183; the ledger for No. {part}</div>
<!--LEDGER{part}:BEGIN-->{ltxt}
<!--LEDGER{part}:END-->
    </div>
  </div>
</section>'''

# ----------------------------------------------------------- shared bits
def jump(i, label): return f'<span class="jump" data-goto="{i}" style="text-decoration:underline;cursor:pointer;">{label}</span>'

def inst_note():
    return '''<div style="border:1px solid #16161a;background:#fbfbf8;padding:10px 13px;margin:12px 0 4px;">
      <div class="kick" style="border-bottom:1px solid #16161a;padding-bottom:3px;margin-bottom:2px;">Institutional Engagement</div>
      <div class="kick" style="margin-bottom:7px;">G6 LLC &#183; dm3-lab &#183; AXLE</div>
      <p style="font-size:11.5px;">G6 LLC develops research-led technologies at the intersection of mathematics, computational science, artificial intelligence and institutional knowledge.</p>
      <p style="font-size:11.5px;">Through <a href="https://github.com/TOTOGT/DM3-lab">dm3-lab</a>, our research programme explores mathematical structures, formal verification and the foundations of computational intelligence. Imaginary Origin, published under the AXLE programme, provides a public forum for communicating this work within its broader scientific, economic and cultural context.</p>
      <p style="font-size:11.5px;">We welcome dialogue with research institutions, technology companies, strategic partners and capital providers interested in the development and commercial application of emerging knowledge infrastructure.</p>
      <p style="font-size:11.5px;">For institutional inquiries, research collaboration and commercial engagement, contact G6 LLC through its established communication channels.</p>
      <p style="font-size:11px;color:#3a3a40;"><i>This is an invitation to institutional dialogue, not an investment proposal. Any actual fundraising materials should be prepared separately and reviewed appropriately.</i></p>
    </div>'''

def runhead(n, label, pg): return f'<div class="runhead"><span>Imaginary Origin &#183; Vol. &#937; No. {n}</span><span>Page {pg} &#183; {label}</span></div>'
def H(t): return f'<div class="hd" style="font-size:clamp(20px,3.2vw,26px);">{t}</div>'
def SUB(t): return f'<div style="font-size:12px;color:#3a3a40;font-style:italic;margin:4px 0 10px;">{t}</div>'
def K(t, top=10): return f'<div class="kick" style="margin:{top}px 0 4px;">{t}</div>'
def PT(t): return f'<div class="pt"><p>{t}</p></div>'

REPO = "https://github.com/TOTOGT/Collatz-Spectral-Geometry"
RUN48 = REPO + "/actions/runs/50518796651"

# measured numerically for this issue: floating-point power iteration on the chain, a = 1..7
MA = [0.666667, 0.349206, 0.177651, 0.089735, 0.045176, 0.022671, 0.011362]

TOWER_SVG = '''<svg viewBox="0 0 560 250" role="img" aria-label="The ternary tower: residues modulo 3, 9 and 27, each residue joined to the residue modulo 3 below it" style="width:100%;max-width:560px;height:auto;display:block;margin:6px auto;">
  <style>.t{font:10px 'Libre Caslon Text',Georgia,serif;fill:#16161a}.s{stroke:#16161a;stroke-width:.8;fill:none}.n{fill:#fdfdfb;stroke:#16161a;stroke-width:1}.n.hi{fill:#16161a}</style>
  <text class="t" x="6" y="38">mod 3 (a=1)</text>
  <text class="t" x="6" y="112">mod 9 (a=2)</text>
  <text class="t" x="6" y="206">mod 27 (a=3)</text>
  <g id="tw"></g>
  <text class="t" x="120" y="246" style="font-style:italic">each residue sits above the residue it reduces to; lines run from level a+1 to level a</text>
</svg>
<script>
(function(){var g=document.getElementById('tw'),ns='http://www.w3.org/2000/svg',X0=150,W=400;
function pos(level,i){var n=Math.pow(3,level+1);return [X0+W*(i+.5)/n, [30,104,198][level]];}
function mk(t,a){var e=document.createElementNS(ns,t);for(var k in a)e.setAttribute(k,a[k]);g.appendChild(e);return e;}
for(var lv=1;lv<3;lv++){var n=Math.pow(3,lv+1);for(var i=0;i<n;i++){var p=pos(lv,i),q=pos(lv-1,i%Math.pow(3,lv));mk('line',{x1:p[0],y1:p[1],x2:q[0],y2:q[1],'class':'s'});}}
for(var lv=0;lv<3;lv++){var n=Math.pow(3,lv+1);for(var i=0;i<n;i++){var p=pos(lv,i);mk('circle',{cx:p[0],cy:p[1],r:lv==2?3.2:5,'class':'n'+(i==n-1?' hi':'')});}}
})();
</script>'''

# ------------------------------------------------------------------ vol 22
def pages22():
    P = []
    P.append(f'''<section class="pg is-active">
    <div style="display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:10px;padding-bottom:6px;">
      <div style="border:1px solid #16161a;padding:5px 8px;font-size:9px;max-width:158px;"><b style="font-size:8px;">THE MOTTO</b><br><span style="font-style:italic;">&#8220;i, the rotation; o, the point it turns about.&#8221;</span></div>
      <div style="text-align:center;" class="kick">Vol. &#937; &#183; No. 22<br>The Generative Science Journal</div>
      <div style="text-align:right;" class="kick">Newark, N.J.<br>Free &#183; CC BY 4.0<br>@@TOPNAV22@@</div>
    </div>
    <div style="text-align:center;border-top:1px solid #16161a;border-bottom:1px solid #16161a;padding:8px 0 6px;"><div style="font-family:'UnifrakturMaguntia',serif;font-size:clamp(34px,7vw,60px);line-height:1;">Imaginary Origin</div></div>
    <div style="display:flex;justify-content:space-between;align-items:center;font-size:9.5px;text-transform:uppercase;letter-spacing:.06em;color:#3a3a40;border-bottom:1px solid #16161a;padding:4px 1px;"><span>Saturday, December 19, 2026</span><span style="text-transform:none;font-size:12px;">emblem: <span class="emblem">$g^{{22}}$</span></span><span>Morning Edition</span></div>
    <div class="kick" style="text-align:center;padding:3px 0 0;">ISSN 3144-6787 (Online) &#183; assigned by the U.S. ISSN Center, Library of Congress &#183; published by G6 LLC</div>
    <div class="lead" style="display:grid;grid-template-columns:2fr 1fr;gap:16px;margin-top:14px;">
      <div style="border-right:1px solid #d0d0c8;padding-right:16px;">
        <div class="kick" style="margin-bottom:4px;">Editorial &#183; Cover story</div>
        <div class="hd" style="font-size:clamp(22px,3.6vw,30px);">The Arithmetic of Contraction</div>
        <div style="font-size:12px;color:#3a3a40;font-style:italic;margin:5px 0 9px;padding-bottom:8px;border-bottom:1px solid #d0d0c8;">A rate has been caught between one half and eleven twenty-firsts by a proof a compiler accepted. Whether it equals one half is the question this issue keeps open, and it says plainly which numbers are proved and which are only observed.</div>
        <p>The Collatz map sends an even number <i>n</i> to <i>n</i>/2 and an odd one to 3<i>n</i>+1, and the open question is whether every start reaches 1. This issue does not answer it, and nothing here bears on whether any orbit converges. It reports on a smaller question that the journal&#8217;s laboratory has been able to state exactly and, in part, to prove. Write the odd step in the shortened form (3<i>n</i>+1)/2 and read the two branches as a coin flip: from a residue <i>x</i> modulo 3<sup><i>a</i></sup>, go to <i>x</i>/2 with probability one half and to (3<i>x</i>+1)/2 with probability one half. Because 2 has an inverse modulo any power of 3, this is a Markov chain on a finite set of 3<sup><i>a</i></sup> states, and it has one stationary distribution. Call <i>M</i><sub><i>a</i></sub> the largest probability that distribution gives to a single residue.</p>
        <p>The finding is about how fast <i>M</i><sub><i>a</i></sub> shrinks as the modulus grows. Two Lean modules, compiled in public continuous integration (the Collatz repository&#8217;s run 44 for the window and run 47 for the rest, both read on their run pages by this desk), establish that (&#189;)<sup><i>a</i></sup> &#8804; <i>M</i><sub><i>a</i></sub> &#8804; (22/63)(11/21)<sup><i>a</i>&#8722;2</sup>, that <i>M</i><sub><i>a</i>+<i>b</i></sub> &#8804; <i>M</i><sub><i>a</i></sub><i>M</i><sub><i>b</i></sub>, and therefore, by Fekete&#8217;s lemma, that the geometric rate &#955; = lim <i>M</i><sub><i>a</i></sub><sup>1/<i>a</i></sup> exists and lies between &#189; and 11/21, about 0.5238. The table on {jump(2,"Page 3")} shows the first seven values computed for this issue: <i>M</i><sub>2</sub> is 22/63 to six places, and <i>M</i><sub>7</sub> is about 0.01136.</p>
        <div class="pull">A rate trapped between &#189; and 11/21 is a theorem. A rate of exactly &#189; is a hope with a numerical shadow.</div>
        <p>The shadow is real but is not yet part of the proved results. Finite certificates computed in exact integer arithmetic suggest the rate may be at most 0.5089 (from a third-order certificate) and, with larger ones, as low as 0.5002. Turning such a certificate into a statement about &#955; requires a bridge theorem, and that bridge is a draft that has not yet been through the compiler. {jump(3,"Page 4")} says what happened this week when a green mark on the continuous-integration page turned out to hide failures, and why the correction was recorded and not smoothed over. {jump(1,"Page 2")} shows the tower of residues on which the chain lives.</p>
        <p style="font-size:11.5px;color:#3a3a40;">Also in this issue: {jump(4,"Page 5")} carries corrections, the evidence classes used on every page, the open desk and the institutional note. The Reading Room, {jump(5,"Page 6")}, carries Part 16 of the serial.</p>
      </div>
      <div>
        <div class="kick" style="border-bottom:1px solid #16161a;padding-bottom:3px;margin-bottom:7px;">The one number to carry</div>
        <p style="font-size:11.5px;">&#189; &#8804; &#955; &#8804; 11/21. That is 0.5000 to 0.5238. Everything between is open, and one half is the bottom of the allowed range, not a finding.</p>
        <div class="stat" style="margin-top:9px;">
          <span class="kick">The status ledger for this issue</span>
          <div style="font-family:'Courier New',monospace;font-size:11.5px;line-height:1.55;">window on M_a<br>&nbsp;&nbsp;compiled in CI (run 44)<br>submultiplicative, limit<br>&nbsp;&nbsp;compiled in CI (run 47)<br>&#955; = &#189;<br>&nbsp;&nbsp;open<br>rates 0.5089 &#8230; 0.5002<br>&nbsp;&nbsp;numerical, not established<br>bridge to the rates<br>&nbsp;&nbsp;draft, never compiled</div>
          <span class="kick">As recorded 19 December</span>
        </div>
        <p style="font-size:11px;color:#3a3a40;margin-top:9px;">The sources: the <a href="{REPO}">Collatz repository</a> and <a href="{RUN48}">CI run 50518796651</a>. No Collatz convergence claim is made anywhere in this issue.</p>
      </div>
    </div>
  </section>''')

    P.append(f'''<section class="pg is-right">
    {runhead(22, "The Ternary Tower", 2)}
    {H("The Tower of Residues, and the One Law That Lives on It")}
    {SUB("Why powers of three, what &#8216;stationary&#8217; means here, and what the three structural facts say and do not say.")}
    {K("Why the tower", 6)}
    <p>The odd step of the shortened map multiplies by 3, so the residues modulo powers of 3 are the coordinates in which that step is easiest to follow: knowing <i>x</i> modulo 3<sup><i>a</i></sup>, one halving or one odd step gives the new residue modulo 3<sup><i>a</i></sup> exactly, with no information lost. That is a modelling choice of the programme. It is not a theorem about Collatz orbits, and the chain below is an averaged object, not a single trajectory.</p>
    {TOWER_SVG}
    <p style="font-size:11px;color:#3a3a40;margin-top:-2px;">Figure 1. Original diagram for this issue: residues modulo 3, 9 and 27. Each residue modulo 3<sup><i>a</i>+1</sup> is joined to the one modulo 3<sup><i>a</i></sup> it reduces to. The filled point is the residue &#8722;1 at each level.</p>
    {K("Three structural facts")}
    <p><b>Existence and uniqueness.</b> On each level the chain has exactly one stationary distribution &#960;<sub><i>a</i></sub>. <b>Marginal consistency.</b> Adding up &#960;<sub><i>a</i>+1</sub> over the three residues that reduce to the same residue modulo 3<sup><i>a</i></sup> gives &#960;<sub><i>a</i></sub>, so the laws fit together into one law on the whole tower. <b>Mass bound.</b> No single residue carries more than the window&#8217;s upper bound on {jump(2,"Page 3")}. The repository&#8217;s results register records the first two as proved with Lean files; this desk read the compile receipts for the window and for the rate limit (runs 44 and 47) and has not re-read the receipt for each of the first two this week, so they are carried here as <i>recorded</i>, not as independently re-checked.</p>
    <div class="pt"><p><b>What the law does not do.</b> It does not say that a given orbit visits residues with these frequencies, and it does not say anything about whether orbits end at 1. It is a property of a Markov chain defined on the tower, studied for its own sake and as a way of seeing the arithmetic of the two branches.</p></div>
    {K("A check anyone can run")}
    <p>The window on {jump(2,"Page 3")} is not taken on trust from the Lean file: the values of <i>M</i><sub><i>a</i></sub> for <i>a</i> = 1 to 7 were computed here by power iteration on the 3<sup><i>a</i></sup> &#215; 3<sup><i>a</i></sup> transition matrix (floating point, so evidence class <i>numerical</i>), and each sits inside its window. Level 7 has 2,187 states. Beyond about level 8 this naive computation stops being cheap, which is the practical reason certificates are needed.</p>
  </section>''')

    rows = ""
    for a, m in enumerate(MA, 1):
        lo = 0.5 ** a
        hi = "&#8212;" if a == 1 else f"{(22/63)*(11/21)**(a-2):.6f}"
        rows += f'<tr><td class="num">{a}</td><td class="num">{3**a}</td><td class="num">{lo:.6f}</td><td class="num"><b>{m:.6f}</b></td><td class="num">{hi}</td><td class="num">{m**(1/a):.4f}</td></tr>'
    P.append(f'''<section class="pg is-right">
    {runhead(22, "The Theorem", 3)}
    {H("The Theorem, and the Distance to One Half")}
    {SUB("Two bounds and a product rule give a limit. The limit lies in a window whose floor is one half.")}
    <p><b>Statement.</b> For <i>a</i> &#8805; 2, (&#189;)<sup><i>a</i></sup> &#8804; <i>M</i><sub><i>a</i></sub> &#8804; (22/63)(11/21)<sup><i>a</i>&#8722;2</sup>. For all <i>a</i>, <i>b</i> &#8805; 1, <i>M</i><sub><i>a</i>+<i>b</i></sub> &#8804; <i>M</i><sub><i>a</i></sub> <i>M</i><sub><i>b</i></sub>. Hence log <i>M</i><sub><i>a</i></sub> is subadditive, and by Fekete&#8217;s lemma the limit &#955; = lim <i>M</i><sub><i>a</i></sub><sup>1/<i>a</i></sup> exists and equals the infimum of <i>M</i><sub><i>a</i></sub><sup>1/<i>a</i></sup>. The window then gives &#189; &#8804; &#955; &#8804; 11/21. <b>Status:</b> the two modules carrying the window and the product rule with the limit were compiled in public CI, runs 44 and 47, both read here.</p>
    <p><b>What it does not say.</b> It does not say &#955; = &#189;, and it does not rule out any value in the window. Because &#955; is the infimum, every entry of the last column below is an upper bound on it, and none of them yet beats 11/21 &#8776; 0.5238. They are all larger, and they fall, as a sequence converging to something at most 0.5238 should.</p>
    <div style="overflow-x:auto;"><table class="led">
      <tr><th>a</th><th>states 3<sup>a</sup></th><th>(&#189;)<sup>a</sup></th><th><i>M</i><sub>a</sub> (computed)</th><th>upper window</th><th><i>M</i><sub>a</sub><sup>1/a</sup></th></tr>
      {rows}
    </table></div>
    <p style="font-size:11px;color:#3a3a40;">Table 1. Values of <i>M</i><sub>a</sub> computed for this issue by floating-point power iteration (evidence class: numerical). Upper window is (22/63)(11/21)<sup>a&#8722;2</sup>; at a = 2 it equals <i>M</i><sub>2</sub> to the six places shown.</p>
    {K("Try it")}
    <div id="rw" style="border:1px solid #16161a;background:#fbfbf8;padding:10px 12px;">
      <label style="font-size:11.5px;">Level <i>a</i>: <input id="rw-a" type="range" min="1" max="7" value="3" style="vertical-align:middle;width:55%;"> <b id="rw-av">3</b></label>
      <div id="rw-out" style="font-family:'Courier New',monospace;font-size:11.5px;line-height:1.6;margin:6px 0;"></div>
      <svg id="rw-svg" viewBox="0 0 520 190" role="img" aria-label="Chart on a logarithmic scale of the lower window, the computed M_a, and the upper window against the level a" style="width:100%;max-width:520px;height:auto;display:block;"></svg>
      <div style="font-size:10.5px;color:#3a3a40;font-style:italic;">Figure 2. Logarithmic vertical scale. Lower line: (&#189;)<sup>a</sup>. Upper line: the proved upper window. Dots: computed <i>M</i><sub>a</sub> (numerical). The selected level is marked.</div>
    </div>
    <script>
    (function(){{
      var M=[{",".join(str(m) for m in MA)}];
      var s=document.getElementById('rw-a'),o=document.getElementById('rw-out'),v=document.getElementById('rw-av'),svg=document.getElementById('rw-svg');
      var ns='http://www.w3.org/2000/svg';
      function lo(a){{return Math.pow(.5,a);}} function hi(a){{return a<2?1:(22/63)*Math.pow(11/21,a-2);}}
      var X0=44,X1=500,Y0=14,Y1=164,LMIN=Math.log(.005),LMAX=Math.log(1);
      function X(a){{return X0+(X1-X0)*(a-1)/6;}} function Y(p){{return Y1-(Y1-Y0)*(Math.log(p)-LMIN)/(LMAX-LMIN);}}
      function el(t,at,tx){{var e=document.createElementNS(ns,t);for(var k in at)e.setAttribute(k,at[k]);if(tx)e.textContent=tx;svg.appendChild(e);return e;}}
      function draw(a){{
        while(svg.firstChild)svg.removeChild(svg.firstChild);
        el('line',{{x1:X0,y1:Y1,x2:X1,y2:Y1,stroke:'currentColor','stroke-width':.8}});
        el('line',{{x1:X0,y1:Y0,x2:X0,y2:Y1,stroke:'currentColor','stroke-width':.8}});
        [1,.1,.01].forEach(function(p){{el('line',{{x1:X0-3,y1:Y(p),x2:X0,y2:Y(p),stroke:'currentColor'}});el('text',{{x:X0-6,y:Y(p)+3,'text-anchor':'end','font-size':9,fill:'currentColor'}},String(p));}});
        for(var i=1;i<=7;i++)el('text',{{x:X(i),y:Y1+13,'text-anchor':'middle','font-size':9,fill:'currentColor'}},String(i));
        el('text',{{x:(X0+X1)/2,y:186,'text-anchor':'middle','font-size':9,fill:'currentColor'}},'level a');
        var pl='',ph='';for(var i=1;i<=7;i++){{pl+=(i>1?' ':'')+X(i)+','+Y(lo(i));ph+=(i>1?' ':'')+X(i)+','+Y(hi(i));}}
        el('polyline',{{points:pl,fill:'none',stroke:'currentColor','stroke-width':1,'stroke-dasharray':'4 3'}});
        el('polyline',{{points:ph,fill:'none',stroke:'currentColor','stroke-width':1}});
        for(var i=1;i<=7;i++)el('circle',{{cx:X(i),cy:Y(M[i-1]),r:i===a?4.5:2.6,fill:i===a?'currentColor':'none',stroke:'currentColor'}});
        el('line',{{x1:X(a),y1:Y0,x2:X(a),y2:Y1,stroke:'currentColor','stroke-width':.5,'stroke-dasharray':'2 3'}});
      }}
      function upd(){{var a=+s.value;v.textContent=a;var m=M[a-1];
        o.innerHTML='3^'+a+' = '+Math.pow(3,a)+' states<br>lower (1/2)^a = '+lo(a).toFixed(6)+'<br>M_a (computed) = '+m.toFixed(6)+'<br>upper window = '+(a<2?'n/a (window starts at a = 2)':hi(a).toFixed(6))+'<br>M_a^(1/a) = '+Math.pow(m,1/a).toFixed(4)+'  (upper bound on lambda; 11/21 = 0.5238)';
        draw(a);}}
      s.addEventListener('input',upd);upd();
    }})();
    </script>
    {K("References")}
    <p style="font-size:11px;">M. Fekete, &#8220;&#220;ber die Verteilung der Wurzeln bei gewissen algebraischen Gleichungen mit ganzzahligen Koeffizienten,&#8221; <i>Mathematische Zeitschrift</i> 17 (1923), for the subadditive lemma. J. C. Lagarias, &#8220;The 3<i>x</i>+1 problem and its generalizations,&#8221; <i>American Mathematical Monthly</i> 92 (1985), 3&#8211;23, for the shortened map and the survey. Both are cited from the standard literature and were not re-opened for this issue. The Lean statements: <a href="{REPO}">Collatz repository</a>, modules RateSandwich and Submultiplicative.</p>
  </section>''')

    P.append(f'''<section class="pg is-right">
    {runhead(22, "When Green Means Failure", 4)}
    {H("When Green Means Failure")}
    {SUB("A report that three probes had passed was relayed to this desk on 19 December. The run page said they had failed. The record keeps both.")}
    {K("What was reported, and what the page said", 6)}
    <p>The repository&#8217;s workflow compiles each Lean module and then prints a summary that lists, for the modules allowed to fail as drafts, which built and which did not. The workflow as a whole is marked <b>Success</b> even when a draft fails, so a reader who stops at the mark learns nothing about the drafts. A summary relayed to this desk said that the probes for third-order certificates of size five, six and seven had passed with build times of a few seconds, and that the next step could proceed. This desk opened <a href="{RUN48}">run 50518796651</a>, on commit 41e2a71, and read the summary itself. Submultiplicative, and the probes for sizes three and four, were clean. The probes for five, six and seven were not: each stopped with &#8220;maximum recursion depth has been reached.&#8221; Nothing downstream was run on the relayed claim. The error was reported back the same day, and its author checked the run and retracted the earlier report.</p>
    <div class="pull">The mark said Success because failure was permitted. The summary underneath said which modules failed. The page that matters is the second one.</div>
    {K("What the failure is, and is not")}
    <p>It is a resource limit in the compiler&#8217;s kernel, hit while it evaluated a decision over a table of residue classes by repeated list lookup. It is not a finding that any certificate is wrong; the arithmetic of the certificates was checked separately, in exact integers, by a script and a second mirror of the same inequality. The fix being tried is a locally raised recursion limit, keeping the plain decision procedure and the standard-axioms rule, and avoiding repeated linear indexing. That change has been committed locally and <b>has not been compiled</b>; the first public build of it is still to come. The failed run is kept in the repository as a history record, not overwritten.</p>
    {K("The unfinished half")}
    <div style="overflow-x:auto;"><table class="led">
      <tr><th>size <i>j</i></th><th>rate bound from the certificate</th><th>state</th></tr>
      <tr><td class="num">2</td><td class="num">0.523809524 (= 11/21)</td><td>the proved window&#8217;s upper end</td></tr>
      <tr><td class="num">3</td><td class="num">0.508895985</td><td>probe compiled; end-to-end module drafted, not compiled</td></tr>
      <tr><td class="num">4</td><td class="num">0.504655451</td><td>probe compiled; end-to-end module drafted, not compiled</td></tr>
      <tr><td class="num">5&#8211;7</td><td class="num">0.503291699, 0.501410545, 0.500723908</td><td>probes failed in run 50518796651; retry drafted, untested</td></tr>
      <tr><td class="num">8&#8211;11</td><td class="num">0.500565759 &#8230; 0.500210795</td><td>numbers generated; no Lean module; size 11 has 118,098 unit classes</td></tr>
    </table></div>
    <p style="font-size:11px;color:#3a3a40;">Table 2. Certificate sizes and their numerical rate bounds, from the repository&#8217;s exact-integer generator. <b>None of the rates below 11/21 is an established result</b> until the bridge theorem and the data modules have compiled and had their axioms printed. A &#8220;probe&#8221; checks the finite inequality over the table; it does not by itself prove anything about &#955;.</p>
  </section>''')

    P.append(f'''<section class="pg is-right">
    {runhead(22, "Corrections and the Open Desk", 5)}
    {H("Corrections, Evidence Classes, and What Is Still Unchecked")}
    {SUB("Every claim in this issue carries one of six classes. A claim without one should be read as unclassified.")}
    {K("Corrections", 6)}
    <p><b>A relayed continuous-integration report</b> (19 December) said probes for sizes five to seven passed. They failed (Page 4). Corrected the same day; the failure record is kept.</p>
    <p><b>The serial&#8217;s issue date.</b> This desk&#8217;s notes had No. 21 on 19 December; the file in the repository is dated 12 December and carries Part 15, so this issue carries Part 16. Corrected 19 December.</p>
    {K("Evidence classes used in this issue")}
    <div style="overflow-x:auto;"><table class="led">
      <tr><th>class</th><th>meaning</th><th>examples here</th></tr>
      <tr><td><b>CI-compiled</b></td><td>accepted by the Lean kernel in public CI; axiom print read</td><td>window on <i>M</i><sub>a</sub>; product rule; limit &#955;</td></tr>
      <tr><td><b>Recorded</b></td><td>stated as proved in the repository register; compile receipt not re-read here</td><td>existence, uniqueness and consistency of &#960;</td></tr>
      <tr><td><b>Numerical</b></td><td>floating-point or finite computation; not a proof</td><td>Table 1; the rates below 11/21</td></tr>
      <tr><td><b>Draft, untested</b></td><td>Lean written, never compiled</td><td>the bridge, the size-3 and size-4 modules, the retry of the probes</td></tr>
      <tr><td><b>Open</b></td><td>unresolved</td><td>&#955; = &#189;</td></tr>
      <tr><td><b>Cited</b></td><td>from the literature, not re-read for this issue</td><td>Fekete, Lagarias</td></tr>
    </table></div>
    {K("Verification ledger")}
    <p>Checked for this issue: both run pages read directly (run 44 and run 50518796651; run 47 in the same session); the seven values of <i>M</i><sub>a</sub> recomputed and compared with the window; the table of certificate rates compared with the repository&#8217;s generator output; the serial text compared word for word with its source file by the build script. Not checked: any compile of the draft modules; any independent human review of the Lean statements against the mathematics.</p>
    {K("The open desk")}
    <p><b>&#955; = &#189;.</b> Whether the rate equals one half. <span style="color:#8a2f2f;">open</span> &#160; <b>The bridge.</b> A compiled proof that a certificate of any size implies the stated rate bound. <span style="color:#8a2f2f;">draft, untested</span> &#160; <b>Kernel cost.</b> Whether the largest certificates can be checked at all in public CI, or must be split into independent blocks. <span style="color:#8a2f2f;">open</span> &#160; <b>Independent review</b> of the statements against their names, in the manner of No. 21&#8217;s page 4. <span style="color:#8a2f2f;">not started</span></p>
    {PT("Sources for this issue: the Collatz repository and the two CI run pages named above; the serial&#8217;s source files in the author&#8217;s working copy; the numerical checks run for this issue. No secondhand news summary is relied on, and no relayed summary is relied on without reading the page it describes.")}
    {inst_note()}
  </section>''')
    return P

# ------------------------------------------------------------------ vol 23
ORBIT_WIDGET = '''<div style="border:1px solid #16161a;background:#fbfbf8;padding:10px 12px;">
      <label style="font-size:11.5px;">Start <i>n</i>: <input id="ob-n" type="text" inputmode="numeric" value="27" style="width:9em;border:1px solid #16161a;padding:3px 5px;font-family:inherit;background:#fff;"></label>
      <button id="ob-go" style="border:1px solid #16161a;background:#16161a;color:#fff;font-family:inherit;font-size:10px;letter-spacing:.07em;text-transform:uppercase;padding:4px 10px;cursor:pointer;">Run</button>
      <div id="ob-out" style="font-family:'Courier New',monospace;font-size:11.5px;line-height:1.55;margin:6px 0;min-height:3.2em;"></div>
      <svg id="ob-svg" viewBox="0 0 520 150" role="img" aria-label="Orbit of the starting number under the shortened Collatz map, plotted on a logarithmic scale" style="width:100%;max-width:520px;height:auto;display:block;"></svg>
      <div style="font-size:10.5px;color:#3a3a40;font-style:italic;">Figure 1. Orbit under <i>T</i>(<i>n</i>) = <i>n</i>/2 (even), (3<i>n</i>+1)/2 (odd), until it reaches 1; logarithmic scale; exact integers, no floating point in the orbit.</div>
    </div>
    <script>
    (function(){
      var inp=document.getElementById('ob-n'),out=document.getElementById('ob-out'),svg=document.getElementById('ob-svg'),ns='http://www.w3.org/2000/svg';
      function el(t,a){var e=document.createElementNS(ns,t);for(var k in a)e.setAttribute(k,a[k]);svg.appendChild(e);return e;}
      function lg(b){var s=b.toString();return (s.length-1)*Math.LN10+Math.log(parseFloat(s.slice(0,15)+'e-'+(s.slice(0,15).length-1)));}
      function run(){
        while(svg.firstChild)svg.removeChild(svg.firstChild);
        var t=inp.value.trim();
        if(!/^[0-9]{1,30}$/.test(t)||BigInt(t)<1n){out.textContent='Enter a positive whole number of up to 30 digits.';return;}
        var n=BigInt(t),steps=0,odd=0,mx=n,path=[n],cap=100000;
        while(n!==1n&&steps<cap){if(n%2n===0n)n=n/2n;else{n=(3n*n+1n)/2n;odd++;}steps++;if(n>mx)mx=n;path.push(n);}
        if(n!==1n){out.textContent='Stopped after '+cap+' steps without reaching 1; nothing is claimed.';return;}
        out.innerHTML='steps to 1: '+steps+'  (odd steps: '+odd+', even steps: '+(steps-odd)+')<br>highest value: '+mx.toString();
        var L=path.map(function(b){return lg(b);}),top=Math.max.apply(null,L)||1,W=500,H=130,X0=14,Y0=10;
        el('line',{x1:X0,y1:Y0+H,x2:X0+W,y2:Y0+H,stroke:'currentColor','stroke-width':.8});
        var pts=L.map(function(v,i){return (X0+W*i/Math.max(1,L.length-1)).toFixed(1)+','+(Y0+H-(H*Math.max(v,0)/top)).toFixed(1);}).join(' ');
        el('polyline',{points:pts,fill:'none',stroke:'currentColor','stroke-width':1});
      }
      document.getElementById('ob-go').addEventListener('click',run);
      inp.addEventListener('keydown',function(e){if(e.key==='Enter')run();});
      run();
    })();
    </script>'''

def pages23(has_part=True):
    P = []
    P.append(f'''<section class="pg is-active">
    <div style="display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:10px;padding-bottom:6px;">
      <div style="border:1px solid #16161a;padding:5px 8px;font-size:9px;max-width:158px;"><b style="font-size:8px;">THE MOTTO</b><br><span style="font-style:italic;">&#8220;i, the rotation; o, the point it turns about.&#8221;</span></div>
      <div style="text-align:center;" class="kick">Vol. &#937; &#183; No. 23<br>The Generative Science Journal</div>
      <div style="text-align:right;" class="kick">Newark, N.J.<br>Free &#183; CC BY 4.0<br><a href="vol22.html" style="color:#16161a;">&#8592; No. 22</a> &#183; No. 23 (latest)</div>
    </div>
    <div style="text-align:center;border-top:1px solid #16161a;border-bottom:1px solid #16161a;padding:8px 0 6px;"><div style="font-family:'UnifrakturMaguntia',serif;font-size:clamp(34px,7vw,60px);line-height:1;">Imaginary Origin</div></div>
    <div style="display:flex;justify-content:space-between;align-items:center;font-size:9.5px;text-transform:uppercase;letter-spacing:.06em;color:#3a3a40;border-bottom:1px solid #16161a;padding:4px 1px;"><span>Saturday, December 26, 2026</span><span style="text-transform:none;font-size:12px;">emblem: <span class="emblem">$g^{{23}}$</span></span><span>Morning Edition</span></div>
    <div class="kick" style="text-align:center;padding:3px 0 0;">ISSN 3144-6787 (Online) &#183; assigned by the U.S. ISSN Center, Library of Congress &#183; published by G6 LLC</div>
    <div class="lead" style="display:grid;grid-template-columns:2fr 1fr;gap:16px;margin-top:14px;">
      <div style="border-right:1px solid #d0d0c8;padding-right:16px;">
        <div class="kick" style="margin-bottom:4px;">Editorial</div>
        <div class="hd" style="font-size:clamp(22px,3.6vw,30px);">What a Checked Fact Costs</div>
        <div style="font-size:12px;color:#3a3a40;font-style:italic;margin:5px 0 9px;padding-bottom:8px;border-bottom:1px solid #d0d0c8;">Last week this journal reported a rate trapped in a window. This week it asks what it costs to turn a finite check into a fact, and why the answer is sometimes: more than the machine will give.</div>
        <p>Economists distinguish a good that costs little to copy from one that is expensive to certify. A theorem is both: once proved it can be shared freely, but the price of a proof that a machine accepts is paid up front, and it does not scale with the importance of the result. The Collatz programme gave this issue a clean example. A certificate of size three has a few dozen residue classes and a Lean module of modest size, and its finite check compiled in public continuous integration. The certificate of size eleven has 118,098 residue classes, and its arrays alone would make a source file of megabyte scale. Between those two sits the kernel, which evaluates such a check by plain decision and has a recursion limit.</p>
        <p>The programme&#8217;s response is not to loosen the check. It is to raise the limit locally, to avoid repeated linear lookups, and, if that is not enough, to split a large certificate into independent blocks that are each checked and then combined. All three are changes in the cost of checking and none touches the mathematics, which is why the mathematics is stated, on {jump(3,"Page 4")}, in a form that says exactly what a compiled bridge would and would not prove. As this issue went to print the bridge was a draft that had not been compiled, and the rates below 11/21 had not been established.</p>
        <div class="pull">The price of a checked fact is paid in the compiler&#8217;s currency, not the author&#8217;s. A claim that cannot yet be checked at that price is still a claim.</div>
        <p>The rest of the issue is the same discipline applied to other things. {jump(1,"Page 2")} introduces the illustrated book of the whole programme and an orbit explorer; {jump(2,"Page 3")} records how this journal deals with two outside relationships and with claims it has not verified; {jump(4,"Page 5")} has corrections and an open invitation. The Reading Room, {jump(5,"Page 6")}, carries Part 17 of the serial.</p>
      </div>
      <div>
        <div class="kick" style="border-bottom:1px solid #16161a;padding-bottom:3px;margin-bottom:7px;">The one number to carry</div>
        <p style="font-size:11.5px;">118,098. The number of unit residue classes in the size-11 certificate, whose rate bound is about 0.5002. It is a size, not a result.</p>
        <div class="stat" style="margin-top:9px;">
          <span class="kick">The status ledger for this issue</span>
          <div style="font-family:'Courier New',monospace;font-size:11.5px;line-height:1.55;">window on M_a, limit<br>&nbsp;&nbsp;compiled in CI<br>bridge theorem<br>&nbsp;&nbsp;draft, untested<br>size 11 certificate<br>&nbsp;&nbsp;numbers only<br>the 33-chapter book<br>&nbsp;&nbsp;local, unpublished<br>outside claims<br>&nbsp;&nbsp;unverified</div>
          <span class="kick">As printed 19 December</span>
        </div>
        <p style="font-size:11px;color:#3a3a40;margin-top:9px;">The source: the <a href="{REPO}">Collatz repository</a>. If a later build changes any line of this ledger, the change is a correction to this issue and is dated on {jump(4,"Page 5")}.</p>
      </div>
    </div>
  </section>''')

    P.append(f'''<section class="pg is-right">
    {runhead(23, "From the Opus", 2)}
    {H("From the Opus: The Programme as an Illustrated Book")}
    {SUB("Thirty-three chapters in eight parts, generated from the programme&#8217;s own Markdown files, with a reading mode that can be switched back to the plain text.")}
    <p>The Collatz programme has grown into thirty-three chapters, from the early work on spectral and nodal geometry to the rate theorem and its certificates. They have been set as an illustrated HTML book for reading in order, with Chapter H.2 as the overview. The book is generated from the Markdown originals, which are preserved, and carries a table of contents, previous and next links, light and dark themes, and an orbit explorer. At this printing it exists on the author&#8217;s machine and in a local publication branch, <b>not yet published</b>, so this page links to nothing there; an announcement will say when it is.</p>
    {K("What the typesetting does, and what it cannot")}
    <p>Mathematics in the book is set through a reversible step: 2,313 expressions are wrapped so that a toggle returns each to exactly the characters in the source. The build fails unless removing the typesetting reproduces the original text. That guarantees nothing was lost or changed in transit. It does <b>not</b> guarantee that each displayed expression is mathematically right, which is a separate reading that has been done only by eye and by the programme&#8217;s own verifier scripts. The first is a property of the tool; the second is a claim about the content, and the content carries its own evidence classes.</p>
    {K("An orbit explorer", 8)}
    <p>The page below is a small version of the book&#8217;s explorer, for the shortened map used throughout the programme. It uses exact integers. Two checks against known orbits: 27 reaches 1 in 70 steps, 41 of them odd; 97 reaches 1 in 75 steps, 43 of them odd.</p>
    {ORBIT_WIDGET}
    <div class="pt"><p><b>Read it for what it shows.</b> The explorer follows one orbit at a time. It illustrates the map, and nothing it displays is evidence about whether every start reaches 1.</p></div>
  </section>''')

    P.append(f'''<section class="pg is-right">
    {runhead(23, "Two Relationships, Held Carefully", 3)}
    {H("Reciprocal Verification, and Claims Held at Arm&#8217;s Length")}
    {SUB("What this journal says about the people it checks with, and about claims that reach it from outside.")}
    {K("Reciprocal verification", 6)}
    <p>Dan Hawkley develops RLT at formalize.now; the public repository is <a href="https://github.com/thinkthoughts/rlt">thinkthoughts/rlt</a>. He and this desk are collaborators in reciprocal mathematical verification: each side reads and tries to break the other&#8217;s statements, including this programme&#8217;s Euler 1747 deposit and his RLT-FRO work. There is no commercial agreement between him and G6 LLC, he is not an employee, partner or co-author of anything printed here, and nothing on these pages should be read as his endorsement. Each side respects the other&#8217;s publication restrictions, and for that reason <b>no finding from the exchange is published in this issue</b>. When something is agreed, it will be printed with his agreement and not before.</p>
    {K("Outside claims, and where they are kept")}
    <p>Claims about results of the Selberg type, about the ABC conjecture and about the Riemann hypothesis have reached the programme&#8217;s workspace from outside. They are kept in a separate area marked <b>unverified</b>. This desk has not checked them and has not been able to; none is an established result; none is in the evidence ledger of this or any earlier issue. Stating that a claim exists, as No. 21 did for another laboratory&#8217;s VP versus VNP posting, is a record that it was made, not a judgement that it is right.</p>
    <div class="pt"><p><b>Rule used on both.</b> A relationship is described by what is agreed and what is not. A claim is described by who made it, what it says, and what has been read and run by this desk. If any of those three cannot be stated, the entry is not printed.</p></div>
    {K("What the draft bridge says, read against its name")}
    <p>The draft theorem <code>rate_limit_of_nat_certificate</code> takes a table of natural-number weights on the residue classes of a certain period, with a local inequality at each class, positivity of the weights on units, and two numerical bounds, and concludes that &#955; &#8804; &#961; for the stated &#961;. <b>Named:</b> a rate limit from a certificate. <b>Hypotheses:</b> the table, the local inequality, positivity, a bound on the largest weight. <b>Would prove, if compiled:</b> the stated inequality, from those hypotheses and nothing else. <b>Does not say:</b> that any particular table satisfies the hypotheses; the data modules for sizes three and four are separate drafts. <b>Status:</b> never compiled.</p>
  </section>''')

    P.append(f'''<section class="pg is-right">
    {runhead(23, "Statements Against Names", 4)}
    {H("Reading the Price List: Which Checks Have Run")}
    {SUB("A short account of what each module has been through, and what is still waiting to be asked of the compiler.")}
    <div style="overflow-x:auto;"><table class="led">
      <tr><th>module</th><th>what it states</th><th>state at printing</th></tr>
      <tr><td>RateSandwich</td><td>the window on <i>M</i><sub>a</sub></td><td>CI-compiled (run 44), clean</td></tr>
      <tr><td>Submultiplicative</td><td>product rule; the limit &#955; and its bounds</td><td>CI-compiled (run 47), clean</td></tr>
      <tr><td>LocalCertificate</td><td>local comparison principle</td><td>CI-compiled (run 47), clean</td></tr>
      <tr><td>LocalProbeJ3, J4</td><td>finite inequality over sizes 3 and 4</td><td>CI-compiled (run 47), clean</td></tr>
      <tr><td>LocalProbeJ5, J6, J7</td><td>same, sizes 5 to 7</td><td>failed, run 50518796651, recursion depth; retry drafted</td></tr>
      <tr><td>GeneralCertificate</td><td>the bridge</td><td>draft, never compiled</td></tr>
      <tr><td>CertificateJ3, J4</td><td>end-to-end rates 0.5089, 0.5047</td><td>draft, never compiled</td></tr>
    </table></div>
    <p style="font-size:11px;color:#3a3a40;">Table 1. States as recorded in the repository&#8217;s records on 19 December 2026. &#8220;Clean&#8221; means the CI summary shows no <code>sorry</code> and only standard axioms for the listed declarations; this desk read the summaries.</p>
    <p>Two features of this table matter more than any single row. First, it separates three different things a green mark can mean: a module compiled, its axioms were audited, and its statement says what its name promises. This table reports the first two for the rows marked clean; the third is a reading done by a person, and is partial. Second, the failed rows are in the table. A ledger that lists only successes is a brochure.</p>
    <div class="pt"><p><b>What would change the table.</b> A public build of the retry for sizes five to seven; a first compile of the bridge; the data modules for sizes three and four. Each result, pass or fail, will be printed as a dated correction here and in the next issue&#8217;s ledger.</p></div>
  </section>''')

    P.append(f'''<section class="pg is-right">
    {runhead(23, "Corrections and an Invitation", 5)}
    {H("Corrections, the Open Desk, and an Invitation")}
    {SUB("The same classes as No. 22 apply: CI-compiled, recorded, numerical, draft untested, open, cited.")}
    {K("Corrections", 6)}
    <p>None to No. 22 at printing. The two corrections in that issue stand as printed. Any change to the bridge, the probes or the certificates after 19 December will be added here with its date.</p>
    {K("The open desk")}
    <p><b>The bridge and the data modules</b> need their first compile. <span style="color:#8a2f2f;">draft, untested</span> &#160; <b>The probes</b> for sizes five to seven need a public build with the raised recursion limit. <span style="color:#8a2f2f;">untested</span> &#160; <b>Larger certificates</b> need a block design. <span style="color:#8a2f2f;">not started</span> &#160; <b>The book</b> needs its mathematical content read, not only its typesetting round-trip. <span style="color:#8a2f2f;">in progress</span> &#160; <b>The outside claims</b> need independent readers. <span style="color:#8a2f2f;">not started here</span></p>
    {K("An invitation: study with artificial intelligence")}
    <p>You choose what you want to learn. Artificial intelligence can be your study partner, helping you understand concepts, explore ideas, develop projects and learn at your own pace. G6 LLC wants this opportunity to be accessible also to students who cannot pay for individual professional guidance. Taking part in the AI-assisted collaborative study initiative is free; third-party AI providers may have their own charges. How to take part is on the <a href="https://totogt.github.io/LEGAL/">LEGAL</a> page.</p>
    <p>For readers dreaming of studying in the United States, LEGAL now starts from the journey, not from a form. Choose what to study; find an institution authorised to enrol international students (the official <a href="https://studyinthestates.dhs.gov/school-search">school search</a> is the place to begin); contact its international admissions office about requirements, deadlines, tuition, scholarships, documents and proof of funds; apply for admission. After acceptance, an authorised school issues Form I-20 for F-1 or M-1 programmes, and in J-1 exchanges the programme sponsor issues the DS-2019. Only then comes the visa application: check the applicable fees, organise the documents, complete the DS-160 and follow the consulate&#8217;s instructions, remembering that order and details can vary by consulate. The free AI4 Immigration preparation tool, a demonstration that uses fictitious data only, is one step on that road, and studying with AI is another. Many international students need a student visa, but official exceptions exist; the <a href="https://travel.state.gov/content/travel/en/us-visas/study/student-visa.html">US Department of State</a> is the official source.</p>
    <p>Dr. Fernanda Nogueira Grossi Maia, a lawyer in Belo Horizonte, Minas Gerais, has her own professional practice, shown on LEGAL within the scope of the profile she approved; <a href="https://totogt.github.io/LEGAL/fernanda/">her page</a> says what that is. Her presence there is not an endorsement of the mathematics printed here, and nothing in this issue speaks for her.</p>
    <div class="pt"><p><b>Three things kept apart.</b> <b>AI4 Immigration</b> is free to use at this point; government and institutional fees are separate. <b>AI-assisted collaborative study</b> is free to join, with the caveat on third-party AI providers above. <b>Professional services</b> are different: Pablo Grossi&#8217;s personal consulting and Dr. Fernanda&#8217;s legal services are independently contracted and charged, and this issue does not offer Pablo&#8217;s personal instruction, availability or mentorship free of charge. His published materials, by contrast, are free to read online; what is charged is his personal time, not access to the materials. The aim is to widen access to intelligence without giving away human professional labour. The study is educational collaboration, not legal service, and creates no lawyer-client relationship. It is also not a visa route: many international students need a student visa, but official exceptions exist (the <a href="https://travel.state.gov/content/travel/en/us-visas/study/student-visa.html">US Department of State</a> is the official source), and nothing here grants a visa, admission or immigration status. This is an invitation to learn, not an invitation to invest.</p></div>
    {PT("Sources for this issue: the Collatz repository and the run pages named in No. 22 and in this issue; the serial&#8217;s source files in the author&#8217;s working copy. Nothing in this issue was taken from an unread source.")}
    {inst_note()}
  </section>''')
    return P

# ------------------------------------------------------------------ assemble
def head(n, title, desc):
    h = V21[:V21.index("<body>")]
    h = re.sub(r"<title>.*?</title>", f"<title>Imaginary Origin &#8212; The Generative Science Journal &#8212; Vol. &#937; No. {n} &#8212; {title}</title>", h, count=1, flags=re.S)
    h = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">', h, count=1, flags=re.S)
    return h

def tail(n, prev_n, prev_title, title, nxt):
    t = V21[V21.index('<div class="nav">'):]
    chain = f'<a href="vol{prev_n}.html">&#8592; No. {prev_n}</a> &#183; <span style="font-style:italic;color:#3a3a40;">{prev_title}</span> &#183; No. {n} &#183; <span style="font-style:italic;color:#3a3a40;">{title}</span> &#183; '
    if nxt:
        chain += f'<a href="vol{n+1}.html">No. {n+1} &#8594;</a> &#183; '
    chain += '<span style="font-style:italic;color:#3a3a40;">' + ("the full run is listed on" if nxt else "Latest issue &#183; the full run is listed on") + '</span> '
    i = t.index('<a href="vol20.html">')
    j = t.index('<a href="index.html">No. 2</a>')
    t = t[:i] + chain + t[j:]
    t = t.replace("Vol. &#937; No. 21", f"Vol. &#937; No. {n}")
    t = t.replace('data-source="Imaginary Origin No. 21"', f'data-source="Imaginary Origin No. {n}"')
    return t

def assemble(n):
    if n == 22:
        desc = ("Vol. &#937; No. 22, 19 December 2026. The Collatz stationary law on the ternary tower: a rate trapped between one half and 11/21 by a compiled proof, "
                "the distance to one half, a continuous-integration report that hid failures and its correction, evidence classes, and Part 16 of the Reading Room serial.")
        pages = pages22() + [page6(22, 16, "December 19, 2026")]
        title, prev_n, prev_t, nxt = T22, 21, T21, HAS_NEXT
    else:
        desc = ("Vol. &#937; No. 23, 26 December 2026. What a checked fact costs: certificates, kernel limits and what remains a draft; the illustrated 33-chapter Collatz book with an orbit explorer; "
                "reciprocal verification and unverified outside claims, held at arm&#8217;s length; an invitation; and Part 17 of the Reading Room serial.")
        pages = pages23() + [page6(23, 17, "December 26, 2026")]
        title, prev_n, prev_t, nxt = T23, 22, T22, False
    body = "\n".join(pages)
    if n == 22:
        topnav = ('<a href="vol21.html" style="color:#16161a;">&#8592; No. 21</a> &#183; ' +
                  ('No. 22 &#183; <a href="vol23.html" style="color:#16161a;">No. 23 &#8594;</a>' if HAS_NEXT else 'No. 22 (latest)'))
        body = body.replace("@@TOPNAV22@@", topnav)
    out = head(n, re.sub("&#8217;", "\u2019", title).replace("&#8217;", "\u2019"), desc)
    out += "<body>\n\n<div class=\"stage\"><div class=\"pgs\" id=\"pgs\">\n\n" + body + "\n\n</div>\n"
    out += tail(n, prev_n, prev_t, title, nxt)
    # "Filed since" additions
    add22 = ('<br>\n  <a href="https://github.com/TOTOGT/Collatz-Spectral-Geometry">Collatz-Spectral-Geometry</a> &#8212; the stationary law on the ternary tower, the window on <i>M</i><sub>a</sub>, the product rule and the rate limit '
             '&#955; &#8712; [&#189;, 11/21], compiled in CI (runs 44 and 47); the failed probes of run 50518796651 kept as a history record. Added with No.&#8202;22.<br>\n')
    add23 = ('  Collatz programme, illustrated book (33 chapters) &#8212; generated from the Markdown originals; local, not yet published. Added with No.&#8202;23.<br>\n')
    marker = "</div>\n</body>"
    adds = add22 + (add23 if n == 23 else "")
    k = out.rindex(marker)
    out = out[:k] + adds + out[k:]
    return out

HAS_NEXT = True

if __name__ == "__main__":
    which = sys.argv[1:] or ["22", "23"]
    if "--no-next" in which:
        HAS_NEXT = False; which.remove("--no-next")
    for w in which:
        n = int(w)
        (HERE / f"vol{n}.html").write_text(assemble(n), encoding="utf-8")
        print("wrote", f"vol{n}.html")
