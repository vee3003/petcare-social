"""Animated reel: Bruno hears the word "bath" (PetCare toons, episode 2).

Bruno (an Indian indie dog) is wagging at "Who's a good boy?", wags harder at
"Who wants a...", freezes at "...bath?", the bucket and mug slide in, and he melts
flat into a rug, complete with tassels and a price tag. 7 s, 1080x1920, 30 fps.

Built on what Luna's weigh-in taught us (Oct 2: people left around 4.7 s, before
the 6.2 s payoff): the joke lands by 3 s, a second laugh at 4.3 s, tag at 5.5 s.

    python3 reels/toons/bruno_bath.py reels/out/2026-10-06-bruno-bath.mp4
"""
import pathlib, subprocess, sys, tempfile, shutil
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
FONTS = HERE.parent.parent / "render" / "fonts"
FPS, DUR = 30, 7.0
TEAL = "#2EC4B6"

FUR, FUR_D, CREAM, INK = "#C98A4B", "#A86E37", "#F3E3C8", "#2B2F36"
EAR_IN, TONGUE, MOUTH, RED = "#E7A887", "#E86F86", "#5A2430", "#E5484D"

PAW_PATH = ('<g transform="translate(50 50) scale(1.08) translate(-50 -52.3)">'
            '<ellipse cx="37.72" cy="25.84" rx="8.5" ry="11.3" transform="rotate(-12 37.72 25.84)"/>'
            '<ellipse cx="17.29" cy="44.76" rx="7.8" ry="10.3" transform="rotate(-36 17.29 44.76)"/>'
            '<ellipse cx="62.28" cy="25.84" rx="8.5" ry="11.3" transform="rotate(12 62.28 25.84)"/>'
            '<ellipse cx="82.71" cy="44.76" rx="7.8" ry="10.3" transform="rotate(36 82.71 44.76)"/>'
            '<path d="M50 46 C58.5 46 65 51.5 70.5 59 C76 66.5 79.5 73.5 76 79.5 C72.8 84.8 66 85.2 60.5 83 '
            'C56 81.2 53.3 80.2 50 80.2 C46.7 80.2 44 81.2 39.5 83 C34 85.2 27.2 84.8 24 79.5 C20.5 73.5 24 66.5 '
            '29.5 59 C35 51.5 41.5 46 50 46 Z"/></g>')


def eye(cx, side):
    return f'''
  <g id="eye{side}" transform="translate({cx} -14)">
    <clipPath id="clip{side}"><ellipse id="eyeShape{side}" cx="0" cy="0" rx="26" ry="30"/></clipPath>
    <ellipse id="eyeBall{side}" cx="0" cy="0" rx="26" ry="30" fill="#FFFDF8" stroke="{INK}" stroke-width="4"/>
    <g clip-path="url(#clip{side})">
      <ellipse id="iris{side}" cx="0" cy="2" rx="20" ry="24" fill="#3B2416"/>
      <circle id="glint{side}" cx="7" cy="-6" r="7" fill="#fff"/>
      <circle id="glintB{side}" cx="-7" cy="12" r="3" fill="#fff"/>
      <rect id="lid{side}" x="-32" y="-40" width="64" height="0" fill="{FUR}"/>
      <line id="lidLine{side}" x1="-30" x2="30" y1="-40" y2="-40" stroke="{INK}" stroke-width="5" stroke-linecap="round" opacity="0"/>
    </g>
    <ellipse id="brow{side}" cx="0" cy="-46" rx="15" ry="8" fill="{CREAM}"/>
  </g>'''


def head_svg():
    return f'''
<g id="head" transform="translate(0 -310)">
  <g id="earL">
    <path d="M -95 -45 L -100 -200 L -22 -95 Z" fill="{FUR}" stroke="{FUR}" stroke-width="18" stroke-linejoin="round"/>
    <path d="M -84 -72 L -88 -168 L -40 -104 Z" fill="{EAR_IN}" stroke="{EAR_IN}" stroke-width="6" stroke-linejoin="round"/>
  </g>
  <g id="earR">
    <path d="M 95 -45 L 100 -200 L 22 -95 Z" fill="{FUR}" stroke="{FUR}" stroke-width="18" stroke-linejoin="round"/>
    <path d="M 84 -72 L 88 -168 L 40 -104 Z" fill="{EAR_IN}" stroke="{EAR_IN}" stroke-width="6" stroke-linejoin="round"/>
  </g>
  <ellipse cx="0" cy="0" rx="112" ry="98" fill="{FUR}"/>
  <path d="M -26 -92 Q 0 -70 26 -92" fill="none" stroke="{FUR_D}" stroke-width="8" stroke-linecap="round" opacity=".5"/>
  <ellipse cx="0" cy="46" rx="68" ry="50" fill="{CREAM}"/>
  {eye(-45, "L")}
  {eye(45, "R")}
  <path id="mouthOpen" d="M -26 50 Q 0 98 26 50 Z" fill="{MOUTH}"/>
  <g id="tongue"><path d="M -17 62 Q -19 104 0 108 Q 19 104 17 62 Z" fill="{TONGUE}"/>
    <line x1="0" y1="70" x2="0" y2="96" stroke="#C9566C" stroke-width="3" stroke-linecap="round"/></g>
  <ellipse id="mouthO" cx="0" cy="66" rx="9" ry="11" fill="{MOUTH}" opacity="0"/>
  <path id="mouthSad" d="M -18 66 Q 0 58 18 66" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" opacity="0"/>
  <path d="M -34 44 Q -17 60 0 46 Q 17 60 34 44" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
  <ellipse cx="0" cy="18" rx="24" ry="16" fill="{INK}"/>
  <ellipse cx="-7" cy="12" rx="7" ry="4" fill="#fff" opacity=".45"/>
  <g fill="{FUR_D}" opacity=".6"><circle cx="-38" cy="52" r="3"/><circle cx="-48" cy="44" r="3"/><circle cx="-46" cy="58" r="3"/>
    <circle cx="38" cy="52" r="3"/><circle cx="48" cy="44" r="3"/><circle cx="46" cy="58" r="3"/></g>
  <g id="shock" opacity="0" transform="translate(125 -140)">
    <text x="0" y="0" font-family="Bricolage Grotesque" font-weight="800" font-size="96" fill="{RED}">!</text>
    <text x="44" y="-22" font-family="Bricolage Grotesque" font-weight="800" font-size="70" fill="{RED}">!</text>
  </g>
</g>'''


def sit_svg():
    return f'''
<g id="sit">
  <ellipse cx="0" cy="4" rx="160" ry="18" fill="#000" opacity=".13"/>
  <g id="tail"><path d="M 95 -70 C 165 -70, 205 -150, 168 -212 C 142 -252, 100 -228, 126 -196" fill="none" stroke="{FUR}" stroke-width="34" stroke-linecap="round"/></g>
  <ellipse cx="-96" cy="-52" rx="62" ry="56" fill="{FUR}"/>
  <ellipse cx="96" cy="-52" rx="62" ry="56" fill="{FUR}"/>
  <path d="M -110 -10 C -130 -120, -95 -235, 0 -245 C 95 -235, 130 -120, 110 -10 Z" fill="{FUR}"/>
  <ellipse cx="0" cy="-126" rx="60" ry="96" fill="{CREAM}"/>
  <rect x="-70" y="-150" width="44" height="150" rx="22" fill="{FUR}"/>
  <rect x="26" y="-150" width="44" height="150" rx="22" fill="{FUR}"/>
  <ellipse cx="-48" cy="-10" rx="34" ry="18" fill="{CREAM}"/>
  <ellipse cx="48" cy="-10" rx="34" ry="18" fill="{CREAM}"/>
  <path d="M -72 -226 Q 0 -196 72 -226" fill="none" stroke="{RED}" stroke-width="20" stroke-linecap="round"/>
  <circle cx="0" cy="-198" r="14" fill="#F2C14E" stroke="{INK}" stroke-width="3"/>
</g>'''


RUG = "M -235 -72 C -245 -40, -245 -20, -235 0 L 235 0 C 245 -20, 245 -40, 235 -72 C 120 -88, -120 -88, -235 -72 Z"


def flat_svg():
    diamonds = "".join(f'<path d="M {x} -34 L {x+11} -26 L {x} -18 L {x-11} -26 Z"/>' for x in range(-220, 240, 30))
    tassels_l = "".join(f'<line x1="-236" y1="{y}" x2="-262" y2="{y+3}"/>' for y in range(-64, 0, 9))
    tassels_r = "".join(f'<line x1="236" y1="{y}" x2="262" y2="{y+3}"/>' for y in range(-64, 0, 9))
    return f'''
<g id="flat" opacity="0">
  <ellipse cx="0" cy="6" rx="262" ry="15" fill="#000" opacity=".12"/>
  <g id="flatTail"><path d="M 168 -64 C 190 -110, 238 -112, 226 -74" fill="none" stroke="{FUR}" stroke-width="26" stroke-linecap="round"/></g>
  <clipPath id="rugClip"><path d="{RUG}"/></clipPath>
  <path d="{RUG}" fill="{FUR}"/>
  <g id="rugPattern" clip-path="url(#rugClip)" opacity="0">
    <rect x="-260" y="-100" width="520" height="110" fill="#C8473F"/>
    <rect x="-260" y="-66" width="520" height="7" fill="{CREAM}"/>
    <rect x="-260" y="-52" width="520" height="12" fill="#2E8C83"/>
    <g fill="#E6A93A">{diamonds}</g>
    <rect x="-260" y="-13" width="520" height="6" fill="{CREAM}"/>
    <path d="{RUG}" fill="none" stroke="#7A2420" stroke-width="10"/>
  </g>
  <g id="tasselsL" stroke="{CREAM}" stroke-width="5" stroke-linecap="round">{tassels_l}</g>
  <g id="tasselsR" stroke="{CREAM}" stroke-width="5" stroke-linecap="round">{tassels_r}</g>
  <line x1="-104" y1="-22" x2="-180" y2="-8" stroke="{FUR}" stroke-width="40" stroke-linecap="round"/>
  <line x1="104" y1="-22" x2="180" y2="-8" stroke="{FUR}" stroke-width="40" stroke-linecap="round"/>
  <ellipse cx="-188" cy="-6" rx="30" ry="16" fill="{CREAM}"/>
  <ellipse cx="188" cy="-6" rx="30" ry="16" fill="{CREAM}"/>
  <g id="puff" opacity="0" fill="#FFFFFF" stroke="#CDBFA9" stroke-width="4">
    <circle cx="-262" cy="-18" r="22"/><circle cx="-290" cy="-6" r="16"/><circle cx="-246" cy="2" r="14"/>
    <circle cx="262" cy="-18" r="22"/><circle cx="290" cy="-6" r="16"/><circle cx="246" cy="2" r="14"/>
  </g>
</g>'''


def price_tag_svg():
    return f'''
<g id="ptag" opacity="0" transform="translate(-228 -4)">
  <path d="M 0 0 Q -8 40 22 70" fill="none" stroke="{INK}" stroke-width="3"/>
  <g transform="rotate(-6 22 70)">
    <path d="M 22 40 L 134 40 Q 144 40 144 50 L 144 100 Q 144 110 134 110 L 22 110 L 2 75 Z" fill="#FFFDF5" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>
    <circle cx="22" cy="72" r="6" fill="none" stroke="{INK}" stroke-width="3"/>
    <text x="86" y="66" text-anchor="middle" font-family="DM Sans" font-weight="700" font-size="20" letter-spacing="3" fill="{INK}">RUG</text>
    <text x="86" y="100" text-anchor="middle" font-family="Bricolage Grotesque" font-weight="800" font-size="34" fill="{RED}">₹499</text>
  </g>
</g>'''


def bucket_svg():
    return f'''
<g id="bucket" transform="translate(1350 1330)">
  <ellipse cx="0" cy="4" rx="88" ry="12" fill="#000" opacity=".13"/>
  <path d="M -72 -190 Q 0 -300 72 -190" fill="none" stroke="#2F6DA8" stroke-width="8" stroke-linecap="round"/>
  <path d="M -72 -190 L 72 -190 L 58 0 L -58 0 Z" fill="#3B82C4"/>
  <path d="M -66 -130 L 66 -130 M -62 -70 L 62 -70" stroke="#5B9BD5" stroke-width="6" opacity=".7"/>
  <ellipse cx="0" cy="-192" rx="70" ry="10" fill="#A9DBF5"/>
  <rect x="-78" y="-202" width="156" height="18" rx="9" fill="#2F6DA8"/>
  <g transform="translate(34 -206)">
    <path d="M 22 -38 C 44 -38, 44 -8, 22 -8" fill="none" stroke="#E2A93A" stroke-width="9" stroke-linecap="round"/>
    <rect x="-24" y="-48" width="48" height="52" rx="8" fill="#F2C14E" stroke="#D9A52F" stroke-width="3"/>
  </g>
</g>'''


def page():
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'DM Sans';src:url('file://{FONTS}/DMSans.ttf');font-weight:100 1000}}
@font-face{{font-family:'Bricolage Grotesque';src:url('file://{FONTS}/Bricolage.ttf');font-weight:200 800}}
html,body{{margin:0;background:#000}}
.s{{width:1080px;height:1920px;position:relative;overflow:hidden}}
.cap{{position:absolute;left:70px;right:70px;top:300px;display:flex;justify-content:center}}
.cap div{{max-width:900px;text-align:center;font-family:'Bricolage Grotesque';font-weight:800;font-size:76px;line-height:1.06;
  letter-spacing:-1.5px;color:#fff;background:rgba(20,22,26,.82);border-radius:30px;padding:24px 38px}}
#cap3 div{{font-size:110px;padding:20px 48px}}
.tag{{position:absolute;left:0;right:0;bottom:430px;display:flex;justify-content:center}}
.tag div{{display:flex;align-items:center;gap:16px;background:rgba(20,22,26,.86);border-radius:999px;
  padding:18px 32px 18px 22px;font-family:'DM Sans';font-size:34px;font-weight:600;color:#F5F5F7}}
</style></head><body><div class="s">
<svg width="1080" height="1920" viewBox="0 0 1080 1920">
  <defs>
    <linearGradient id="wall" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#EAF3F0"/><stop offset="1" stop-color="#D5E6E0"/></linearGradient>
    <radialGradient id="glow" cx=".22" cy=".2" r=".65"><stop offset="0" stop-color="#FFFDF4" stop-opacity=".95"/><stop offset="1" stop-color="#FFFDF4" stop-opacity="0"/></radialGradient>
    <pattern id="tiles" width="150" height="150" patternUnits="userSpaceOnUse">
      <rect width="150" height="150" fill="#EFE7DA"/><path d="M 150 0 L 0 0 0 150" fill="none" stroke="#DCCEBA" stroke-width="5"/></pattern>
  </defs>
  <rect width="1080" height="1920" fill="url(#wall)"/>
  <rect width="1080" height="1920" fill="url(#glow)"/>
  <g id="cam">
    <rect x="-700" y="1180" width="2600" height="1400" fill="url(#tiles)"/>
    <rect x="-700" y="1160" width="2600" height="24" fill="#C9D9D3"/>
    <rect x="-700" y="1180" width="2600" height="8" fill="#000" opacity=".06"/>
    {bucket_svg()}
    <g id="dog" transform="translate(500 1330)">
      {flat_svg()}
      {sit_svg()}
      {head_svg()}
      {price_tag_svg()}
    </g>
  </g>
</svg>
<div class="cap" id="cap1"><div>Who's a good boy?</div></div>
<div class="cap" id="cap2" style="opacity:0"><div>Who wants a…</div></div>
<div class="cap" id="cap3" style="opacity:0"><div>…<span style="color:{TEAL}">bath?</span></div></div>
<div class="cap" id="cap4" style="opacity:0"><div>Bruno: I am a <span style="color:{TEAL}">rug</span> now.</div></div>
<div class="tag" id="tag" style="opacity:0"><div><svg width="52" height="52" viewBox="0 0 52 52"><circle cx="26" cy="26" r="26" fill="#0F7A6E"/>
<g transform="translate(10 10) scale(.32)" fill="#fff">{PAW_PATH}</g></svg>Every pet's health, one place · petcareapp.org</div></div>
</div>
<script>
const $ = id => document.getElementById(id);
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const seg=(t,a,b)=>clamp((t-a)/(b-a),0,1);
const io=p=>p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;
const out=p=>1-Math.pow(1-p,3);
const lerp=(a,b,p)=>a+(b-a)*p;
const set=(id,attrs)=>{{const e=$(id);for(const k in attrs)e.setAttribute(k,attrs[k]);}};
const T_GOOD=0.95, T_BATH=1.85, T_MELT=2.55, T_RUG=3.0;

function render(t){{
  const excited=t>=T_GOOD&&t<T_BATH, shock=t>=T_BATH&&t<T_MELT, melt=seg(t,T_MELT,T_RUG);

  // ---- body: happy bounce, excited bounce, then melt flat into the floor
  let by=0;
  if(t<T_GOOD)by=-6*Math.abs(Math.sin(t*9)); else if(excited)by=-16*Math.abs(Math.sin(t*14));
  const m=io(melt);
  set('sit',{{transform:`translate(0 ${{by}}) scale(${{1+.6*m}} ${{1-.75*m}})`,opacity:1-seg(t,2.85,3.0)}});
  set('flat',{{opacity:seg(t,2.8,2.95)}});

  // ---- tail: wag, wag harder, stop dead and droop
  let ta;
  if(t<T_GOOD)ta=18*Math.sin(t*16); else if(excited)ta=30*Math.sin(t*34);
  else{{const f=30*Math.sin(T_BATH*34);ta=lerp(f,55,io(seg(t,1.95,2.35)));}}
  set('tail',{{transform:`rotate(${{ta}} 95 -70)`}});

  // ---- head
  let hy=-310+by,hr=0,hs=1;
  if(t<T_GOOD)hr=9*Math.sin(t*5.5); else if(excited)hr=6*Math.sin(t*11);
  if(shock)hy=-318;
  if(t>=T_MELT){{hy=lerp(-318,-96,m);hs=lerp(1,.95,melt);}}
  set('head',{{transform:`translate(0 ${{hy}}) rotate(${{hr}}) scale(${{hs}})`}});

  // ---- ears: perky, pinned back, then flopped flat
  let ea=0;
  if(t<T_BATH)ea=4*Math.sin(t*12);
  else ea=lerp(0,-22,seg(t,1.95,2.2));
  if(t>=2.5)ea=lerp(-22,-78,io(seg(t,2.5,2.9)));
  set('earL',{{transform:`rotate(${{ea}} -60 -70)`}});set('earR',{{transform:`rotate(${{-ea}} 60 -70)`}});

  // ---- eyes and brows
  let ix=0,iy=2,irx=20,iry=24,sry=30,lid=0,browA=0,browY=-46,gr=7;
  if(excited){{irx=21;iry=26;gr=9;}}
  if(shock){{irx=8;iry=8;sry=35;gr=3;browY=-56;}}
  if(t>=T_MELT&&t<T_RUG){{lid=.35*melt;irx=18;iry=22;browA=melt;}}
  if(t>=T_RUG){{iy=-6;lid=.2;browA=1;}}
  if(t>=3.6&&t<4.15){{ix=12;iy=0;lid=.45;browA=-1;}}
  const blink=tb=>{{const d=Math.abs(t-tb);return d<.09?1-d/.09:0;}};
  lid=Math.max(lid,blink(.55),blink(4.95),blink(6.3));
  for(const S of ['L','R']){{
    set('iris'+S,{{cx:ix,cy:iy,rx:irx,ry:iry}});
    set('glint'+S,{{cx:ix+7,cy:iy-8,r:gr}});set('glintB'+S,{{cx:ix-7,cy:iy+10,r:gr>4?3:1.5}});
    set('eyeBall'+S,{{ry:sry}});set('eyeShape'+S,{{ry:sry}});
    const top=-sry-4,h=(2*sry+8)*lid;
    set('lid'+S,{{y:top,height:h}});
    set('lidLine'+S,{{y1:top+h,y2:top+h,opacity:lid>.05&&lid<.98?1:0}});
    const ang=(S==='L'?-18:18)*browA;
    set('brow'+S,{{cy:browY,transform:`rotate(${{ang}} 0 ${{browY}})`}});
  }}

  // ---- mouth
  const open=t<T_BATH;
  $('mouthOpen').setAttribute('opacity',open?1:0);
  set('tongue',{{opacity:open?1:0,transform:`translate(0 ${{4*Math.sin(t*(excited?28:14))}})`}});
  $('mouthO').setAttribute('opacity',shock?1:0);
  $('mouthSad').setAttribute('opacity',t>=T_MELT?1:0);
  $('shock').setAttribute('opacity',t>=T_BATH&&t<2.45?1:0);
  if(shock){{const k=lerp(.3,1.15,out(seg(t,T_BATH,1.97)))-.15*seg(t,1.97,2.1);
    set('shock',{{transform:`translate(125 -140) scale(${{k}})`}});}}

  // ---- the bucket and mug slide in
  const bx=lerp(1350,835,out(seg(t,2.2,2.5)));
  set('bucket',{{transform:`translate(${{bx}} 1330) scale(.88)`}});

  // ---- rug details: puff, pattern, tassels, tail twitch, price tag
  const pp=seg(t,2.95,3.45);
  set('puff',{{opacity:t>=2.95&&t<3.45?1-pp:0,transform:`scale(${{lerp(.6,1.25,out(pp))}} 1)`}});
  $('rugPattern').setAttribute('opacity',seg(t,3.0,3.35));
  const tk=out(seg(t,3.05,3.3));
  set('tasselsL',{{opacity:tk>0?1:0,transform:`translate(-236 0) scale(${{tk}} 1) translate(236 0)`}});
  set('tasselsR',{{opacity:tk>0?1:0,transform:`translate(236 0) scale(${{tk}} 1) translate(-236 0)`}});
  const tw=t>=6.0&&t<6.6?25*Math.sin((t-6.0)*20)*(1-seg(t,6.0,6.6)):0;
  set('flatTail',{{transform:`rotate(${{tw}} 168 -64)`}});
  let pk=0;
  if(t>=4.3){{const p=seg(t,4.3,4.46);pk=p<1?out(p)*1.15:1.15-.15*seg(t,4.46,4.58);}}
  const sw=t>=4.3?14*Math.exp(-(t-4.3)*2.5)*Math.sin((t-4.3)*11):0;
  set('ptag',{{opacity:pk>0?1:0,transform:`translate(-228 -4) rotate(${{sw}}) scale(${{pk}})`}});

  // ---- captions (hard cuts, timed to the beats) and the end tag
  $('cap1').style.opacity=t<T_GOOD?1:0;
  $('cap2').style.opacity=excited?1:0;
  $('cap3').style.opacity=t>=T_BATH&&t<T_RUG?1:0;
  $('cap3').style.transform=`scale(${{lerp(1.18,1,out(seg(t,T_BATH,1.98)))}})`;
  $('cap4').style.opacity=t>=T_RUG?1:0;
  $('tag').style.opacity=seg(t,5.5,5.65);

  // ---- camera: framed on Bruno, punch-in on "bath?", pull back for the bucket, settle on the rug
  let z=lerp(1.55,1.62,seg(t,0,T_BATH)),cx=500,cy=1085;
  const pin=out(seg(t,T_BATH,1.97));z=lerp(z,2.3,pin);cy=lerp(cy,1010,pin);
  const rv=io(seg(t,2.25,2.55));z=lerp(z,1.15,rv);cx=lerp(cx,640,rv);cy=lerp(cy,1150,rv);
  const st=io(seg(t,2.95,3.35));z=lerp(z,1.45,st);cx=lerp(cx,595,st);cy=lerp(cy,1225,st);
  z+=.05*seg(t,3.35,DUR_S);
  let shx=0,shy=0;
  if(t>=T_BATH&&t<2.1){{const a=12*(1-seg(t,T_BATH,2.1));shx=a*Math.sin(t*95);shy=a*Math.cos(t*81);}}
  set('cam',{{transform:`translate(${{540+shx}},${{960+shy}}) scale(${{z}}) translate(${{-cx}},${{-cy}})`}});
}}
const DUR_S={DUR};
render(0);
</script></body></html>'''


def main(out):
    out = pathlib.Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    work = pathlib.Path(tempfile.mkdtemp(prefix="toon-"))
    (work / "scene.html").write_text(page(), encoding="utf-8")
    n = int(round(DUR * FPS))
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto(f"file://{work / 'scene.html'}")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(400)
        for i in range(n):
            pg.evaluate(f"render({i / FPS})")
            pg.screenshot(path=str(work / f"{i:04d}.jpg"), type="jpeg", quality=93)
        b.close()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(work / "%04d.jpg"),
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
                    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(out)], check=True)
    for label, frac in (("0", 0.0), ("a", 0.12), ("b", 0.6), ("c", 0.95)):
        shutil.copy(work / f"{min(n - 1, int(n * frac)):04d}.jpg", out.with_suffix(f".check-{label}.jpg"))
    shutil.rmtree(work)
    print(f"-> {out} ({DUR}s)")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "bruno-bath.mp4")
