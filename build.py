#!/usr/bin/env python3
"""Generate the Oddly Exact · Honest Kalshi Tools static site into public/.
DRY: one shell + per-page bodies. No secrets, no edge logic (see CONTRIBUTING.md).
Fee math is exact and mirrored by tests/test_fee.py."""
import os, json
ROOT = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(ROOT, "docs")
REF = "https://kalshi.com/r/b01578a7-ae25-4fe8-9fa5-07d8f1c4064e"
CSS_VER = "6"

CSS = """
:root{
  --bg:#FBFAF7; --ink:#15171C; --muted:#5B6069; --faint:#6B7177;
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
.hero{padding:34px 0 16px}
.herogrid{display:grid;grid-template-columns:minmax(0,0.92fr) minmax(0,1.18fr);gap:30px;align-items:center}
.herotext h1{margin-top:6px}
.herocta{display:flex;align-items:center;gap:18px;margin-top:26px;flex-wrap:wrap}
.scrollhint{font-size:11px;letter-spacing:1px;text-transform:uppercase;color:var(--faint)}
.scene-root{--p:0}
.iso{width:100%;height:auto;display:block;overflow:visible}
.iso .grid line{stroke:#D9D4C8;stroke-width:1}
.iso .avenues .flow{stroke:#2BB488;stroke-width:1.4;stroke-dasharray:3 9;animation:dashflow 1.3s linear infinite}
@keyframes dashflow{to{stroke-dashoffset:-24}}
.iso path{stroke-linejoin:round}
.iso .skbox{stroke:#B4AEA1;stroke-width:1}
.iso .skbox.f-top{fill:#FFFFFF}.iso .skbox.f-left{fill:#F1EFE9}.iso .skbox.f-right{fill:#E6E2D9}
.iso .hx{stroke:#0A5C41;stroke-width:1.3}
.iso .hx.f-top{fill:#E9F8F1}.iso .hx.f-left{fill:#C6EBDC}.iso .hx.f-right{fill:#A6DEC9}
.iso .slab{transform:translateY(calc(var(--i) * var(--p) * -17px));transition:transform .09s linear}
.iso .float{animation:floaty 7s ease-in-out infinite}
@keyframes floaty{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
.iso .anno{opacity:var(--p);transition:opacity .25s}
.iso .anno line{stroke:#15171C;stroke-width:1}
.iso .anno text{fill:#15171C;font:600 11px ui-monospace,Menlo,monospace}
.iso .anno .em{fill:#0A5C41;font-weight:700}
.iso .tick line{stroke:#15171C;stroke-width:1}
.iso .tick text{fill:#5B6069;font:600 10px ui-monospace,Menlo,monospace}
.iso .axislabel{fill:#5B6069;font:700 10px ui-monospace,Menlo,monospace;letter-spacing:1px}
.iso .bead{fill:#0E7A57}
.iso .titleblock rect{fill:#FFFFFF;stroke:#15171C;stroke-width:1}
.iso .titleblock line{stroke:#15171C;stroke-width:1}
.iso .titleblock text{fill:#15171C;font:700 9.5px ui-monospace,Menlo,monospace;letter-spacing:.3px}
.iso .titleblock .sub{fill:#5B6069;font-weight:600}
@media (prefers-reduced-motion: reduce){.iso .avenues .flow{animation:none}.iso .float{animation:none}.iso .slab{transition:none}}
@media (max-width:820px){.herogrid{grid-template-columns:1fr;gap:6px}.scene-root{max-width:540px;margin:8px auto 0}.sub{max-width:none}}
.eyebrow{color:var(--accent);font-weight:700;letter-spacing:2px;text-transform:uppercase;font-size:12px;margin:0 0 14px}
h1{font-size:clamp(30px,5vw,46px);line-height:1.05;letter-spacing:-1px;margin:0;font-weight:800}
h1 em{font-style:normal;color:var(--accent)}
.sub{font-size:19px;color:#30343B;max-width:640px;margin:20px 0 0}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;padding:30px 0 10px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px;display:block;transition:transform .12s,box-shadow .12s}
.card:hover{transform:translateY(-2px);box-shadow:0 10px 30px rgba(21,23,28,.10);text-decoration:none}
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

/* ---- calculator (precision instrument) ---- */
.calc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.06fr);gap:22px;align-items:start;margin:26px 0}
.calc .panel{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:24px}
.ctrl{margin-bottom:24px}.ctrl:last-child{margin-bottom:0}
.lab{display:flex;justify-content:space-between;align-items:baseline;font-size:11.5px;font-weight:700;letter-spacing:.7px;text-transform:uppercase;color:var(--muted);margin-bottom:10px}
.lab .hint{font-weight:600;letter-spacing:0;text-transform:none;color:var(--faint);font-size:12px}
.priceval{font:800 44px/1 ui-monospace,Menlo,monospace;letter-spacing:-2px;color:var(--ink);font-variant-numeric:tabular-nums}
.priceval .u{font-size:22px;color:var(--muted);font-weight:700;letter-spacing:0}
.rng{-webkit-appearance:none;appearance:none;width:100%;height:6px;border-radius:999px;background:#E7E3DA;margin:16px 0 6px;cursor:pointer}
.rng::-webkit-slider-thumb{-webkit-appearance:none;width:22px;height:22px;border-radius:50%;background:var(--accent);border:3px solid #fff;box-shadow:0 1px 4px rgba(10,92,65,.35);cursor:grab}
.rng::-moz-range-thumb{width:22px;height:22px;border:3px solid #fff;border-radius:50%;background:var(--accent);box-shadow:0 1px 4px rgba(10,92,65,.35);cursor:grab}
.rng:active::-webkit-slider-thumb{cursor:grabbing}
.rngscale{display:flex;justify-content:space-between;font:600 11px ui-monospace,Menlo,monospace;color:var(--faint)}
.step{display:inline-flex;align-items:stretch;border:1.5px solid var(--line);border-radius:11px;overflow:hidden}
.step button{width:44px;border:0;background:#F4F1EA;font-size:20px;font-weight:700;color:var(--ink);cursor:pointer;line-height:1}
.step button:hover{background:#ECE8DF}
.step input{width:78px;height:46px;border:0;text-align:center;font:700 18px ui-monospace,Menlo,monospace;color:var(--ink);background:#fff;-moz-appearance:textfield}
.step input::-webkit-outer-spin-button,.step input::-webkit-inner-spin-button{-webkit-appearance:none;margin:0}
.seg{display:inline-flex;background:#F0EDE6;border:1px solid var(--line);border-radius:11px;padding:3px;gap:3px}
.seg button{border:0;background:transparent;font:700 13px -apple-system,"Segoe UI",system-ui,sans-serif;color:var(--muted);padding:9px 16px;border-radius:8px;cursor:pointer;transition:background .12s,color .12s}
.seg button[aria-pressed=true]{background:#fff;color:var(--deep);box-shadow:0 1px 2px rgba(0,0,0,.09)}
.seg button[aria-pressed=false]:hover{color:var(--ink)}
.modenote{font-size:12.5px;color:var(--faint);margin:10px 0 0;min-height:34px}
.readout{background:#0E1A16;color:#EAF4EF;border-radius:16px;padding:26px}
.ro-label{font-size:12px;letter-spacing:.2px;color:#9DB2A8}
.ro-be{font:800 clamp(46px,9vw,66px)/0.95 ui-monospace,Menlo,monospace;color:#6FE3B3;letter-spacing:-3px;font-variant-numeric:tabular-nums;margin:6px 0 2px}
.ro-drag{font:700 13px ui-monospace,Menlo,monospace;color:#F2D27A}
.bar{width:100%;height:auto;margin:18px 0 4px}
.bar .axis{stroke:#2C4339;stroke-width:1.5}
.bar .ticks line{stroke:#2C4339;stroke-width:1}
.bar .ticks text{fill:#7E988C;font:600 9px ui-monospace,Menlo,monospace}
.bar .gap{fill:#F2D27A;opacity:.3}
.bar .mp{fill:#6FE3B3}.bar .mb{fill:#F2D27A}
.barlegend{display:flex;gap:16px;flex-wrap:wrap;font:600 11px ui-monospace,Menlo,monospace;color:#9DB2A8}
.sw{display:inline-block;width:9px;height:9px;border-radius:2px;vertical-align:middle;margin-right:5px}
.ro-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:20px;border-top:1px solid #21352D;padding-top:18px}
.ro-grid .k{font-size:11px;letter-spacing:.6px;text-transform:uppercase;color:#9DB2A8}
.ro-grid .v{font:800 21px ui-monospace,Menlo,monospace;margin-top:4px;font-variant-numeric:tabular-nums;color:#EAF4EF}
.ro-grid .v.warn{color:#F2D27A}.ro-grid .v.pos{color:#6FE3B3}.ro-grid .v.neg{color:#F6A192}
.sentence{font-size:14px;line-height:1.55;color:#C6DCD1;margin:18px 0 0;border-top:1px solid #21352D;padding-top:16px}
.curvewrap{margin:22px 0 0}
.curve{width:100%;max-width:540px;height:auto;display:block;margin-top:6px}
.curve .axis{stroke:#D4CFC3;stroke-width:1.2}
.curve .para{fill:none;stroke:var(--accent);stroke-width:2}
.curve .guide{stroke:#B88314;stroke-width:1;stroke-dasharray:3 4}
.curve .dot{fill:#B88314;stroke:#fff;stroke-width:1.5}
.curve .caxis{fill:var(--faint);font:600 9px ui-monospace,Menlo,monospace}
.curvenote{font-size:13px;color:var(--muted);margin-top:12px;max-width:72ch}
.finenote{font-size:12px;color:var(--faint);margin-top:20px;max-width:72ch}
::selection{background:rgba(14,122,87,.22)}
.rng:focus-visible,.seg button:focus-visible,.step input:focus-visible,.step button:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
@media (prefers-reduced-motion: reduce){.seg button{transition:none}}
@media (max-width:860px){.calc{grid-template-columns:1fr}}
"""

def shell(root, title, desc, body, medium):
    cta = f'{REF}?utm_campaign=referral&utm_medium={medium}'
    nav = (f'<a href="{root}tools/fee-breakeven/">Fee calc</a>'
           f'<a href="{root}tools/settlement/">Settlement</a>'
           f'<a href="{root}learn/how-kalshi-works/">How it works</a>')
    return f"""<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="stylesheet" href="{root}assets/style.css?v={CSS_VER}">
</head><body>
<div class="accentbar"></div>
<div class="wrap"><header class="site">
  <a class="brand" href="{root}">Oddly Exact <span class="dot">&#9670;</span></a>
  <nav>{nav}</nav>
</header></div>
<main class="wrap">{body}</main>
<footer class="site"><div class="wrap">
  <p class="disc">Some links here are Kalshi referral links. If you sign up through one, the author
  may get a referral credit at no cost to you. Nothing here is advice to trade, and trading can lose
  you money. The numbers are exact, and the settlement text comes straight from Kalshi&rsquo;s public
  contract rules.</p>
  <a class="cta" href="{cta}" rel="nofollow sponsored">Open a Kalshi account &rarr;</a>
  <p style="margin-top:16px">&copy; 2026 Oddly Exact &middot; built by
  <a href="https://github.com/copyleftdev">copyleftdev</a> &middot; MIT &middot;
  <a href="https://github.com/copyleftdev/kalshi-honest-tools">source</a></p>
</div></footer>
</body></html>"""

def iso_scene():
    W,H,ZH = 30,15,25
    ox,oy = 300,345
    def s(x,y,z): return (ox+(x-y)*W, oy+(x+y)*H - z*ZH)
    def poly(pts): return "M"+" L".join(f"{p[0]:.1f},{p[1]:.1f}" for p in pts)+" Z"
    INK="#15171C"; MUT="#5B6069"; FNT='font-family="ui-monospace,Menlo,monospace"'
    def box(x0,x1,y0,y1,z0,z1,cls,fills,stroke,sw):
        ft,fl,fr=fills
        top=[s(x0,y0,z1),s(x1,y0,z1),s(x1,y1,z1),s(x0,y1,z1)]
        right=[s(x1,y0,z0),s(x1,y1,z0),s(x1,y1,z1),s(x1,y0,z1)]
        left=[s(x0,y1,z0),s(x1,y1,z0),s(x1,y1,z1),s(x0,y1,z1)]
        return (f'<path class="{cls} f-left" fill="{fl}" stroke="{stroke}" stroke-width="{sw}" d="{poly(left)}"/>'
                f'<path class="{cls} f-right" fill="{fr}" stroke="{stroke}" stroke-width="{sw}" d="{poly(right)}"/>'
                f'<path class="{cls} f-top" fill="{ft}" stroke="{stroke}" stroke-width="{sw}" d="{poly(top)}"/>')
    o=['<svg class="iso" viewBox="0 0 600 500" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">','<g class="float">']
    gmin,gmax=-3,4
    gl=[]
    for gx in range(gmin,gmax+1):
        a=s(gx,gmin,0); b=s(gx,gmax,0); gl.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#D9D4C8" stroke-width="1"/>')
    for gy in range(gmin,gmax+1):
        a=s(gmin,gy,0); b=s(gmax,gy,0); gl.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#D9D4C8" stroke-width="1"/>')
    o.append('<g class="grid">'+''.join(gl)+'</g>')
    av=[(s(gmin,0,0),s(gmax,0,0)),(s(0,gmin,0),s(0,gmax,0))]
    o.append('<g class="avenues">'+''.join(f'<line class="flow" x1="{p[0][0]:.1f}" y1="{p[0][1]:.1f}" x2="{p[1][0]:.1f}" y2="{p[1][1]:.1f}" stroke="#2BB488" stroke-width="1.4" stroke-dasharray="3 9"/>' for p in av)+'</g>')
    o.append('<g class="beads">'+''.join(f'<circle class="bead" r="2.6" fill="#0E7A57"><animateMotion dur="3.2s" repeatCount="indefinite" path="M{p[0][0]:.1f},{p[0][1]:.1f} L{p[1][0]:.1f},{p[1][1]:.1f}"/></circle>' for p in av)+'</g>')
    sky=[(-3,-2,2.4),(-2,2,1.2),(2,-3,1.7),(3,-1,2.8),(2,3,1.1),(-3,3,1.5),(4,1,2.1)]
    sky.sort(key=lambda t:(t[0]+t[1]))
    o.append(''.join('<g class="sky">'+box(gx,gx+1,gy,gy+1,0,h,"skbox",("#FFFFFF","#F1EFE9","#E6E2D9"),"#B4AEA1",1)+'</g>' for gx,gy,h in sky))
    hx0,hx1,hy0,hy1=-0.1,1.1,-0.1,1.1
    K,th=5,0.62
    o.append('<g class="stack">'+''.join(f'<g class="slab" style="--i:{i}">'+box(hx0,hx1,hy0,hy1,i*th,i*th+th*0.8,"hx",("#E9F8F1","#C6EBDC","#A6DEC9"),"#0A5C41",1.3)+'</g>' for i in range(K))+'</g>')
    bx,by=s(hx0,hy1,0); topz=K*th; xr=bx-46; topy=by-topz*ZH
    zc=[f'<line x1="{xr:.1f}" y1="{by:.1f}" x2="{xr:.1f}" y2="{topy:.1f}" stroke="{INK}" stroke-width="1"/>']
    for frac,lab in [(0,"0"),(0.25,"25"),(0.5,"50"),(0.75,"75"),(1,"100")]:
        ty=by-frac*topz*ZH
        zc.append(f'<line x1="{xr-5:.1f}" y1="{ty:.1f}" x2="{xr:.1f}" y2="{ty:.1f}" stroke="{INK}" stroke-width="1"/>')
        zc.append(f'<text x="{xr-8:.1f}" y="{ty+3.5:.1f}" text-anchor="end" fill="{MUT}" font-size="10" {FNT}>{lab}</text>')
    zc.append(f'<text class="axislabel" x="{xr-8:.1f}" y="{topy-12:.1f}" text-anchor="end" fill="{MUT}" font-size="10" font-weight="700" {FNT}>P %</text>')
    o.append('<g class="tick">'+''.join(zc)+'</g>')
    def anno(zz,label,em=False):
        px,py=s(hx1,hy0,zz); lx=px+70
        col="#0A5C41" if em else INK; wt="700" if em else "600"
        cls=' class="em"' if em else ''
        return (f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{lx-6:.1f}" y2="{py:.1f}" stroke="{INK}" stroke-width="1"/>'
                f'<circle class="bead" cx="{px:.1f}" cy="{py:.1f}" r="2.3" fill="#0E7A57"/>'
                f'<text{cls} x="{lx:.1f}" y="{py+3.5:.1f}" fill="{col}" font-size="11" font-weight="{wt}" {FNT}>{label}</text>')
    an=[anno(K*th-0.2,"100% &middot; settles YES $1.00"),
        anno(K*th*0.5,"PRICE = PROBABILITY",em=True),
        anno(0.3,"0% &middot; settles NO $0.00")]
    o.append('<g class="anno">'+''.join(an)+'</g>')
    o.append('</g>')
    tx0,ty0,tx1,ty1=372,382,596,470
    tb=['<g class="titleblock">',f'<rect x="{tx0}" y="{ty0}" width="{tx1-tx0}" height="{ty1-ty0}" fill="#FFFFFF" stroke="{INK}" stroke-width="1"/>',
        f'<line x1="{tx0}" y1="{ty0+22}" x2="{tx1}" y2="{ty0+22}" stroke="{INK}" stroke-width="1"/>',
        f'<text x="{tx0+10}" y="{ty0+15}" fill="{INK}" font-size="9.5" font-weight="700" {FNT}>ODDLY EXACT</text>',
        f'<text class="sub" x="{tx0+10}" y="{ty0+38}" fill="{MUT}" font-size="9.5" font-weight="600" {FNT}>FIG.01 &middot; PROBABILITY CITY</text>',
        f'<text class="sub" x="{tx0+10}" y="{ty0+54}" fill="{MUT}" font-size="9.5" font-weight="600" {FNT}>PROJ &middot; DIMETRIC 2:1</text>',
        f'<text class="sub" x="{tx0+10}" y="{ty0+70}" fill="{MUT}" font-size="9.5" font-weight="600" {FNT}>UNITS &middot; EXACT &cent; &middot; SCALE 1:1</text>','</g>']
    o.append(''.join(tb))
    o.append('</svg>')
    return ''.join(o)

HERO_JS = """
<script>
(function(){
 var sc=document.getElementById('scene'); if(!sc) return;
 var rm=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
 if(rm){ sc.style.setProperty('--p','0.6'); return; }
 function upd(){ var vh=window.innerHeight||800;
   var p=Math.min(1,Math.max(0,(window.scrollY)/(vh*0.7)));
   sc.style.setProperty('--p',p.toFixed(3)); }
 window.addEventListener('scroll',upd,{passive:true}); window.addEventListener('resize',upd); upd();
})();
</script>
"""

# ---------- home ----------
home = """
<section class="hero">
  <div class="herogrid">
    <div class="herotext">
      <p class="eyebrow">Honest Kalshi Tools</p>
      <h1>The tools that tell you the <em>truth</em> about the odds.</h1>
      <p class="sub">Before you put money on a Kalshi market, it helps to know three plain things:
      what the trade really costs after the fee, how often you have to be right to come out ahead,
      and how the market gets decided. That&rsquo;s all these tools do. No tips, no hype.</p>
      <div class="herocta"><a class="cta" href="tools/fee-breakeven/">Open the calculator &rarr;</a>
      <span class="scrollhint">scroll to pull it apart &darr;</span></div>
    </div>
    <div class="scene-root" id="scene">__SCENE__</div>
  </div>
</section>
<div class="cards">
  <a class="card" href="tools/fee-breakeven/"><h3>Fee &amp; Breakeven Calculator</h3>
    <p>Type in a price and size, and see the real fee you pay and how often you have to win just to
    break even. It&rsquo;s the number most &ldquo;strategies&rdquo; skip right past.</p><span class="go">Open &rarr;</span></a>
  <a class="card" href="tools/settlement/"><h3>Settlement Explainer</h3>
    <p>How a market gets decided, and who actually decides it, in plain words.</p>
    <span class="go">Open &rarr;</span></a>
  <a class="card" href="learn/how-kalshi-works/"><h3>How Kalshi Actually Works</h3>
    <p>How fees, orders, and bonuses really work, and why those 85&cent; &ldquo;sure thing&rdquo; bots
    quietly lose money over time.</p><span class="go">Read &rarr;</span></a>
</div>
__HEROJS__
"""
home = home.replace("__SCENE__", iso_scene()).replace("__HEROJS__", HERO_JS)

# ---------- fee calculator ----------
_pp=[]
for _c in range(1,100):
    _p=_c/100.0; _f=0.07*_p*(1-_p); _sx=10+(_c/100.0)*280; _sy=110-(_f/0.0175)*92
    _pp.append((_sx,_sy))
PARA="M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in _pp)

fee = """
<section class="page">
  <h1 style="font-size:34px">Fee &amp; Breakeven Calculator</h1>
  <p class="lead">Kalshi takes a small cut of every trade, and it's easy to forget it's there. Set
  your trade below and watch, in real time, what you pay and how often you'd have to be right just to
  break even.</p>

  <div class="calc">
    <div class="panel" role="group" aria-label="Your trade">
      <div class="ctrl">
        <div class="lab"><span id="sideLabel">Buy YES at</span><span class="hint" id="impliedHint">market odds about 85%</span></div>
        <div class="priceval"><span id="priceBig">85</span><span class="u">&cent;</span></div>
        <input class="rng" id="price" type="range" min="1" max="99" step="1" value="85" aria-label="Price in cents">
        <div class="rngscale"><span>1&cent;</span><span>50&cent;</span><span>99&cent;</span></div>
      </div>
      <div class="ctrl">
        <div class="lab"><span>Contracts</span></div>
        <div class="step">
          <button type="button" id="qtyMinus" aria-label="One fewer contract">&minus;</button>
          <input id="qty" type="number" min="1" step="1" value="1" inputmode="numeric" aria-label="Number of contracts">
          <button type="button" id="qtyPlus" aria-label="One more contract">+</button>
        </div>
      </div>
      <div class="ctrl">
        <div class="lab"><span>Side</span></div>
        <div class="seg" id="side" role="group" aria-label="Side">
          <button type="button" data-side="YES" aria-pressed="true">Buy YES</button>
          <button type="button" data-side="NO" aria-pressed="false">Buy NO</button>
        </div>
      </div>
      <div class="ctrl">
        <div class="lab"><span>How you fill it</span></div>
        <div class="seg" id="mode" role="group" aria-label="Fee type">
          <button type="button" data-mode="taker" aria-pressed="true">Taker</button>
          <button type="button" data-mode="maker" aria-pressed="false">Maker</button>
        </div>
        <p class="modenote" id="modeNote">Taker: you buy a price that's already sitting there and pay the fee.</p>
      </div>
    </div>

    <div class="readout" aria-live="polite">
      <div class="ro-label">Break even if you win this often</div>
      <div class="ro-be"><span id="be">86.0</span>%</div>
      <div class="ro-drag">the fee asks you to beat the price by <span id="drag">+1.0</span> points</div>

      <svg class="bar" id="bar" viewBox="0 0 300 58" aria-hidden="true">
        <line class="axis" x1="10" y1="40" x2="290" y2="40"/>
        <g class="ticks"></g>
        <rect class="gap" id="gap" x="0" y="36" width="0" height="8"/>
        <g id="mPrice" transform="translate(248,0)"><polygon class="mp" points="-5,51 5,51 0,43"/></g>
        <g id="mBe" transform="translate(251,0)"><polygon class="mb" points="-5,29 5,29 0,37"/></g>
      </svg>
      <div class="barlegend"><span><span class="sw" style="background:#6FE3B3"></span>your price</span><span><span class="sw" style="background:#F2D27A"></span>breakeven</span><span><span class="sw" style="background:#F2D27A;opacity:.45"></span>fee drag</span></div>

      <div class="ro-grid">
        <div><div class="k">Fee on this order</div><div class="v warn" id="fee">$0.01</div></div>
        <div><div class="k">You put in</div><div class="v" id="cost">$0.86</div></div>
        <div><div class="k">If you're right</div><div class="v pos" id="win">+$0.14</div></div>
        <div><div class="k">If you're wrong</div><div class="v neg" id="lose">&minus;$0.86</div></div>
      </div>
      <p class="sentence" id="sentence"></p>
    </div>
  </div>

  <div class="curvewrap">
    <div class="lab" style="margin-bottom:0;text-transform:none;letter-spacing:0;font-size:13px"><span>What the fee looks like at every price</span></div>
    <svg class="curve" id="curve" viewBox="0 0 300 130" aria-hidden="true">
      <line class="axis" x1="10" y1="110" x2="290" y2="110"/>
      <line class="axis" x1="10" y1="12" x2="10" y2="110"/>
      <path class="para" d="__PARABOLA__"/>
      <line class="guide" id="cGuide" x1="248" y1="12" x2="248" y2="110"/>
      <circle class="dot" id="cDot" r="4" cx="248" cy="96"/>
      <text class="caxis" x="150" y="126" text-anchor="middle">price, 1&cent; to 99&cent;</text>
      <text class="caxis" x="14" y="20">fee</text>
    </svg>
    <p class="curvenote">The fee is biggest on coin-flip markets near 50&cent; (about 1.75&cent; a contract) and
    shrinks to almost nothing out at the edges. Your trade sits at the gold dot.</p>
  </div>

  <p class="finenote">The math is exact. Fee = 0.07 &times; contracts &times; price &times; (1 &minus; price),
  rounded up to the next cent, the way Kalshi charges it. Maker fees vary by market and many series
  charge makers nothing, so the Maker setting shows $0; check the specific market before you rely on it.</p>

<script>
(function(){
  var S={price:85,qty:1,side:'YES',mode:'taker'}, W=280, X0=10;
  function $(id){return document.getElementById(id);}
  function feeCharged(c,q,mode){ if(mode==='maker') return 0; var p=c/100; var raw=0.07*q*p*(1-p); return Math.ceil(raw*100-1e-9)/100; }
  function money(x){ return (x<0?'-$':'$')+Math.abs(x).toFixed(2); }
  function seg(id,attr,val){ var g=$(id); Array.prototype.forEach.call(g.querySelectorAll('button'),function(b){ b.setAttribute('aria-pressed', b.getAttribute('data-'+attr)===val?'true':'false'); }); }
  (function(){ var g=document.querySelector('#bar .ticks'); [0,25,50,75,100].forEach(function(t){ var x=X0+(t/100)*W; g.innerHTML+='<line x1="'+x+'" y1="38" x2="'+x+'" y2="42"/><text x="'+x+'" y="54" text-anchor="middle">'+t+'</text>'; }); })();
  function recalc(){
    var c=S.price, q=S.qty, p=c/100;
    var fee=feeCharged(c,q,S.mode), cost=p*q+fee, be=(cost/q)*100, drag=be-c;
    var win=q*1-cost, lose=cost, side=S.side;
    $('priceBig').textContent=c;
    $('sideLabel').textContent='Buy '+side+' at';
    $('impliedHint').textContent='market odds about '+c+'% for '+side;
    $('be').textContent=be.toFixed(1);
    $('drag').textContent=(drag>=0?'+':'')+drag.toFixed(1);
    $('fee').textContent=money(fee);
    $('cost').textContent=money(cost);
    $('win').textContent='+'+money(win);
    $('lose').textContent=money(-lose);
    var pts=(Math.abs(drag-1)<0.05)?'point':'points';
    $('sentence').innerHTML='Pay '+c+'&cent; and you need to win about <b>'+be.toFixed(1)+'%</b> of the time just to break even. The price already implies about '+c+'%, so the fee quietly asks you to beat it by <b>'+(drag>=0?'+':'')+drag.toFixed(1)+' '+pts+'</b> every single trade.';
    var px=X0+(c/100)*W, bx=X0+(be/100)*W;
    $('mPrice').setAttribute('transform','translate('+px.toFixed(1)+',0)');
    $('mBe').setAttribute('transform','translate('+bx.toFixed(1)+',0)');
    var g=$('gap'); g.setAttribute('x',Math.min(px,bx).toFixed(1)); g.setAttribute('width',Math.abs(bx-px).toFixed(1));
    var feeD=0.07*p*(1-p), cx=X0+(c/100)*W, cy=110-(feeD/0.0175)*92;
    $('cDot').setAttribute('cx',cx.toFixed(1)); $('cDot').setAttribute('cy',cy.toFixed(1));
    $('cGuide').setAttribute('x1',cx.toFixed(1)); $('cGuide').setAttribute('x2',cx.toFixed(1)); $('cGuide').setAttribute('y1',cy.toFixed(1));
    try{ history.replaceState(null,'','#p='+c+'&q='+q+'&s='+S.side+'&m='+S.mode); }catch(e){}
  }
  var price=$('price'); price.addEventListener('input',function(){ S.price=+price.value; recalc(); });
  var qty=$('qty');
  function setQty(v){ v=Math.max(1,Math.floor(v||1)); S.qty=v; qty.value=v; recalc(); }
  qty.addEventListener('input',function(){ S.qty=Math.max(1,Math.floor(+qty.value||1)); recalc(); });
  qty.addEventListener('blur',function(){ setQty(+qty.value); });
  $('qtyPlus').addEventListener('click',function(){ setQty(S.qty+1); });
  $('qtyMinus').addEventListener('click',function(){ setQty(S.qty-1); });
  $('side').addEventListener('click',function(e){ var b=e.target.closest('button'); if(!b)return; S.side=b.getAttribute('data-side'); seg('side','side',S.side); recalc(); });
  $('mode').addEventListener('click',function(e){ var b=e.target.closest('button'); if(!b)return; S.mode=b.getAttribute('data-mode'); seg('mode','mode',S.mode);
    $('modeNote').textContent = S.mode==='maker' ? 'Maker: you post your own price and wait. Many series charge makers nothing, so this shows $0. Check the market.' : "Taker: you buy a price that's already sitting there and pay the fee."; recalc(); });
  (function(){ var h=location.hash.replace('#',''); if(h) h.split('&').forEach(function(kv){ var a=kv.split('='); if(a[0]==='p')S.price=Math.min(99,Math.max(1,+a[1]||85)); if(a[0]==='q')S.qty=Math.max(1,+a[1]||1); if(a[0]==='s'&&(a[1]==='YES'||a[1]==='NO'))S.side=a[1]; if(a[0]==='m'&&(a[1]==='taker'||a[1]==='maker'))S.mode=a[1]; });
    price.value=S.price; qty.value=S.qty; seg('side','side',S.side); seg('mode','mode',S.mode);
    if(S.mode==='maker')$('modeNote').textContent='Maker: you post your own price and wait. Many series charge makers nothing, so this shows $0. Check the market.'; })();
  recalc();
})();
</script>
</section>
"""
fee = fee.replace("__PARABOLA__", PARA)

# ---------- settlement explainer ----------
settle = """
<section class="page">
  <h1 style="font-size:34px">Settlement Explainer</h1>
  <p class="lead">Every market has a rule for how it&rsquo;s decided and where the final number comes
  from. Here it is in plain words, pulled straight from Kalshi&rsquo;s own contract rules. If you only
  check one thing before you trade, check this.</p>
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
  <p class="lead">The handful of basics that decide whether you make or lose money on Kalshi,
  written plainly. These are the parts the &ldquo;strategy&rdquo; videos tend to skip.</p>

  <h2>The price is the odds</h2>
  <p>A Kalshi contract pays $1 if the thing happens and $0 if it doesn&rsquo;t. So the price is really
  just the odds in cents. If a contract costs 85&cent;, the market is saying it&rsquo;s about 85% likely.
  The price is already the prediction, before you do anything.</p>

  <h2>The fee is small, but it&rsquo;s always there</h2>
  <p>You pay a small fee on every trade. It&rsquo;s biggest on coin-flip markets near 50&cent; and shrinks
  toward the edges. Small as it is, you have to beat it on every single trade, so it adds up when you
  trade a lot. The <a href="../../tools/fee-breakeven/">calculator</a> shows it on a real position.
  <span class="mono" style="color:var(--faint);font-size:13px">(fee = 0.07 &times; contracts &times; price &times; (1&minus;price), rounded up to a cent)</span></p>

  <h2>Two ways to trade: maker or taker</h2>
  <p>If you buy at a price that&rsquo;s already sitting on the board, you&rsquo;re a <b>taker</b>. If you post
  your own price and wait for someone to meet it, you&rsquo;re a <b>maker</b>. Makers often pay lower fees,
  sometimes none, but they take the risk that the price moves before anyone fills them.</p>

  <div class="myth">
    <h3 class="s">Why the 85&cent; &ldquo;sure thing&rdquo; bots lose</h3>
    <p>You&rsquo;ll see this one everywhere: buy the 85&cent; favorite over and over, win about 85% of the
    time, pocket the difference. It looks like free money. It isn&rsquo;t, and here&rsquo;s why.</p>
    <ul class="clean">
      <li>If you pay 85&cent;, you already need to win about 85% of the time just to get your money
      back. Remember, the price is the odds.</li>
      <li>So winning 85% of the time barely breaks even, and the fee tips it into a loss.</li>
      <li>You win small over and over, then take one big loss. A few of those losses wipe out a long
      string of wins. Your balance creeps up, then drops off a cliff.</li>
      <li>Winning often isn&rsquo;t the same as having an edge. An edge means the price is wrong. A
      favorite being likely to win isn&rsquo;t a wrong price, and repeating a fair bet forever still earns
      you nothing.</li>
    </ul>
    <p>Try it: type 85 into the <a href="../../tools/fee-breakeven/">calculator</a> and watch the
    breakeven land right on top of the price.</p>
  </div>

  <h2>Credits and bonuses usually aren&rsquo;t cash</h2>
  <p>Sign-up and referral rewards normally come as trading credit, not money you can withdraw. Often
  you have to bet that credit first before any of it can come out. Worth taking, just read what
  &ldquo;up to $X&rdquo; really means before you count on it.</p>

  <div class="callout">The honest version: Kalshi prices things pretty well. Beating it is real work,
  not a trick. These tools won&rsquo;t hand you an edge. What they&rsquo;ll do is keep you from losing to the
  stuff nobody bothered to explain.</div>
</section>
"""

def write(path, html):
    full = os.path.join(PUB, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(html)

os.makedirs(os.path.join(PUB, "assets"), exist_ok=True)
open(os.path.join(PUB, "assets", "style.css"), "w").write(CSS)
write("index.html", shell("", "Oddly Exact · Honest Kalshi Tools",
      "Free, exact tools for understanding Kalshi: fees, breakeven, and how markets settle.", home, "home"))
write("tools/fee-breakeven/index.html", shell("../../", "Fee & Breakeven Calculator · Oddly Exact",
      "Exact Kalshi fee and the true breakeven win-rate for any contract.", fee, "fee_calc"))
write("tools/settlement/index.html", shell("../../", "Settlement Explainer · Oddly Exact",
      "How Kalshi markets settle, in plain English, from the official contract rules.", settle, "settlement"))
write("learn/how-kalshi-works/index.html", shell("../../", "How Kalshi Actually Works · Oddly Exact",
      "Fees, makers vs takers, credits, and why 85-cent-favorite bots lose. An honest guide.", learn, "learn"))
print("built:", *[p for p in ["index.html","tools/fee-breakeven/","tools/settlement/","learn/how-kalshi-works/","assets/style.css"]])
