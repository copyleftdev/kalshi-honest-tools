#!/usr/bin/env python3
"""Generate the Oddly Exact — Honest Kalshi Tools static site into public/.
DRY: one shell + per-page bodies. No secrets, no edge logic (see CONTRIBUTING.md).
Fee math is exact and mirrored by tests/test_fee.py."""
import os, json
ROOT = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(ROOT, "docs")
REF = "https://kalshi.com/r/b01578a7-ae25-4fe8-9fa5-07d8f1c4064e"

CSS = """
:root{
  --bg:#FBFAF7; --ink:#15171C; --muted:#5B6069; --faint:#8A8F98;
  --line:#E7E3DA; --card:#FFFFFF; --accent:#0E7A57; --deep:#0A5C41; --gold:#B88314;
  --max:1040px;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);
  font:16px/1.6 -apple-system,"Segoe UI",Inter,Roboto,Helvetica,Arial,sans-serif;
  -webkit-font-smoothing:antialiased}
.accentbar{height:4px;background:linear-gradient(90deg,var(--accent),#2BB488 60%,var(--gold))}
.wrap{max-width:var(--max);margin:0 auto;padding:0 22px}
a{color:var(--deep);text-decoration:none}
a:hover{text-decoration:underline}
header.site{display:flex;align-items:center;justify-content:space-between;padding:18px 0;border-bottom:1px solid var(--line)}
.brand{font-weight:800;letter-spacing:-.3px;font-size:18px;color:var(--ink)}
.brand .dot{color:var(--accent)}
nav a{color:var(--muted);font-size:14px;font-weight:600;margin-left:20px}
nav a:hover{color:var(--ink);text-decoration:none}
.hero{padding:64px 0 36px}
.eyebrow{color:var(--accent);font-weight:700;letter-spacing:2px;text-transform:uppercase;font-size:12px;margin:0 0 14px}
h1{font-size:clamp(30px,5vw,46px);line-height:1.05;letter-spacing:-1px;margin:0;font-weight:800}
h1 em{font-style:normal;color:var(--accent)}
.sub{font-size:19px;color:#30343B;max-width:640px;margin:20px 0 0}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;padding:30px 0 10px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px;display:block;transition:transform .12s,box-shadow .12s}
.card:hover{transform:translateY(-2px);box-shadow:0 8px 28px rgba(14,122,87,.10);text-decoration:none}
.card h3{margin:0 0 8px;font-size:18px;color:var(--ink)}
.card p{margin:0;color:var(--muted);font-size:14.5px}
.card .go{display:inline-block;margin-top:14px;color:var(--deep);font-weight:700;font-size:14px}
section.page{padding:40px 0}
h2{font-size:26px;letter-spacing:-.4px;margin:34px 0 10px}
h3.s{font-size:18px;margin:22px 0 6px}
p.lead{font-size:18px;color:#30343B}
.tool{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:24px;margin:22px 0}
label{display:block;font-size:13px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.6px;margin:0 0 6px}
.row{display:flex;gap:18px;flex-wrap:wrap}
.field{flex:1;min-width:160px;margin-bottom:14px}
input[type=number]{width:100%;font:600 20px/1.2 ui-monospace,"SF Mono",Menlo,Consolas,monospace;
  padding:12px 14px;border:1.5px solid var(--line);border-radius:10px;background:#fff;color:var(--ink)}
input:focus{outline:none;border-color:var(--accent)}
.out{background:#0E1A16;color:#EAF4EF;border-radius:14px;padding:22px;margin-top:8px}
.out .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:18px}
.out .k{font-size:12px;letter-spacing:.6px;text-transform:uppercase;color:#9DB2A8}
.out .v{font:800 26px/1.1 ui-monospace,Menlo,monospace;margin-top:5px}
.out .v.hi{color:#6FE3B3}
.out .v.warn{color:#F2D27A}
.out .note{margin-top:16px;font-size:14px;color:#BBD3C8;border-top:1px solid #21352D;padding-top:14px}
.slist{margin-top:10px}
.srow{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:10px 0}
.srow .t{font-weight:700}
.srow .cat{font-size:12px;color:var(--faint);text-transform:uppercase;letter-spacing:.6px}
.srow .r{font-size:14.5px;color:#30343B;margin-top:6px}
.cta{background:var(--accent);color:#fff;display:inline-block;padding:12px 22px;border-radius:999px;font-weight:700;margin-top:6px}
.cta:hover{background:var(--deep);text-decoration:none}
.callout{border-left:4px solid var(--accent);background:#F3F6F4;padding:14px 18px;border-radius:0 10px 10px 0;margin:18px 0}
.myth{border:1px solid var(--line);border-radius:14px;padding:4px 20px 14px;background:#FCFBF8;margin:18px 0}
ul.clean{padding-left:20px}ul.clean li{margin:7px 0}
footer.site{border-top:1px solid var(--line);margin-top:40px;padding:26px 0 46px;color:var(--faint);font-size:13px}
footer .disc{max-width:720px;margin:0 0 12px}
.mono{font-family:ui-monospace,Menlo,monospace}
"""

def shell(root, title, desc, body, medium):
    cta = f'{REF}?utm_campaign=referral&utm_medium={medium}'
    nav = (f'<a href="{root}tools/fee-breakeven/">Fee calc</a>'
           f'<a href="{root}tools/settlement/">Settlement</a>'
           f'<a href="{root}learn/how-kalshi-works/">How it works</a>')
    return f"""<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="{root}assets/style.css">
</head><body>
<div class="accentbar"></div>
<div class="wrap"><header class="site">
  <a class="brand" href="{root}">Oddly Exact <span class="dot">&#9670;</span></a>
  <nav>{nav}</nav>
</header></div>
<main class="wrap">{body}</main>
<footer class="site"><div class="wrap">
  <p class="disc">Some links here are Kalshi referral links; signing up through one may earn the
  author a referral credit at no cost to you. Nothing here is a recommendation to trade &mdash;
  trading carries real risk of loss. Figures are computed exactly; settlement text is quoted from
  Kalshi&rsquo;s public contract rules.</p>
  <a class="cta" href="{cta}" rel="nofollow sponsored">Open a Kalshi account &rarr;</a>
  <p style="margin-top:16px">&copy; 2026 Oddly Exact &middot; built by
  <a href="https://github.com/copyleftdev">copyleftdev</a> &middot; MIT &middot;
  <a href="https://github.com/copyleftdev/kalshi-honest-tools">source</a></p>
</div></footer>
</body></html>"""

# ---------- home ----------
home = """
<section class="hero">
  <p class="eyebrow">Honest Kalshi Tools</p>
  <h1>The tools that tell you the <em>truth</em> about the odds.</h1>
  <p class="sub">No signals, no &ldquo;guaranteed wins,&rdquo; no hype &mdash; just the exact math.
  What a trade really costs, the win-rate it actually needs, and how a market truly settles.</p>
</section>
<div class="cards">
  <a class="card" href="tools/fee-breakeven/"><h3>Fee &amp; Breakeven Calculator</h3>
    <p>The exact fee on any contract and the true win-rate a trade needs to pay off &mdash;
    the number most &ldquo;strategies&rdquo; quietly skip.</p><span class="go">Open &rarr;</span></a>
  <a class="card" href="tools/settlement/"><h3>Settlement Explainer</h3>
    <p>In plain English: how a given market settles, and from which official source.</p>
    <span class="go">Open &rarr;</span></a>
  <a class="card" href="learn/how-kalshi-works/"><h3>How Kalshi Actually Works</h3>
    <p>Fees, order types, credits &mdash; and an honest look at why the popular 85&cent;-favorite
    bots aren&rsquo;t the free money they look like.</p><span class="go">Read &rarr;</span></a>
</div>
"""

# ---------- fee calculator ----------
fee = """
<section class="page">
  <h1 style="font-size:34px">Fee &amp; Breakeven Calculator</h1>
  <p class="lead">Kalshi&rsquo;s trading fee is <span class="mono">0.07 &times; contracts &times; price &times; (1&minus;price)</span>,
  rounded up to the next cent. Enter a trade to see the real cost and the win-rate it must clear.</p>
  <div class="tool">
    <div class="row">
      <div class="field"><label for="price">Price you pay (&cent;, 1&ndash;99)</label>
        <input id="price" type="number" min="1" max="99" step="1" value="85"></div>
      <div class="field"><label for="qty">Contracts</label>
        <input id="qty" type="number" min="1" step="1" value="1"></div>
    </div>
    <div class="out">
      <div class="grid">
        <div><div class="k">Fee (this order)</div><div class="v warn" id="r_fee">&mdash;</div></div>
        <div><div class="k">Total cost</div><div class="v" id="r_cost">&mdash;</div></div>
        <div><div class="k">Breakeven win-rate</div><div class="v hi" id="r_be">&mdash;</div></div>
        <div><div class="k">Fee drag</div><div class="v" id="r_drag">&mdash;</div></div>
      </div>
      <div class="note" id="r_note"></div>
    </div>
  </div>
  <div class="callout"><b>Why breakeven matters.</b> The market price is roughly the probability the
  market assigns. After the fee, you need a <em>higher</em> hit-rate than that just to break even &mdash;
  every single trade, before any edge. That gap is the fee drag, and it&rsquo;s what quietly sinks
  &ldquo;high-probability&rdquo; strategies.</div>
<script>
function fee(cents, qty){
  var p = cents/100.0;                 // dollars
  var raw = 0.07 * qty * p * (1-p);    // exact formula, dollars
  var charged = Math.ceil(raw*100 - 1e-9)/100;  // Kalshi rounds UP to next cent
  return {raw:raw, charged:charged};
}
function fmt$(x){return '$'+x.toFixed(2);}
function recalc(){
  var c = Math.min(99,Math.max(1, parseInt(document.getElementById('price').value||'0',10)));
  var q = Math.max(1, parseInt(document.getElementById('qty').value||'1',10));
  var f = fee(c,q);
  var p = c/100.0;
  var cost = p*q + f.charged;              // entry outlay
  var bePerContract = cost/q;              // break even if YES pays $1
  var bePct = bePerContract*100;
  var drag = bePct - c;                    // extra win-rate needed vs the price
  document.getElementById('r_fee').textContent = fmt$(f.charged);
  document.getElementById('r_cost').textContent = fmt$(cost);
  document.getElementById('r_be').textContent = bePct.toFixed(1)+'%';
  document.getElementById('r_drag').textContent = '+'+drag.toFixed(1)+' pts';
  document.getElementById('r_note').innerHTML =
    'Exact fee (unrounded): <b>'+(f.raw*100).toFixed(3)+'&cent;</b> &mdash; charged rounds up to '
    +fmt$(f.charged)+'. The market implies about <b>'+c+'%</b>; you actually need about <b>'
    +bePct.toFixed(1)+'%</b> to break even.';
}
['price','qty'].forEach(function(id){document.getElementById(id).addEventListener('input',recalc);});
recalc();
</script>
</section>
"""

# ---------- settlement explainer ----------
settle = """
<section class="page">
  <h1 style="font-size:34px">Settlement Explainer</h1>
  <p class="lead">How a market decides who wins &mdash; in plain English, quoted from Kalshi&rsquo;s
  own contract rules. Knowing the settlement <em>source</em> is half of understanding any market.</p>
  <input id="q" type="text" placeholder="Filter (e.g. bitcoin, weather, nfl)"
    style="width:100%;padding:12px 14px;border:1.5px solid var(--line);border-radius:10px;font-size:16px;margin:8px 0 4px">
  <div class="slist" id="list">Loading&hellip;</div>
  <p style="color:var(--faint);font-size:13px;margin-top:16px" id="src"></p>
<script>
fetch('../../data/settlement.json').then(function(r){return r.json();}).then(function(d){
  var L=document.getElementById('list');
  document.getElementById('src').textContent='Source: '+d.source+' · generated '+d.generated;
  function render(f){
    L.innerHTML='';
    var rows=d.series.filter(function(s){
      if(!f) return true; var h=(s.title+' '+(s.category||'')+' '+s.series).toLowerCase();
      return h.indexOf(f.toLowerCase())>=0;});
    if(!rows.length){L.innerHTML='<p style="color:var(--faint)">No markets match.</p>';return;}
    rows.forEach(function(s){
      var div=document.createElement('div');div.className='srow';
      var terms=s.terms_url?(' &middot; <a href="'+s.terms_url+'" rel="nofollow">contract terms</a>'):'';
      div.innerHTML='<div class="cat">'+(s.category||'')+' &middot; '+s.series+'</div>'+
        '<div class="t">'+s.title+'</div>'+
        '<div class="r">'+(s.settlement_plain||'See contract terms.')+terms+'</div>';
      L.appendChild(div);
    });
  }
  render('');
  document.getElementById('q').addEventListener('input',function(e){render(e.target.value);});
}).catch(function(){document.getElementById('list').innerHTML=
  '<p style="color:var(--faint)">Could not load settlement data.</p>';});
</script>
</section>
"""

# ---------- learn / how it works ----------
learn = """
<section class="page">
  <h1 style="font-size:34px">How Kalshi Actually Works</h1>
  <p class="lead">A plain, no-sales-pitch walkthrough of the mechanics that decide whether you
  make or lose money &mdash; the parts most &ldquo;strategy&rdquo; videos skip.</p>

  <h2>Prices are probabilities</h2>
  <p>A contract that settles to $1 if an event happens and $0 if it doesn&rsquo;t will trade near the
  market&rsquo;s estimate of that probability. An 85&cent; price means the market thinks it&rsquo;s about
  85% likely. That&rsquo;s the first thing to internalise: <b>the price already is the forecast.</b></p>

  <h2>Fees, and why they decide everything</h2>
  <p>The trading fee is <span class="mono">0.07 &times; contracts &times; price &times; (1&minus;price)</span>,
  rounded up to the next cent. It&rsquo;s biggest in the middle (near 50&cent;) and smallest near the
  edges. Small per trade &mdash; but it sets the bar you must clear on <em>every</em> trade. Use the
  <a href="../../tools/fee-breakeven/">fee calculator</a> to see it on a real position.</p>

  <h2>Makers vs takers</h2>
  <p>Take a resting order (cross the spread) and you&rsquo;re a <b>taker</b>. Post an order and wait to
  be filled and you&rsquo;re a <b>maker</b>. Makers often pay lower or no fees &mdash; but they take on the
  risk that the market moves against the order before it fills.</p>

  <div class="myth">
    <h3 class="s">The &ldquo;high-probability 85&cent; farmer&rdquo; trap</h3>
    <p>A popular pitch: buy the 85&cent; favorite over and over, win ~85% of the time, collect. It
    feels like free money. It isn&rsquo;t, and here&rsquo;s the exact reason.</p>
    <ul class="clean">
      <li>At an 85&cent; price, your <b>breakeven win-rate is already ~85%</b> &mdash; by construction.
      The price <em>is</em> the probability.</li>
      <li>So winning 85% of the time is <b>roughly break-even before fees</b>, and the rounded fee
      pushes it <b>negative</b>.</li>
      <li>You win small and often, then lose big occasionally. A handful of the ~15% losses erases
      many wins. The equity curve climbs smoothly &mdash; then drops.</li>
      <li>High hit-rate is <b>not</b> edge. Edge is a price that&rsquo;s wrong, not a favorite that&rsquo;s
      likely. If the price is fair, no amount of repetition creates profit.</li>
    </ul>
    <p>Check it yourself: put 85 into the <a href="../../tools/fee-breakeven/">calculator</a> and watch
    the breakeven land right on top of the price.</p>
  </div>

  <h2>Credits and bonuses aren&rsquo;t always cash</h2>
  <p>Sign-up and referral rewards are often issued as <b>trading credits</b> with conditions &mdash;
  you may have to trade the credited amount before it can be withdrawn. Worth having, but read what
  &ldquo;up to $X&rdquo; actually means before counting it.</p>

  <div class="callout">The honest summary: Kalshi is a well-priced market. Beating it is a research
  problem, not a trick. These tools won&rsquo;t hand you an edge &mdash; they&rsquo;ll stop you losing to the
  things nobody warned you about.</div>
</section>
"""

def write(path, html):
    full = os.path.join(PUB, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(html)

os.makedirs(os.path.join(PUB, "assets"), exist_ok=True)
open(os.path.join(PUB, "assets", "style.css"), "w").write(CSS)
write("index.html", shell("", "Oddly Exact — Honest Kalshi Tools",
      "Free, exact tools for understanding Kalshi: fees, breakeven, and how markets settle.", home, "home"))
write("tools/fee-breakeven/index.html", shell("../../", "Fee & Breakeven Calculator — Oddly Exact",
      "Exact Kalshi fee and the true breakeven win-rate for any contract.", fee, "fee_calc"))
write("tools/settlement/index.html", shell("../../", "Settlement Explainer — Oddly Exact",
      "How Kalshi markets settle, in plain English, from the official contract rules.", settle, "settlement"))
write("learn/how-kalshi-works/index.html", shell("../../", "How Kalshi Actually Works — Oddly Exact",
      "Fees, makers vs takers, credits, and why 85-cent-favorite bots lose. An honest guide.", learn, "learn"))
print("built:", *[p for p in ["index.html","tools/fee-breakeven/","tools/settlement/","learn/how-kalshi-works/","assets/style.css"]])
