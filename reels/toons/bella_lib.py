"""Bella, PetCare's cartoon puppy, drawn in code in the soft style of reel 01.

Shared by the Bella episodes in reels/toons/: the character (one SVG with poses
driven from JS), the sets (home, vet), props, captions, the end tag, and the
renderer (one encoded file per scene, joined with the concat demuxer).

Colours were sampled from reel 01 (petcare-reel-01-due-date.mp4).
"""
import pathlib, subprocess, tempfile, shutil
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
FONT_DIR = pathlib.Path("/home/claude/fonts/package/files")
W, H, FPS = 1080, 1920, 30

BG, BG_PAW = "#F8F2E2", "#EFE2CB"
FUR, FUR_SH, PATCH = "#FAE9D5", "#EFD5B4", "#F2C792"
EAR, EAR_D = "#C17D4C", "#A36431"
LINE = "#8A5E3C"
EYE, NOSE, MOUTH = "#27160E", "#342216", "#5A2E1C"
BLUSH, BROW = "#F8B69C", "#E1B787"
COLLAR, TAG = "#D96C6F", "#F8C047"
TONGUE = "#F28C8C"
TEAL, TEAL_D, TEAL_L = "#2EA99A", "#1F6B62", "#BFE6DE"
INK = "#2B2F36"


def paw_print(x, y, s=1.0, rot=0, fill=BG_PAW, op=0.7):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" fill="{fill}" opacity="{op}">'
            '<ellipse cx="0" cy="10" rx="26" ry="22"/><ellipse cx="-26" cy="-18" rx="10" ry="13"/>'
            '<ellipse cx="-9" cy="-30" rx="10" ry="13"/><ellipse cx="9" cy="-30" rx="10" ry="13"/>'
            '<ellipse cx="26" cy="-18" rx="10" ry="13"/></g>')


def sparkle(x, y, s=1.0, fill="#9AD9CC", op=0.9):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{fill}" opacity="{op}">'
            '<rect x="-3" y="-12" width="6" height="24" rx="3"/><rect x="-12" y="-3" width="24" height="6" rx="3"/></g>')


def pattern_bg(seed=0):
    """Cream wall with faint paw prints and teal sparkles, as in reel 01."""
    import random
    r = random.Random(seed)
    out = [f'<rect x="-400" y="-400" width="1880" height="2720" fill="{BG}"/>']
    for gx in range(-1, 6):
        for gy in range(-1, 10):
            x = gx * 230 + (gy % 2) * 115 + r.uniform(-30, 30)
            y = gy * 220 + r.uniform(-30, 30)
            out.append(paw_print(x, y, r.uniform(0.9, 1.4), r.uniform(-40, 40), op=0.55))
    for _ in range(14):
        out.append(sparkle(r.uniform(40, 1040), r.uniform(80, 1800), r.uniform(0.6, 1.0), op=0.7))
    return "".join(out)


def home_set():
    rug_stripes = "".join(f'<ellipse cx="540" cy="1520" rx="{520-i*80}" ry="{120-i*19}" fill="none" stroke="#B5DED4" stroke-width="10" opacity=".8"/>' for i in range(1, 5))
    fringe = "".join(f'<line x1="{540+530*__import__("math").cos(a/20*3.1416)}" y1="{1520+124*__import__("math").sin(a/20*3.1416)}" '
                     f'x2="{540+556*__import__("math").cos(a/20*3.1416)}" y2="{1520+132*__import__("math").sin(a/20*3.1416)}" stroke="#B5DED4" stroke-width="5" stroke-linecap="round"/>'
                     for a in range(0, 40))
    return f'''
<g id="setHome">
  {pattern_bg(1)}
  <rect x="-400" y="1110" width="1880" height="1300" fill="#F3E6D1"/>
  <rect x="-400" y="1104" width="1880" height="12" fill="#EAD9BF"/>
  <g transform="translate(-90 -40) scale(1.25)">
    <rect x="-200" y="900" width="380" height="300" rx="60" fill="#8FCFC2" stroke="{LINE}" stroke-width="5"/>
    <rect x="-170" y="960" width="320" height="120" rx="40" fill="#A9DCD1"/>
    <rect x="120" y="1000" width="110" height="200" rx="44" fill="#7EC2B4" stroke="{LINE}" stroke-width="5"/>
  </g>
  <g transform="translate(960 980) scale(1.2)">
    <path d="M -60 0 L 60 0 L 46 150 L -46 150 Z" fill="#E39A6E" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>
    <path d="M 0 0 C -20 -80, -110 -120, -120 -190 C -60 -170, -10 -110, 0 -10" fill="#86C29F" stroke="{LINE}" stroke-width="5"/>
    <path d="M 0 0 C 10 -100, 70 -160, 120 -210 C 120 -130, 60 -60, 6 -6" fill="#9CD0B0" stroke="{LINE}" stroke-width="5"/>
    <path d="M 0 0 C -5 -90, 0 -170, 20 -250 C 50 -170, 30 -80, 4 -4" fill="#86C29F" stroke="{LINE}" stroke-width="5"/>
  </g>
  <ellipse cx="540" cy="1520" rx="530" ry="124" fill="#D7EFE9" stroke="#B5DED4" stroke-width="6"/>
  {rug_stripes}{fringe}
</g>'''


# ---------------------------------------------------------------------------- Bella
def _eye(cx, side):
    return f'''
<g id="b_eye{side}" transform="translate({cx} -5)">
  <clipPath id="b_clip{side}"><ellipse cx="0" cy="0" rx="37" ry="41"/></clipPath>
  <g id="b_eyeOpen{side}">
    <ellipse id="b_ball{side}" cx="0" cy="0" rx="36" ry="40" fill="{EYE}"/>
    <circle id="b_gl{side}" cx="12" cy="-14" r="13" fill="#fff"/>
    <circle id="b_gl2{side}" cx="-13" cy="15" r="5.5" fill="#fff" opacity=".9"/>
    <circle id="b_gl3{side}" cx="16" cy="18" r="7" fill="#fff" opacity="0"/>
    <g clip-path="url(#b_clip{side})"><rect id="b_lid{side}" x="-45" y="-48" width="90" height="0" fill="{FUR}"/>
      <line id="b_lidLine{side}" x1="-40" x2="40" y1="-48" y2="-48" stroke="{LINE}" stroke-width="6" stroke-linecap="round" opacity="0"/></g>
  </g>
  <path id="b_eyeHappy{side}" d="M -30 8 Q 0 -26 30 8" fill="none" stroke="{EYE}" stroke-width="10" stroke-linecap="round" opacity="0"/>
  <path id="b_eyeSq{side}" d="{'M -26 -18 L 22 0 L -26 18' if side == 'L' else 'M 26 -18 L -22 0 L 26 18'}" fill="none" stroke="{EYE}"
        stroke-width="10" stroke-linecap="round" stroke-linejoin="round" opacity="0"/>
</g>
<path id="b_brow{side}" d="M -22 0 Q 0 -12 22 0" transform="translate({cx} -72)" fill="none" stroke="{BROW}" stroke-width="9" stroke-linecap="round"/>'''


HEAD_PATH = ("M -172 -40 C -178 -132, -100 -176, 0 -176 C 100 -176, 178 -132, 174 -40 C 182 42, 150 120, 80 146 "
             "C 40 159, -40 159, -80 146 C -150 120, -184 42, -172 -40 Z")
EAR_L = ("M -112 -150 C -172 -166, -236 -122, -250 -32 C -260 40, -242 112, -206 127 C -176 137, -160 102, -158 62 "
         "C -155 2, -150 -58, -120 -108 Z")
BODY = ("M -104 -332 C -166 -302, -186 -170, -176 -62 C -171 -16, -131 0, -90 0 L 90 0 C 131 0, 171 -16, 176 -62 "
        "C 186 -170, 166 -302, 104 -332 Z")
LEG = "M -36 0 L -38 118 C -42 150, -46 166, -30 180 C -12 194, 12 194, 30 180 C 46 166, 42 150, 38 118 L 36 0 Z"   # shoulder down, ~190 long
LEG_EDGE = "M -36 0 L -38 118 C -42 150, -46 166, -30 180 C -12 194, 12 194, 30 180 C 46 166, 42 150, 38 118 L 36 0"


def bella_svg():
    """Bella at the origin (floor centre under her), about 650 px tall at scale 1, facing the camera."""
    return f'''
<g id="b_root">
  <ellipse id="b_shadow" cx="0" cy="6" rx="190" ry="24" fill="#6B4A2E" opacity=".14"/>
  <g id="b_tail"><path d="M -148 -58 C -232 -54, -282 -112, -262 -178 C -252 -210, -222 -206, -226 -174 C -230 -130, -204 -100, -150 -98 Z"
     fill="{FUR}" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>
     <path d="M -250 -170 C -244 -150, -236 -140, -226 -134" fill="none" stroke="{FUR_SH}" stroke-width="6" stroke-linecap="round"/></g>
  <g id="b_sit">
    <g id="b_bodyG">
      <ellipse cx="-122" cy="-72" rx="72" ry="78" fill="{FUR}" stroke="{LINE}" stroke-width="5"/>
      <ellipse cx="122" cy="-72" rx="72" ry="78" fill="{FUR}" stroke="{LINE}" stroke-width="5"/>
      <path d="{BODY}" fill="{FUR}" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>
      <clipPath id="b_bodyClip"><path d="{BODY}"/></clipPath>
      <g clip-path="url(#b_bodyClip)">
        <ellipse cx="-150" cy="-118" rx="62" ry="70" fill="{PATCH}" opacity=".9"/>
        <ellipse cx="140" cy="-150" rx="70" ry="160" fill="{FUR_SH}" opacity=".55"/>
      </g>
      <path d="M -26 -236 l 10 14 l 8 -16 l 8 16 l 10 -14" fill="none" stroke="{FUR_SH}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <ellipse cx="-160" cy="-14" rx="50" ry="24" fill="{FUR}" stroke="{LINE}" stroke-width="5"/>
      <ellipse cx="160" cy="-14" rx="50" ry="24" fill="{FUR}" stroke="{LINE}" stroke-width="5"/>
    </g>
  </g>
  <g id="b_lie" opacity="0">
    <ellipse cx="0" cy="-112" rx="236" ry="116" fill="{FUR}" stroke="{LINE}" stroke-width="5"/>
    <clipPath id="b_lieClip"><ellipse cx="0" cy="-112" rx="236" ry="116"/></clipPath>
    <g clip-path="url(#b_lieClip)"><ellipse cx="-170" cy="-130" rx="80" ry="70" fill="{PATCH}" opacity=".9"/>
      <ellipse cx="190" cy="-90" rx="90" ry="120" fill="{FUR_SH}" opacity=".5"/></g>
  </g>
  <g id="b_head" transform="translate(0 -470)">
    <g id="b_earL"><path d="{EAR_L}" fill="{EAR}" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>
      <path d="M -170 -80 C -200 -20, -200 60, -190 100" fill="none" stroke="{EAR_D}" stroke-width="10" stroke-linecap="round" opacity=".55"/></g>
    <g id="b_earR"><g transform="scale(-1 1)"><path d="{EAR_L}" fill="{EAR}" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>
      <path d="M -170 -80 C -200 -20, -200 60, -190 100" fill="none" stroke="{EAR_D}" stroke-width="10" stroke-linecap="round" opacity=".55"/></g></g>
    <g id="b_cheekL" transform="translate(-150 62) scale(0)"><ellipse cx="0" cy="0" rx="58" ry="52" fill="{FUR}" stroke="{LINE}" stroke-width="5"/></g>
    <g id="b_cheekR" transform="translate(150 62) scale(0)"><ellipse cx="0" cy="0" rx="58" ry="52" fill="{FUR}" stroke="{LINE}" stroke-width="5"/></g>
    <path d="{HEAD_PATH}" fill="{FUR}" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>
    <clipPath id="b_headClip"><path d="{HEAD_PATH}"/></clipPath>
    <g clip-path="url(#b_headClip)"><ellipse cx="-96" cy="-14" rx="82" ry="76" fill="{PATCH}" opacity=".6"/>
      <ellipse cx="150" cy="40" rx="60" ry="140" fill="{FUR_SH}" opacity=".4"/></g>
    <path d="M -34 -168 C -30 -204, -6 -200, 0 -178 C 8 -206, 34 -204, 40 -166" fill="{FUR}" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>
    <ellipse id="b_blushL" cx="-120" cy="52" rx="40" ry="23" fill="{BLUSH}" opacity=".75" filter="url(#soft)"/>
    <ellipse id="b_blushR" cx="120" cy="52" rx="40" ry="23" fill="{BLUSH}" opacity=".75" filter="url(#soft)"/>
    <g id="b_eyes">{_eye(-80, "L")}{_eye(80, "R")}</g>
    <g id="b_nose"><path d="M -32 26 C -32 10, 32 10, 32 26 C 32 46, 12 58, 0 58 C -12 58, -32 46, -32 26 Z" fill="{NOSE}"/>
      <ellipse cx="-10" cy="22" rx="10" ry="5" fill="#fff" opacity=".45"/></g>
    <g id="b_mouths" transform="translate(0 0)">
      <ellipse id="b_mO" cx="0" cy="86" rx="9" ry="11" fill="{MOUTH}" opacity="0"/>
      <path id="b_mSmile" d="M -24 74 Q -12 90 0 78 Q 12 90 24 74" fill="none" stroke="{LINE}" stroke-width="5" stroke-linecap="round" opacity="0"/>
      <g id="b_mOpen" opacity="0"><path d="M -30 72 Q 0 128 30 72 Z" fill="{MOUTH}"/>
        <path id="b_tongue" d="M -17 92 Q -18 134 0 138 Q 18 134 17 92 Z" fill="{TONGUE}" stroke="{LINE}" stroke-width="3"/></g>
      <path id="b_mFrown" d="M -18 94 Q 0 80 18 94" fill="none" stroke="{LINE}" stroke-width="5" stroke-linecap="round" opacity="0"/>
      <path id="b_mPress" d="M -20 86 Q 0 80 20 86" fill="none" stroke="{LINE}" stroke-width="6" stroke-linecap="round" opacity="0"/>
    </g>
    <g id="b_collar"><path d="M -104 150 Q 0 204 104 150" fill="none" stroke="{LINE}" stroke-width="34" stroke-linecap="round"/>
      <path d="M -104 150 Q 0 204 104 150" fill="none" stroke="{COLLAR}" stroke-width="26" stroke-linecap="round"/>
      <g id="b_tag"><circle cx="0" cy="206" r="21" fill="{TAG}" stroke="#C8932A" stroke-width="4"/><circle cx="-6" cy="200" r="5" fill="#fff" opacity=".6"/></g></g>
  </g>
  <g id="b_legs">
    <g id="b_legL" transform="translate(-58 -196)"><path d="{LEG}" fill="{FUR}"/><path d="{LEG_EDGE}" fill="none" stroke="{LINE}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
      <path d="M -12 172 L -12 186 M 12 172 L 12 186" stroke="{LINE}" stroke-width="4" stroke-linecap="round"/></g>
    <g id="b_legR" transform="translate(58 -196)"><path d="{LEG}" fill="{FUR}"/><path d="{LEG_EDGE}" fill="none" stroke="{LINE}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
      <path d="M -12 172 L -12 186 M 12 172 L 12 186" stroke="{LINE}" stroke-width="4" stroke-linecap="round"/></g>
  </g>
  <g id="b_liePaws" opacity="0">
    <ellipse cx="-74" cy="-36" rx="62" ry="36" fill="{FUR}" stroke="{LINE}" stroke-width="5"/>
    <ellipse cx="74" cy="-36" rx="62" ry="36" fill="{FUR}" stroke="{LINE}" stroke-width="5"/>
    <path d="M -94 -30 l 0 -12 M -74 -28 l 0 -12 M 74 -28 l 0 -12 M 94 -30 l 0 -12" stroke="{LINE}" stroke-width="4" stroke-linecap="round"/>
  </g>
</g>'''


# JS that poses Bella. P is a plain object; anything left out keeps its default.
BELLA_JS = r"""
const BDEF={x:540,y:1350,s:1,sx:1,sy:1,flip:1,tilt:0,spin:0,bob:0,bodySX:1,legL:0,legR:0,lenL:1,lenR:1,hx:0,hy:0,hr:0,hs:1,
  earL:0,earR:0,eyes:'open',lid:0,lookX:0,lookY:0,eyeS:1,brow:0,mouth:'smile',tongue:0,cheeks:0,blush:.75,tail:0,lie:0,shine:0,
  shadow:1};
function bella(P){
  const p=Object.assign({},BDEF,P);
  set('b_root',{transform:`translate(${p.x} ${p.y+p.bob}) rotate(${p.tilt}) rotate(${p.spin} 0 ${-330*p.s}) scale(${p.s*p.flip*p.sx} ${p.s*p.sy})`});
  set('b_shadow',{opacity:.14*p.shadow, rx:190*(p.lie?1.25:1)});
  set('b_tail',{transform:`rotate(${p.tail} -150 -78)`});
  set('b_sit',{opacity:p.lie>0.5?0:1}); set('b_lie',{opacity:p.lie>0.5?1:0});
  set('b_liePaws',{opacity:p.lie>0.5?1:0}); set('b_legs',{opacity:p.lie>0.5?0:1});
  set('b_bodyG',{transform:`scale(${p.bodySX} 1)`});
  const lx=-58*Math.max(1,p.bodySX*0.92), rx=58*Math.max(1,p.bodySX*0.92);
  set('b_legL',{transform:`translate(${lx} -196) rotate(${p.legL}) scale(1 ${p.lenL})`});
  set('b_legR',{transform:`translate(${rx} -196) rotate(${-p.legR}) scale(1 ${p.lenR})`});
  set('b_head',{transform:`translate(${p.hx} ${-470+p.hy}) rotate(${p.hr}) scale(${p.hs})`});
  set('b_earL',{transform:`rotate(${p.earL} -128 -128)`}); set('b_earR',{transform:`rotate(${-p.earR} 128 -128)`});
  for(const S of ['L','R']){
    const cx=S==='L'?-80:80;
    set('b_eye'+S,{transform:`translate(${cx+p.lookX} ${-5+p.lookY}) scale(${p.eyeS})`});
    set('b_eyeOpen'+S,{opacity:p.eyes==='open'?1:0});
    set('b_eyeHappy'+S,{opacity:p.eyes==='happy'?1:0}); set('b_gl3'+S,{opacity:p.shine||0}); set('b_eyeSq'+S,{opacity:p.eyes==='squeeze'?1:0});
    const h=96*p.lid; set('b_lid'+S,{height:h}); set('b_lidLine'+S,{y1:-48+h,y2:-48+h,opacity:p.lid>0.04&&p.lid<0.97?1:0});
    const ang=(S==='L'?-1:1)*18*p.brow;   // brow>0: sad (inner end up); brow<0: cross
    set('b_brow'+S,{transform:`translate(${cx+p.lookX*.4} ${-72-6*Math.abs(p.brow)}) rotate(${ang})`});
  }
  for(const [k,id] of [['o','b_mO'],['smile','b_mSmile'],['open','b_mOpen'],['frown','b_mFrown'],['press','b_mPress']])
    set(id,{opacity:p.mouth===k?1:0});
  set('b_tongue',{transform:`translate(0 ${p.tongue})`});
  const ck=p.cheeks; set('b_cheekL',{transform:`translate(${-150-14*ck} 62) scale(${ck})`}); set('b_cheekR',{transform:`translate(${150+14*ck} 62) scale(${ck})`});
  set('b_blushL',{opacity:p.blush}); set('b_blushR',{opacity:p.blush});
}
"""

COMMON_JS = r"""
const $=id=>document.getElementById(id);
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const seg=(t,a,b)=>clamp((t-a)/(b-a),0,1);
const io=p=>p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;
const out=p=>1-Math.pow(1-p,3);
const back=p=>{const c=1.9;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2);};
const lerp=(a,b,p)=>a+(b-a)*p;
const set=(id,attrs)=>{const e=$(id);if(!e)return;for(const k in attrs)e.setAttribute(k,attrs[k]);};
const show=(id,v)=>{const e=$(id);if(e)e.style.opacity=v;};
"""


def caption_html(cid, text, top=262, size=74):
    return (f'<div class="cap" id="{cid}" style="top:{top}px;opacity:0"><div style="font-size:{size}px">{text}</div></div>')


PAW_ICON = ('<svg width="54" height="54" viewBox="0 0 54 54"><circle cx="27" cy="27" r="27" fill="#2EA99A"/>'
            '<g transform="translate(27 29) scale(.42)" fill="#fff"><ellipse cx="0" cy="10" rx="26" ry="22"/>'
            '<ellipse cx="-26" cy="-18" rx="10" ry="13"/><ellipse cx="-9" cy="-30" rx="10" ry="13"/>'
            '<ellipse cx="9" cy="-30" rx="10" ry="13"/><ellipse cx="26" cy="-18" rx="10" ry="13"/></g></svg>')


def tag_html(text, bottom=430):
    return (f'<div class="tag" id="tag" style="bottom:{bottom}px;opacity:0"><div>{PAW_ICON}<span>{text}</span></div></div>')


def page(svg_body, overlay_html, js):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Fredoka';src:url('file://{FONT_DIR}/fredoka-latin-600-normal.woff2');font-weight:600}}
@font-face{{font-family:'Fredoka';src:url('file://{FONT_DIR}/fredoka-latin-500-normal.woff2');font-weight:500}}
@font-face{{font-family:'Fredoka';src:url('file://{FONT_DIR}/fredoka-latin-700-normal.woff2');font-weight:700}}
html,body{{margin:0;background:{BG}}}
.s{{width:{W}px;height:{H}px;position:relative;overflow:hidden}}
.cap{{position:absolute;left:60px;right:60px;display:flex;justify-content:center}}
.cap div{{max-width:940px;text-align:center;font-family:'Fredoka';font-weight:600;line-height:1.12;letter-spacing:-.5px;
  color:#fff;background:{TEAL_D};border-radius:30px;padding:22px 40px 26px;box-shadow:0 8px 0 rgba(31,107,98,.25)}}
.tag{{position:absolute;left:0;right:0;display:flex;justify-content:center}}
.tag div{{display:flex;align-items:center;gap:16px;background:{TEAL_D};border-radius:999px;padding:16px 34px 16px 18px;
  font-family:'Fredoka';font-weight:500;font-size:36px;color:#fff;box-shadow:0 6px 0 rgba(31,107,98,.25)}}
</style></head><body><div class="s">
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7"/></filter>
  <filter id="blur3"><feGaussianBlur stdDeviation="3"/></filter>
  <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#6B4A2E" flood-opacity=".18"/></filter>
</defs>
{svg_body}
</svg>
{overlay_html}
</div>
<script>{COMMON_JS}{BELLA_JS}{js}</script></body></html>'''


def render(html, scenes, out_path, audio=None):
    """scenes: [(name, t0, t1)]. Each scene is filmed frame by frame into its own mp4, then all are joined."""
    out_path = pathlib.Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    work = pathlib.Path(tempfile.mkdtemp(prefix="bella-"))
    (work / "scene.html").write_text(html, encoding="utf-8")
    files = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto(f"file://{work / 'scene.html'}")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(400)
        for name, t0, t1 in scenes:
            tmp, final = work / f"{name}.tmp.mp4", work / f"{name}.mp4"
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS),
                                   "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
                                   "-r", str(FPS), str(tmp)], stdin=subprocess.PIPE)
            n = round((t1 - t0) * FPS)
            for i in range(n):
                pg.evaluate(f"render({t0 + i / FPS})")
                ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
            ff.stdin.close()
            if ff.wait() != 0:
                raise RuntimeError(f"ffmpeg failed on scene {name}")
            tmp.rename(final)
            files.append(final)
        b.close()
    lst = work / "list.txt"
    lst.write_text("".join(f"file '{f}'\n" for f in files))
    joined = work / "joined.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy",
                    str(joined)], check=True)
    tmp_out = out_path.with_name(out_path.stem + ".tmp.mp4")
    if audio:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(joined), "-i", str(audio), "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(tmp_out)], check=True)
    else:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(joined), "-c", "copy", "-movflags", "+faststart",
                        str(tmp_out)], check=True)
    tmp_out.rename(out_path)
    shutil.rmtree(work)
    return out_path


def stills(html, times, out_dir):
    """Full-size stills at chosen moments, for checking before a full render."""
    out_dir = pathlib.Path(out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    f = out_dir / "scene.html"; f.write_text(html, encoding="utf-8")
    paths, errs = [], []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(f"file://{f}"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        for t in times:
            pg.evaluate(f"render({t})")
            path = out_dir / f"t{t:05.2f}.jpg"; pg.screenshot(path=str(path), type="jpeg", quality=90); paths.append(path)
        b.close()
    if errs:
        print("PAGE ERRORS:", errs)
    return paths
