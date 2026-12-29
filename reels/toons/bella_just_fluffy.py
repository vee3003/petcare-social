"""Bella episode: "She's just fluffy" (about 8.5 s, 1080x1920, 30 fps).

Script approved by Vee on 29 Dec 2026:
  0-2.8  Bella hops onto a round bathroom scale. The needle spins round and round; her eyes go wide.
         Text: "She's not fat. She's fluffy."
  2.8-5.6 A weight-chart card pops up, its line climbing like a mountain. Bella sucks her belly in,
         cheeks puffed, wobbling. Text: "The chart:"
  5.6-8.5 Bella yanks a blanket over her head and wriggles under it, tail sticking out.
         Text: "Her: delete that."  Tag for the last 1.4 s.

    python3 reels/toons/bella_just_fluffy.py reels/out/2027-01-bella-just-fluffy.mp4 [audio.wav]
    python3 reels/toons/bella_just_fluffy.py --stills DIR 0,1.2,3.5
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import bella_lib as L

DUR = 8.5
SCENES = [("scale", 0.0, 2.8), ("chart", 2.8, 5.6), ("blanket", 5.6, 8.5)]


def scale_svg():
    ticks = "".join(f'<line x1="0" y1="-50" x2="0" y2="{-40 if i % 2 else -34}" transform="rotate({i * 22.5})" stroke="{L.LINE}" stroke-width="4" stroke-linecap="round"/>' for i in range(16))
    return f'''
<g id="scale" transform="translate(540 1520)">
  <ellipse cx="0" cy="14" rx="290" ry="30" fill="#6B4A2E" opacity=".12"/>
  <rect x="-280" y="-80" width="560" height="112" rx="46" fill="#fff" stroke="{L.LINE}" stroke-width="5"/>
  <rect x="-258" y="-78" width="516" height="22" rx="11" fill="#EAF6F3"/>
  <g transform="translate(0 0) scale(1.35)">
    <circle cx="0" cy="0" r="60" fill="#fff" stroke="{L.TEAL}" stroke-width="10"/>{ticks}
    <g id="needle"><path d="M -6 6 L 0 -48 L 6 6 Z" fill="{L.COLLAR}" stroke="#A9444B" stroke-width="2"/></g>
    <circle cx="0" cy="0" r="9" fill="{L.INK}"/>
  </g>
</g>'''


def chart_card():
    pts = [(80, 290), (205, 262), (330, 220), (455, 165), (580, 100)]
    path = "M " + " L ".join(f"{x} {y}" for x, y in pts)
    grid = "".join(f'<line x1="60" x2="610" y1="{y}" y2="{y}" stroke="#E6F1EE" stroke-width="3"/>' for y in (110, 170, 230, 290))
    months = "".join(f'<text x="{x}" y="346" text-anchor="middle" font-family="Fredoka" font-weight="500" font-size="28" fill="#7C8A88">{m}</text>'
                     for (x, _), m in zip(pts, ["Aug", "Sep", "Oct", "Nov", "Dec"]))
    dots = "".join(f'<circle id="dot{i}" cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{L.TEAL}" stroke-width="7" opacity="0"/>' for i, (x, y) in enumerate(pts))
    return f'''
<g id="chart" opacity="0" transform="translate(50 420)">
  <g filter="url(#shadow)"><rect x="0" y="0" width="640" height="372" rx="40" fill="#fff" stroke="#CFE7E0" stroke-width="4"/></g>
  <circle cx="66" cy="62" r="30" fill="{L.TEAL}"/>
  <g transform="translate(66 65) scale(.44)" fill="#fff"><ellipse cx="0" cy="10" rx="26" ry="22"/><ellipse cx="-26" cy="-18" rx="10" ry="13"/>
    <ellipse cx="-9" cy="-30" rx="10" ry="13"/><ellipse cx="9" cy="-30" rx="10" ry="13"/><ellipse cx="26" cy="-18" rx="10" ry="13"/></g>
  <text x="112" y="76" font-family="Fredoka" font-weight="600" font-size="40" fill="{L.INK}">Bella · Weight</text>
  {grid}
  <path id="chartLine" d="{path}" fill="none" stroke="{L.TEAL}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"
        stroke-dasharray="900" stroke-dashoffset="900"/>
  {dots}
  <circle id="pulse" cx="580" cy="100" r="13" fill="none" stroke="#FF9F0A" stroke-width="6" opacity="0"/>
  {months}
</g>'''


def blanket_svg():
    stripes = "".join(f'<rect x="{x}" y="-760" width="34" height="800" fill="#9BD3C7" opacity=".85"/>' for x in range(-340, 340, 92))
    hstripes = "".join(f'<rect x="-360" y="{y}" width="720" height="26" fill="#BFE6DE" opacity=".8"/>' for y in range(-700, 40, 110))
    fringe = "".join(f'<line x1="{x}" y1="-8" x2="{x}" y2="20" stroke="#7FBFB2" stroke-width="6" stroke-linecap="round"/>' for x in range(-280, 290, 30))
    lump = ("M -306 -10 C -336 -290, -252 -668, 0 -712 C 252 -668, 336 -290, 306 -10 C 200 18, -200 18, -306 -10 Z")
    return f'''
<g id="blanket" opacity="0">
  <g id="blTail"><path d="M -250 -34 C -322 -34, -384 -74, -390 -136 C -392 -166, -364 -170, -360 -144 C -355 -104, -324 -80, -256 -74 Z"
     fill="{L.FUR}" stroke="{L.LINE}" stroke-width="5" stroke-linejoin="round"/></g>
  <clipPath id="blClip"><path d="{lump}"/></clipPath>
  <path d="{lump}" fill="#E9F6F2" stroke="{L.LINE}" stroke-width="5" stroke-linejoin="round"/>
  <g clip-path="url(#blClip)">{stripes}{hstripes}</g>
  <path d="M -140 -480 C -100 -420, -110 -300, -150 -220" fill="none" stroke="#7FBFB2" stroke-width="6" stroke-linecap="round" opacity=".6"/>
  <path d="M 130 -500 C 100 -420, 120 -280, 160 -200" fill="none" stroke="#7FBFB2" stroke-width="6" stroke-linecap="round" opacity=".6"/>
  {fringe}
</g>'''


def sweat_svg():
    return ('<path id="sweat" d="M 0 -22 C 12 -6, 16 6, 0 16 C -16 6, -12 -6, 0 -22 Z" fill="#9ED6F2" stroke="#6FB2D6" stroke-width="3" opacity="0"/>')


SVG = f'''
{L.home_set()}{scale_svg()}
<g id="bellaWrap">{L.bella_svg()}</g>
{sweat_svg()}
{chart_card()}'''

# the blanket sits inside Bella's own group, so it moves and scales with her
SVG = SVG.replace('<g id="b_legs">', '<g id="b_legs">', 1)
BLANKET_AT = '<g id="b_liePaws" opacity="0">'
SVG = SVG.replace(BLANKET_AT, blanket_svg() + "\n  " + BLANKET_AT, 1)

OVERLAY = (L.caption_html("cap1", "“She’s not fat.<br>She’s fluffy.”") + L.caption_html("cap2", "The chart:") +
           L.caption_html("cap3", "Her: delete that.") + L.tag_html("Every weigh-in, charted · petcareapp.org"))

JS = r"""
function render(t){
  show('cap1',t<2.8?1:0); show('cap2',t>=2.8&&t<5.6?1:0); show('cap3',t>=5.6?1:0);
  show('tag',seg(t,7.1,7.25));
  const S=1.0, X=540, Y=1440;
  // ---- the hop onto the scale: already in the air at frame 0
  const land=0.32, air=t<land?seg(t,0,land):1;
  let bob=t<land?-190*(1-air*air):0;
  const sq=t>=land&&t<land+0.3?Math.sin(Math.PI*seg(t,land,land+0.3)):0;
  let P={x:X,y:Y,s:S,bob,bodySX:1.42,cheeks:.45,sy:1-.12*sq,sx:1+.1*sq,legL:t<land?-12:0,legR:t<land?-12:0,
         earL:t<land?22:6*Math.sin(t*9),earR:t<land?22:6*Math.cos(t*9),tail:12*Math.sin(t*7),mouth:'smile'};
  // scale squashes on landing; the needle spins and keeps spinning
  set('scale',{transform:`translate(540 ${1520+8*sq}) scale(${1+.04*sq} ${1-.08*sq})`});
  let na=0;
  if(t>=land){ const u=t-land; na=u<2.3?1400*u+40*Math.sin(u*20):1400*2.3+520*(u-2.3); }
  set('needle',{transform:`rotate(${na})`});
  if(t<2.8){
    const wide=seg(t,0.7,0.85), down=t>0.9&&t<1.7?io(seg(t,0.9,1.15))*(1-io(seg(t,1.45,1.7))):0;
    const jerk=t>1.7&&t<2.0?Math.sin(Math.PI*seg(t,1.7,2.0)):0, gulp=t>2.25&&t<2.5?Math.sin(Math.PI*seg(t,2.25,2.5)):0;
    P=Object.assign(P,{eyeS:1+.22*wide,shine:wide,lookY:18*down,hy:22*down,mouth:wide>0?'o':'smile',brow:.4*wide,
      hr:2*Math.sin(t*8)+6*down,tilt:t>land?2*Math.sin(t*10):0,bob:P.bob-28*jerk,earL:P.earL+14*jerk,earR:P.earR+14*jerk,
      sy:P.sy*(1-.05*gulp),sx:P.sx*(1+.04*gulp)});
  }
  // ---- the chart, and Bella holding her breath
  const ch=seg(t,2.85,3.15), chartOn=t>=2.85&&t<5.6;
  set('chart',{opacity:chartOn?1:0,transform:`translate(${40} ${lerp(540,404,out(ch))}) scale(${lerp(.6,1,out(ch))})`});
  if(chartOn){
    const d=seg(t,3.1,4.1); set('chartLine',{'stroke-dashoffset':900*(1-d)});
    for(let i=0;i<5;i++) set('dot'+i,{opacity:d>=i/4?1:0});
    const pu=t>4.1?((t-4.1)%0.7)/0.7:0; set('pulse',{opacity:t>4.1?1-pu:0,r:13+30*pu});
  }
  if(t>=2.8&&t<5.6){
    const suck=io(seg(t,3.2,3.6)), shake=suck>0.5?3*Math.sin(t*55):0;
    P=Object.assign(P,{bodySX:lerp(1.42,.9,suck),cheeks:lerp(.45,1,suck),eyes:suck>0.5?'squeeze':'open',mouth:suck>0.5?'press':'o',
      eyeS:suck>0.5?1:1.15,lookX:suck<0.5?-14*seg(t,2.9,3.1):0,lookY:suck<0.5?-14*seg(t,2.9,3.1):0,
      hr:suck<0.5?-8*seg(t,2.9,3.1):shake*.6,x:X+shake,blush:lerp(.75,1,suck),brow:suck>0.5?-.4:.3,tilt:0});
    set('sweat',{opacity:t>3.9?1:0,transform:`translate(${X+150*S} ${Y-560*S+60*((t-3.9)%1.2)})`});
  } else set('sweat',{opacity:0});
  // ---- belly pops back out, blanket comes down, wriggling
  if(t>=5.6){
    const pop=seg(t,5.6,5.8), popE=pop<1?back(pop):1;
    P=Object.assign(P,{bodySX:lerp(.9,1.42,popE),cheeks:lerp(1,.45,pop),eyes:'open',mouth:'press',brow:-.7,eyeS:1,
      earL:-10,earR:-10,tilt:0,hr:0,x:X});
    const dr=seg(t,5.85,6.15), drE=dr<1?out(dr):1, on=t>=5.85;
    set('blanket',{opacity:on?1:0,transform:`translate(0 ${lerp(-760,0,drE)}) scale(${1+(dr>=1?.05*Math.sin(Math.PI*seg(t,6.15,6.35)):0)} 1)`});
    if(t>=6.15){
      const w=t-6.15;
      P=Object.assign(P,{tilt:4*Math.sin(w*9)+2*Math.sin(w*23),sy:1+.03*Math.sin(w*14),hy:44,earL:-24,earR:-24,
        bob:-6*Math.abs(Math.sin(w*7))});
      set('blTail',{transform:`rotate(${18*Math.sin(w*16)} -256 -54)`});
    }
    // a front paw pushes at the blanket from inside, once
    if(t>=5.8&&t<5.95) P.legL=-30*Math.sin(Math.PI*seg(t,5.8,5.95));
  } else set('blanket',{opacity:0});
  bella(P);
  set('b_tail',{opacity:t>=6.15?0:1});
}
"""

HTML = L.page(SVG, OVERLAY, JS)

if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--stills":
        for pth in L.stills(HTML, [float(x) for x in args[2].split(",")], args[1]):
            print(pth)
    else:
        out = args[0] if args else "bella-just-fluffy.mp4"
        print(L.render(HTML, SCENES, out, args[1] if len(args) > 1 else None))
