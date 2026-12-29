"""Bella episode: "Perfect patient" (about 9 s, 1080x1920, 30 fps).

Script approved by Vee on 29 Dec 2026:
  0-2.6  At home, Bella limps towards the camera holding a front paw up, then flops down with a sigh.
         Text: "Her at home, for 3 days:"
  2.6-5.2 Hard cut to the vet's table: zoomies. A vet's gloved hands hold a stethoscope, frozen.
         Text: "Her at the vet:"
  5.2-9.0 Your hand holds up a phone; a notes card pops out (Mon/Tue/Wed . limping). Bella sees it and
         covers her eyes. Text: "Me: I have receipts."  Tag from 7.6 s.

    python3 reels/toons/bella_perfect_patient.py reels/out/2027-01-bella-perfect-patient.mp4 [--stills DIR]
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import bella_lib as L

DUR = 9.0
SCENES = [("home", 0.0, 2.6), ("vet", 2.6, 5.2), ("receipts", 5.2, 9.0)]


home_set = L.home_set


def vet_set():
    return f'''
<g id="setVet" opacity="0">
  <rect x="-400" y="-400" width="1880" height="2720" fill="#E4F3EE"/>
  {"".join(L.paw_print(x, y, 1.1, r, fill="#D3EAE2", op=.8) for x, y, r in [(120,520,-20),(880,420,25),(300,980,10),(990,1020,-15),(80,1180,30),(700,700,-30)])}
  <g transform="translate(830 560)" filter="url(#shadow)">
    <rect x="-110" y="-110" width="220" height="220" rx="36" fill="#fff" stroke="#BFDCD3" stroke-width="5"/>
    <rect x="-22" y="-70" width="44" height="140" rx="12" fill="{L.TEAL}"/><rect x="-70" y="-22" width="140" height="44" rx="12" fill="{L.TEAL}"/>
  </g>
  <g transform="translate(150 640)">
    <rect x="-120" y="40" width="250" height="16" rx="8" fill="#BFD7CF"/>
    <rect x="-100" y="-50" width="60" height="90" rx="14" fill="#F6C9A0" stroke="{L.LINE}" stroke-width="4"/>
    <rect x="-20" y="-30" width="54" height="70" rx="14" fill="#A9DCD1" stroke="{L.LINE}" stroke-width="4"/>
    <rect x="50" y="-62" width="52" height="102" rx="14" fill="#F2E3A6" stroke="{L.LINE}" stroke-width="4"/>
  </g>
  <rect x="-400" y="1640" width="1880" height="900" fill="#D5EAE3"/>
  <rect x="130" y="1530" width="44" height="400" fill="#AFBEC3"/><rect x="906" y="1530" width="44" height="400" fill="#AFBEC3"/>
  <rect x="30" y="1476" width="1020" height="64" rx="30" fill="#DCE5E8" stroke="#8FA0A6" stroke-width="5"/>
  <rect x="60" y="1486" width="960" height="14" rx="7" fill="#fff" opacity=".7"/>
</g>'''


def vet_hands():
    return f'''
<g id="vetHands" opacity="0"><g transform="translate(-420 -280) scale(1.5)">
  <path d="M 1000 620 C 920 700, 900 860, 960 980" fill="none" stroke="#4F5D66" stroke-width="14" stroke-linecap="round"/>
  <path d="M 1140 1080 L 960 1020 L 940 1110 L 1140 1170 Z" fill="#fff" stroke="#BCCDD2" stroke-width="5" stroke-linejoin="round"/>
  <path d="M 965 1016 C 925 990, 880 1000, 872 1040 C 862 1080, 900 1112, 946 1108 Z" fill="#A8DAF2" stroke="{L.LINE}" stroke-width="5" stroke-linejoin="round"/>
  <path d="M 960 980 C 950 1000, 930 1020, 905 1035" fill="none" stroke="#4F5D66" stroke-width="12" stroke-linecap="round"/>
  <circle cx="880" cy="1046" r="30" fill="#D6DEE3" stroke="#7D8C94" stroke-width="6"/><circle cx="880" cy="1046" r="14" fill="#B9C5CC"/>
  <path d="M 900 1012 C 890 1000, 878 998, 868 1006" fill="none" stroke="{L.LINE}" stroke-width="4" stroke-linecap="round"/>
</g></g>'''


def zoom_fx():
    arcs = "".join(f'<path d="M {540-260} 0 A 260 70 0 0 1 {540+260} 0" transform="rotate({a} 540 0)" fill="none" stroke="#9AD9CC" stroke-width="10" stroke-linecap="round" stroke-dasharray="80 60" opacity=".7"/>' for a in (0,))
    return f'''
<g id="zoomFx" opacity="0">
  <ellipse id="zfRing" cx="540" cy="1380" rx="380" ry="90" fill="none" stroke="#9AD9CC" stroke-width="12" stroke-linecap="round" stroke-dasharray="90 70" opacity=".75"/>
  <ellipse id="zfRing2" cx="540" cy="1240" rx="320" ry="74" fill="none" stroke="#BFE6DE" stroke-width="9" stroke-linecap="round" stroke-dasharray="60 80" opacity=".7"/>
  <g id="dust" fill="#fff" stroke="#CFE3DD" stroke-width="4">
    <circle id="d1" cx="260" cy="1470" r="20"/><circle id="d2" cx="820" cy="1470" r="16"/><circle id="d3" cx="540" cy="1474" r="14"/>
  </g>
  <g id="streaks" stroke="#9AD9CC" stroke-width="12" stroke-linecap="round" opacity=".85">
    <line x1="0" y1="-60" x2="-150" y2="-60"/><line x1="10" y1="0" x2="-190" y2="0"/><line x1="0" y1="60" x2="-130" y2="60"/></g>
</g>'''


def phone_hand():
    return f'''
<g id="phone" opacity="0"><g transform="translate(250 1250) rotate(-8)">
  <path d="M -70 160 C -80 300, -86 460, -90 640 L 90 640 C 86 460, 80 300, 70 160 Z" fill="#E9B65C" stroke="{L.LINE}" stroke-width="5" stroke-linejoin="round"/>
  <path d="M -74 236 C -30 252, 30 252, 74 236" fill="none" stroke="#D49B3F" stroke-width="26" stroke-linecap="round"/>
  <ellipse cx="0" cy="150" rx="110" ry="80" fill="#E2AE8A" stroke="{L.LINE}" stroke-width="5"/>
  <rect x="-104" y="-196" width="208" height="392" rx="34" fill="{L.INK}" stroke="{L.LINE}" stroke-width="4"/>
  <rect x="-90" y="-180" width="180" height="360" rx="24" fill="#EAF7F3"/>
  <rect x="-72" y="-158" width="144" height="46" rx="14" fill="{L.TEAL}"/>
  <rect x="-72" y="-96" width="144" height="40" rx="12" fill="#fff"/><rect x="-72" y="-44" width="144" height="40" rx="12" fill="#fff"/>
  <rect x="-72" y="8" width="144" height="40" rx="12" fill="#fff"/>
  <rect x="88" y="-30" width="44" height="38" rx="19" fill="#E2AE8A" stroke="{L.LINE}" stroke-width="5"/>
  <rect x="88" y="16" width="44" height="38" rx="19" fill="#E2AE8A" stroke="{L.LINE}" stroke-width="5"/>
  <rect x="88" y="62" width="40" height="36" rx="18" fill="#E2AE8A" stroke="{L.LINE}" stroke-width="5"/>
  <rect x="-140" y="40" width="58" height="40" rx="20" fill="#E2AE8A" stroke="{L.LINE}" stroke-width="5" transform="rotate(-30 -110 60)"/>
</g></g>'''


def notes_card():
    rows = ""
    for i, day in enumerate(["Mon", "Tue", "Wed"]):
        y = 126 + i * 86
        rows += (f'<rect x="30" y="{y}" width="560" height="72" rx="22" fill="#F3FAF8"/>'
                 f'<rect x="44" y="{y+12}" width="112" height="48" rx="16" fill="{L.TEAL_L}"/>'
                 f'<text x="100" y="{y+47}" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="34" fill="{L.TEAL_D}">{day}</text>'
                 f'<text x="184" y="{y+50}" font-family="Fredoka" font-weight="500" font-size="44" fill="{L.INK}">limping</text>')
    return f'''
<g id="notes" opacity="0" transform="translate(50 446)">
  <g filter="url(#shadow)"><rect x="0" y="0" width="620" height="400" rx="40" fill="#fff" stroke="#CFE7E0" stroke-width="4"/></g>
  <circle cx="66" cy="64" r="30" fill="{L.TEAL}"/>
  <g transform="translate(66 67) scale(.44)" fill="#fff"><ellipse cx="0" cy="10" rx="26" ry="22"/><ellipse cx="-26" cy="-18" rx="10" ry="13"/>
    <ellipse cx="-9" cy="-30" rx="10" ry="13"/><ellipse cx="9" cy="-30" rx="10" ry="13"/><ellipse cx="26" cy="-18" rx="10" ry="13"/></g>
  <text x="112" y="78" font-family="Fredoka" font-weight="600" font-size="40" fill="{L.INK}">Bella · Symptom notes</text>
  {rows}
</g>'''


def sigh_puff():
    return f'''
<g id="sigh" opacity="0">
  <circle cx="0" cy="0" r="24" fill="#fff" stroke="#E6D6BE" stroke-width="4"/><circle cx="30" cy="-14" r="18" fill="#fff" stroke="#E6D6BE" stroke-width="4"/>
  <circle cx="56" cy="-30" r="12" fill="#fff" stroke="#E6D6BE" stroke-width="4"/>
</g>
<path id="tear" d="M 0 -18 C 10 -4, 14 6, 0 14 C -14 6, -10 -4, 0 -18 Z" fill="#9ED6F2" stroke="#6FB2D6" stroke-width="3" opacity="0"/>'''


SVG = f'''
{home_set()}{vet_set()}{vet_hands()}{zoom_fx()}
{L.bella_svg()}
{sigh_puff()}{phone_hand()}{notes_card()}'''

OVERLAY = (L.caption_html("cap1", "Her at home, for 3 days:") + L.caption_html("cap2", "Her at the vet:") +
           L.caption_html("cap3", "Me: I have receipts.") + L.tag_html("Notes to show your vet · petcareapp.org"))

JS = r"""
function render(t){
  const home=t<2.6, vet=!home;
  set('setHome',{opacity:home?1:0}); set('setVet',{opacity:vet?1:0});
  set('vetHands',{opacity:vet?1:0});
  show('cap1',t<2.6?1:0); show('cap2',t>=2.6&&t<5.2?1:0); show('cap3',t>=5.2?1:0);
  show('tag',seg(t,7.6,7.75));
  let P={};
  if(home){
    // limping towards the camera on three legs, already mid-hop at frame 0
    const w=seg(t,0,1.85), ph=(t+0.13)/0.5, k=ph%1, odd=Math.floor(ph)%2;
    const hop=Math.sin(Math.PI*k);
    P={x:540,y:lerp(1420,1530,w),s:lerp(1.02,1.2,w),bob:t<1.85?-26*hop:0,tilt:t<1.85?(odd?4:-4)*hop:0,
       legR:-38+5*Math.sin(t*9),lenR:.5,legL:t<1.85?-4*hop:0,
       brow:1,lid:0,eyeS:1.1,shine:1,lookY:-7,mouth:'frown',earL:-12,earR:-12,tail:-10+6*Math.sin(t*5),hr:(odd?3:-3)*hop};
    if(t>=1.85){
      const f=seg(t,1.85,2.05), b=seg(t,2.05,2.3);
      P=Object.assign(P,{lie:f>0.35?1:0,sy:f<0.35?lerp(1,.8,f/.35):lerp(.82,1,out(b)),sx:f<0.35?lerp(1,1.12,f/.35):lerp(1.1,1,out(b)),
        hy:f<0.35?60*f/.35:lerp(60,215,out(seg(t,1.9,2.1))),legR:0,lenR:1,lid:lerp(0,.45,seg(t,2.1,2.4)),lookY:0,eyeS:1,shine:.6,
        earL:-20,earR:-20,tail:-20+5*Math.sin(t*3)});
      if(t>2.3) P.sy=1+0.02*Math.sin((t-2.3)*7);
    }
    bella(P);
    const ty=seg(t,0.7,1.6);
    set('tear',{opacity:t>0.7&&t<1.85?1-seg(t,1.55,1.85):0,
      transform:`translate(${P.x-118*P.s} ${P.y+P.bob-(470-10-ty*80)*P.s}) scale(${P.s*1.2})`});
    const sp=seg(t,2.12,2.6);
    set('sigh',{opacity:t>2.12?1-seg(t,2.45,2.6):0,transform:`translate(${600+130*sp} ${1530-235*1.2-40-70*sp}) scale(${.8+.8*out(sp)})`});
  } else {
    set('tear',{opacity:0}); set('sigh',{opacity:0});
  }
  if(vet){
    // zoomies round the table, slowing down after 5.2 s and landing at x=690
    const tz=t-2.6, a=tz*2*Math.PI*1.6, endP=seg(t,5.2,5.5);
    const z=Math.sin(a), vx=-Math.sin(a), dir=vx>=0?1:-1;
    let x=540+210*Math.cos(a), y=1478+18*z, s=1.06+.06*z;
    x=lerp(x,690,out(endP)); y=lerp(y,1478,out(endP)); s=lerp(s,1.1,out(endP));
    const zoom=t<5.45;
    // a twirl in the air now and then
    const tw=(t>3.55&&t<3.95)?seg(t,3.55,3.95):(t>4.55&&t<4.95)?seg(t,4.55,4.95):0;
    P={x,y,s,flip:zoom?dir:1,sx:zoom?1+.08*Math.abs(vx):1,bob:zoom?-44*Math.abs(Math.sin(tz*11))-(tw>0?120*Math.sin(Math.PI*tw):0):0,
       tilt:zoom&&tw===0?9*dir:0,spin:tw>0?360*io(tw)*dir:0,eyes:zoom?'happy':'open',mouth:zoom?'open':'smile',
       tongue:zoom?6*Math.sin(tz*26):0,earL:zoom?16+14*Math.sin(tz*24):0,earR:zoom?16+14*Math.cos(tz*24):0,tail:zoom?28*Math.sin(tz*32):10*Math.sin(t*8),
       legL:zoom?20*Math.sin(tz*26):0,legR:zoom?20*Math.cos(tz*26):0,hr:zoom?4*Math.sin(tz*13):0};
    set('zoomFx',{opacity:t<5.4?1-seg(t,5.2,5.4):0});
    set('zfRing',{'stroke-dashoffset':-tz*1100}); set('zfRing2',{'stroke-dashoffset':tz*900});
    for(const [id,ph] of [['d1',0],['d2',.33],['d3',.66]]){const q=((tz*2.4+ph)%1);set(id,{r:12+20*q,opacity:(1-q)*.9});}
    set('streaks',{opacity:zoom&&tw===0?.85:0,transform:`translate(${x-dir*170*s} ${y+P.bob-300*s}) scale(${dir} 1)`});
    set('vetHands',{transform:`translate(${1.5*Math.sin(t*41)} ${1.5*Math.cos(t*37)})`});
    if(t>=5.2){
      // phone comes in, card pops out, Bella sees it and covers her eyes
      const ph=out(seg(t,5.2,5.55));
      set('phone',{opacity:1,transform:`translate(${lerp(-460,0,ph)} ${lerp(340,0,ph)})`});
      const c=seg(t,5.62,5.95), cs=c<1?Math.min(back(c),1.04):1;
      set('notes',{opacity:c>0?1:0,transform:`translate(${lerp(210,50,cs)} ${lerp(1180,446,cs)}) scale(${lerp(.12,1,cs)})`});
      if(t>=5.45){
        const look=io(seg(t,5.85,6.2)), wide=seg(t,6.2,6.35), cov=io(seg(t,6.55,7.05));
        const peek=t>7.75&&t<8.55?Math.sin(Math.PI*seg(t,7.75,8.55)):0;
        P=Object.assign(P,{eyes:'open',hr:lerp(-11*look,0,cov),lookX:-12*look*(1-cov),lookY:-12*look*(1-cov),eyeS:1+.15*wide,shine:wide,
          mouth:wide>0?'o':'smile',brow:wide>0?.6:0,earL:lerp(0,-16,wide),earR:lerp(0,-16,wide),
          legL:lerp(0,173,cov),legR:lerp(0,-173,cov)+peek*-40,hy:lerp(0,112,cov),
          tail:-18+8*Math.sin(t*9),bob:cov>0.99?2*Math.sin(t*18):0,tilt:cov>0.99?1.5*Math.sin(t*6):0});
      }
    } else { set('phone',{opacity:0}); set('notes',{opacity:0}); }
    bella(P);
  } else { set('zoomFx',{opacity:0}); set('phone',{opacity:0}); set('notes',{opacity:0}); }
}
"""

HTML = L.page(SVG, OVERLAY, JS)

if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--stills":
        times = [float(x) for x in args[2].split(",")]
        for pth in L.stills(HTML, times, args[1]):
            print(pth)
    else:
        out = args[0] if args else "bella-perfect-patient.mp4"
        audio = args[1] if len(args) > 1 else None
        print(L.render(HTML, SCENES, out, audio))
