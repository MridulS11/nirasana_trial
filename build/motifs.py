import math, random, json
exec(open(os.path.join(HERE, 'colours.py'), encoding='utf-8').read())
PINK='#EFBFC4'

def P(d,cls='ink',extra='',delay=0):
    st=f'animation-delay:{delay}s' if cls=='ink' else ''
    return f'<path class="{cls}" pathLength="1" d="{d}" style="{st}" {extra}/>'
def C(x,y,r,delay=0,fill=None):
    f=f' style="fill:{fill}"' if fill else ''
    return f'<circle cx="{x}" cy="{y}" r="{r}"{f}/>'
def line(paths,delay,w=2.2,color='var(--line)'):
    return f'<g fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">'+''.join(P(d,delay=delay+i*.06) for i,d in enumerate(paths))+'</g>'

# elephant, faces right, box 240x190, feet at y=180
ELE=['M40 92C44 52 90 34 130 45C148 28 186 30 198 55C212 70 210 95 214 116C218 140 214 164 228 168C238 170 240 158 231 158C244 150 252 170 240 179C222 191 200 180 197 155C195 136 189 122 178 113L172 130L176 180L150 180L145 141C130 148 106 148 91 141L87 180L63 180L60 136C46 126 38 110 40 92',
 'M152 55C128 58 124 106 150 114C170 108 176 68 152 55','M147 68C136 76 136 96 149 102','M187 112C190 131 207 142 224 134C208 131 199 122 198 108','M180 71q6-6 12 0','M41 94C26 106 30 126 22 142l-5 9m5-9l4 10',
 'M84 45L89 100Q108 114 130 100L127 45','M91 56L94 92Q108 101 123 92L121 56','M108 64l8 12l-8 12l-8-12z','M95 101v10m12-6v11m12-15v10','M66 172h19M153 172h20','M186 44q-14 10-6 22','M70 141q18 8 40 0']
# tiger, faces left, box 270x160, feet at y=150
TIG=['M40 46C34 30 46 22 55 34C64 29 76 29 84 35C94 24 108 32 99 48C107 62 104 84 90 95C79 106 61 106 50 97C36 86 33 62 40 46',
 'M99 52C126 42 168 54 204 53C232 54 244 76 236 100C232 112 228 118 230 128L236 150L214 150L206 120C196 122 184 120 176 112L172 130L178 150L156 150L152 116C136 120 118 118 106 110L100 128L98 150L76 150L82 122L80 101',
 'M232 68C262 62 272 34 258 22C250 16 240 24 248 31','M52 58q7-7 14 0q-7 6-14 0','M76 58q7-7 14 0q-7 6-14 0','M66 73h11l-5.500 7z','M71.500 80v6m0 0q-8 8-14 1m14-1q8 8 14 1',
 'M50 78L24 74M50 85L26 90M93 78l26-4M93 85l24 5','M66 34l3 12M74 33v14','M120 52q8 16-2 30M142 55q10 18 0 38M166 58q10 16 2 34M190 56q10 18 0 36M213 58q8 14 2 30','M254 24l9 8M262 40l8 2','M80 143h16M158 143h18M216 143h18']
def elephant(x,y,s,delay,flip=False):
    t=f'translate({x+240*s if flip else x} {y}) scale({-s if flip else s} {s})'
    return f'<g transform="{t}">'+line(ELE,delay,2.2/s)+'</g>'
def peacock(x,y,flip,delay):
    body=['M-20 -28C-18 -48 4 -56 22 -50C40 -62 22 -76 34 -92C38 -102 53 -102 54 -90L68 -85L53 -82C46 -74 47 -66 51 -58C58 -40 44 -12 18 -9C0 -7 -16 -15 -20 -28','M40 -99L32 -116M43 -100L43 -119M47 -99L55 -115','M-6 -30Q12 -44 30 -30Q14 -14 -6 -30','M6 -9L3 6m-7 0h13M19 -10v16m-6 0h13']
    tail=['M-16 -38C-70 -30 -104 40 -112 190C-82 176 -40 100 -4 -12','M-16 -34C-58 -10 -86 60 -112 190','M-14 -28C-46 10 -66 70 -92 160','M-10 -20C-30 20 -36 60 -52 120']
    eyes=''.join(f'<ellipse cx="{a}" cy="{b}" rx="7" ry="10" transform="rotate(28 {a} {b})" fill="var(--bg)" stroke="var(--leaf)" stroke-width="2"/><circle cx="{a}" cy="{b+2}" r="3.500" fill="var(--gold)"/>' for a,b in [(-58,22),(-82,66),(-52,62),(-96,112),(-72,108),(-99,156),(-38,26)])
    dots=''.join(f'<circle cx="{a}" cy="{b}" r="3" fill="var(--gold)"/>' for a,b in [(32,-118),(43,-121),(55,-117)])
    return f'<g transform="translate({x} {y}) scale({-1 if flip else 1} 1)"><g class="tail" style="transform-origin:-10px -30px">'+line(tail,delay+.3,1.8,'var(--leaf)')+f'<g class="late">{eyes}</g></g>'+line(body,delay,2.2)+dots+f'<circle cx="43" cy="-90" r="2.500" fill="var(--line)"/></g>'

def vimana(cx,base,delay):
    ps=[f'M{cx-95} {base}V{base-70}H{cx+95}V{base}',f'M{cx-22} {base}V{base-44}q22-22 44 0V{base}']
    ps+= [f'M{cx+dx} {base-8}V{base-62}' for dx in (-72,-50,50,72)]
    y=base-70; w=92
    for i in range(7):
        ps.append(f'M{cx-w} {y}H{cx+w}L{cx+w-8} {y-22}H{cx-w+8}Z')
        ps.append(''.join(f'M{cx-w+14+k*(2*w-28)/4:.0f} {y-4}q6-20 12 0' for k in range(5) ) if i<4 else f'M{cx-6} {y-4}q6-20 12 0')
        y-=28; w-=10
    ps+= [f'M{cx-24} {y+6}C{cx-44} {y-30} {cx-14} {y-48} {cx} {y-48}C{cx+14} {y-48} {cx+44} {y-30} {cx+24} {y+6}Z',f'M{cx} {y-48}v-24m-7 8h14']
    return line(ps,delay,1.6)
def wheel(cx,cy,r,delay):
    s=f'<g class="spin" style="transform-origin:{cx}px {cy}px" fill="none" stroke="var(--line)" stroke-width="1.600">'
    s+=f'<circle cx="{cx}" cy="{cy}" r="{r}"/><circle cx="{cx}" cy="{cy}" r="{r*.84:.1f}"/><circle cx="{cx}" cy="{cy}" r="{r*.24:.1f}"/><circle cx="{cx}" cy="{cy}" r="{r*.1:.1f}"/>'
    for i in range(8):
        a=i*math.pi/4
        s+=f'<path d="M{cx} {cy-r*.24:.1f}Q{cx+r*.14:.1f} {cy-r*.55:.1f} {cx} {cy-r*.84:.1f}Q{cx-r*.14:.1f} {cy-r*.55:.1f} {cx} {cy-r*.24:.1f}" transform="rotate({i*45} {cx} {cy})"/><path d="M{cx} {cy-r*.24:.1f}V{cy-r*.84:.1f}" transform="rotate({i*45+22.5} {cx} {cy})"/>'
    for i in range(32):
        a=i*math.pi/16; s+=f'<circle cx="{cx+r*.92*math.cos(a):.1f}" cy="{cy+r*.92*math.sin(a):.1f}" r="{r*.035:.1f}"/>'
    return s+'</g>'
def chariot(cx,base,delay):
    ps=[f'M{cx-100} {base-30}H{cx+100}V{base-62}H{cx-100}Z',f'M{cx-78} {base-62}V{base-150}H{cx+78}V{base-62}',f'M{cx-26} {base-62}V{base-122}q26-24 52 0V{base-62}']
    ps+=[f'M{cx+dx} {base-62}V{base-150}' for dx in (-58,-40,40,58)]
    ps+=[f'M{cx-100} {base-150}Q{cx} {base-172} {cx+100} {base-150}L{cx+84} {base-164}H{cx-84}Z']
    y=base-168; w=68
    for i in range(3):
        ps.append(f'M{cx-w} {y}H{cx+w}L{cx+w-10} {y-24}H{cx-w+10}Z'); y-=28; w-=17
    ps.append(f'M{cx-18} {y+4}Q{cx-24} {y-30} {cx} {y-34}Q{cx+24} {y-30} {cx+18} {y+4}M{cx} {y-34}v-18')
    return line(ps,delay,1.6)+wheel(cx-62,base-32,32,delay)+wheel(cx+62,base-32,32,delay)

# gateway (Sanchi-style torana)
def beam(y,delay):
    x0,x1=318,1122
    ps=[f'M{x0} {y}Q720 {y-22} {x1} {y}',f'M{x0} {y+26}Q720 {y+4} {x1} {y+26}',
        f'M{x0} {y}C{x0-46} {y-6} {x0-46} {y+48} {x0-10} {y+44}C{x0+14} {y+40} {x0+8} {y+14} {x0-8} {y+18}C{x0-18} {y+22} {x0-12} {y+32} {x0-5} {y+29}',
        f'M{x1} {y}C{x1+46} {y-6} {x1+46} {y+48} {x1+10} {y+44}C{x1-14} {y+40} {x1-8} {y+14} {x1+8} {y+18}C{x1+18} {y+22} {x1+12} {y+32} {x1+5} {y+29}']
    fill=f'<path d="M{x0} {y}Q720 {y-22} {x1} {y}V{y+26}Q720 {y+4} {x0} {y+26}Z" fill="var(--card)"/>'
    lot=''.join(f'<circle cx="{x}" cy="{y+13-11*(1-((x-720)/402)**2):.1f}" r="5" fill="none" stroke="var(--gold)" stroke-width="1.500"/>' for x in range(470,1000,50))
    return fill+line(ps,delay,2.4,'var(--gold)')+lot
def gateway():
    s=''
    for x in (390,1020):
        s+=f'<rect x="{x}" y="150" width="30" height="610" fill="var(--card)"/>'
        s+=line([f'M{x} 760V150M{x+30} 760V150',f'M{x-14} 760h58v-22h-58z',f'M{x-8} 738h46v-16h-46z',f'M{x+9} 700V300M{x+21} 700V300',f'M{x-8} 290h46l-8-18h-30z',f'M{x} 700q15-20 30 0M{x} 310q15 20 30 0'],1.0,2,'var(--gold)')
        s+=''.join(f'<circle cx="{x+15}" cy="{y}" r="9" fill="var(--card)" stroke="var(--gold)" stroke-width="1.500"/><circle cx="{x+15}" cy="{y}" r="3" fill="var(--gold)"/>' for y in (370,500,630))
    for x in range(470,1000,100):
        s+=line([f'M{x} 138v32M{x+30} 138v32',f'M{x} 190v32M{x+30} 190v32'],1.4,1.6,'var(--gold)')
    s+=beam(112,1.2)+beam(166,1.35)+beam(220,1.5)
    pet=''.join(f'<path d="M720 92Q{720+dx*.4:.0f} {92-h*.8:.0f} {720+dx} {92-h}Q{720+dx*1.1:.0f} {92-h*.3:.0f} 720 92Z"/>' for dx,h in [(-46,16),(-30,32),(0,42),(30,32),(46,16)])
    return s+f'<g fill="{PINK}" stroke="var(--gold)" stroke-width="1.500">{pet}</g>'

def flower(x,y,r,c):
    return ''.join(f'<circle cx="{x+r*.6*math.cos(a*math.pi/4):.1f}" cy="{y+r*.6*math.sin(a*math.pi/4):.1f}" r="{r*.55:.1f}" fill="{c}"/>' for a in range(8))+f'<circle cx="{x}" cy="{y}" r="{r*.45:.1f}" fill="{GOLD}"/>'
def toran():
    s='<g class="drop">'
    n=13; xs=[432+i*(576/(n-1)) for i in range(n)]
    top=lambda x: 246-22*(1-((x-720)/402)**2)
    s+=f'<path d="M432 {top(432):.0f}'+''.join(f'Q{(a+b)/2:.0f} {top(a)+24:.0f} {b:.0f} {top(b):.0f}' for a,b in zip(xs,xs[1:]))+'" fill="none" stroke="var(--gold)" stroke-width="2"/>'
    for i,x in enumerate(xs):
        y=top(x); ln=[96,62,44,58,34,30,28,30,34,58,44,62,96][i]
        g=f'<path d="M{x:.0f} {y:.0f}v{ln}" stroke="{GOLD}"/>'
        for k in range(max(1,int(ln//17))): g+=flower(round(x),round(y+8+k*17),9,[MARI,PINK,JAS,MARI,ROSE][(k+i)%5] )
        g+=f'<path d="M{x:.0f} {y+ln:.0f}q12 15 0 36q-12-21 0-36z" fill="{LEAF}"/>'
        s+=f'<g class="sway" style="transform-origin:{x:.0f}px {y:.0f}px;animation-delay:-{i*.41:.2f}s">{g}</g>'
    return s+'</g>'

PETAL='M0 0C10-14 24-8 20 6C16 18 4 14 0 0z'
random.seed(11)
def petals(n,cls,x0,x1,y0,dur,dmax):
    s=''
    for _ in range(n):
        s+=f'<g transform="translate({random.randint(x0,x1)} {y0+random.randint(-30,30)})"><g class="{cls}" style="animation-duration:{dur+random.random()*2:.2f}s;animation-delay:{random.random()*dmax:.2f}s"><path d="{PETAL}" transform="rotate({random.randint(0,360)}) scale({random.choice([.6,.8,1,1.15])})" fill="{random.choice([ROSE,MARI,PINK,PINK,JAS])}" stroke="var(--gold)" stroke-width=".4"/></g></g>'
    return s

def kolam():
    s='<g transform="translate(720 790) scale(1.55 .42) translate(-120 -120)">'
    for i in range(-3,4):
        for j in range(-3,4):
            if abs(i)+abs(j)<=3: s+=f'<circle cx="{120+i*30}" cy="{120+j*30}" r="3" fill="var(--line)"/>'
    d='M120 15'+''.join(f'A24 24 0 0 1 {x} {y}' for x,y in [(150,60),(180,90),(225,120),(180,150),(150,180),(120,225),(90,180),(60,150),(15,120),(60,90),(90,60),(120,15)])
    loops='M120 120C70 80 90 40 120 45C150 40 170 80 120 120C160 70 200 90 195 120C200 150 160 170 120 120C170 160 150 200 120 195C90 200 70 160 120 120C80 170 40 150 45 120C40 90 80 70 120 120'
    s+=f'<g fill="none" stroke="var(--line)" stroke-width="2.200">{P(d,delay=0)}{P(loops,delay=.3)}</g>'
    return s+'</g>'
def urli():
    s=f'<path d="M620 752Q632 826 720 826T820 752Z" fill="{GOLD}"/><path d="M690 826h60l10 12h-80z" fill="{GOLD}"/><ellipse cx="720" cy="752" rx="104" ry="24" fill="{GOLD}"/><ellipse cx="720" cy="752" rx="91" ry="17" fill="{GREEN}"/>'
    s+=''.join(f'<ellipse class="ripple" cx="720" cy="752" rx="58" ry="11" fill="none" stroke="{JAS}" style="animation-delay:{i}s;transform-origin:720px 752px"/>' for i in range(3))
    s+=''.join(f'<path d="{PETAL}" transform="translate({x} {y}) rotate({r}) scale(.7 .5)" fill="{c}"/>' for x,y,r,c in [(660,750,20,ROSE),(690,758,200,PINK),(748,746,90,MARI),(772,756,0,PINK),(715,744,140,JAS)])
    # lotus
    s+=''.join(f'<path d="M722 756Q{722+dx*.3:.0f} {756-h} {722+dx} {756-h}Q{722+dx} {752} 722 756Z" fill="{PINK}" stroke="{ROSE}" stroke-width="1"/>' for dx,h in [(-30,12),(30,12),(-18,22),(18,22),(0,27)])
    s+=f'<g fill="none" stroke="var(--bg)" stroke-width="1.500" opacity=".7"><path d="M634 772q86 30 172 0"/>'+''.join(f'<path d="M{x} 786l8 12l8-12"/>' for x in range(664,770,18))+'</g>'
    return s
def diya(x,y):
    return f'<circle class="glow" cx="{x}" cy="{y-28}" r="46" fill="url(#g)"/><g class="flame" style="transform-origin:{x}px {y-8}px"><path d="M{x} {y-48}C{x+14} {y-26} {x+14} {y-10} {x} {y-6}C{x-14} {y-10} {x-14} {y-26} {x} {y-48}z" fill="{MARI}"/><path d="M{x} {y-28}q8 14 0 20q-8-6 0-20z" fill="{JAS}"/></g><path d="M{x-34} {y-8}Q{x-22} {y+22} {x} {y+22}T{x+34} {y-8}Q{x} {y+4} {x-34} {y-8}z" fill="#8A4A2B" stroke="{GOLD}" stroke-width="2"/>'

def frieze():
    s=f'<path d="M0 838H1440M0 892H1440" stroke="var(--gold)" stroke-width="1.500"/>'
    mini=''.join(f'<path d="{d}"/>' for d in ELE[:6])
    for i in range(16):
        s+=f'<g transform="translate({14+i*90} 843) scale(.245)" fill="none" stroke="var(--line)" stroke-width="6" stroke-linejoin="round">{mini}</g>'
        s+=f'<path d="M{i*90+2} 878q-10-10 0-24q10 14 0 24z" fill="{PINK}"/>'
    s+=''.join(f'<path d="M{x} 892q12 14 24 0" fill="none" stroke="var(--gold)"/>' for x in range(0,1440,24))
    return s

scene=(f'<defs><radialGradient id="g"><stop offset="0" stop-color="{MARI}" stop-opacity=".7"/><stop offset="1" stop-color="{MARI}" stop-opacity="0"/></radialGradient></defs>'
 +'<path d="M0 760H1440" stroke="var(--gold)" stroke-width="1.500"/>'
 +'<g opacity=".55">'+vimana(150,760,1.6)+chariot(1295,760,1.8)+'</g>'
 +'<g class="rise">'+gateway()+'</g>'
 +toran()
 +peacock(352,110,False,2.2)+peacock(1088,110,True,2.4)
 +f'<g>'+f'<g transform="translate(58 616) scale(1.2)"><path d="{ELE[0]}" fill="var(--bg)"/></g>'+elephant(58,616,.8*1.5,2.0)+'</g>' if False else '')
ele=f'<g transform="translate(62 544) scale(1.2)"><path d="{ELE[0]}" fill="var(--bg)"/></g>'+elephant(62,544,1.2,2.0)
tig=f'<g transform="translate(1066 580) scale(1.2)"><path d="{TIG[1]}" fill="var(--bg)"/><path d="{TIG[0]}" fill="var(--bg)"/>'+line(TIG,2.3,1.85)+'</g>'
scene=(f'<defs><radialGradient id="g"><stop offset="0" stop-color="{MARI}" stop-opacity=".7"/><stop offset="1" stop-color="{MARI}" stop-opacity="0"/></radialGradient></defs>'
 +'<path d="M0 760H1440" stroke="var(--gold)" stroke-width="1.500"/>'
 +'<g opacity=".6">'+vimana(150,640,1.6)+chariot(1295,640,1.8)+line(['M36 640H264','M1180 640H1410'],1.6,1.6)+'</g>'
 +'<g class="rise">'+gateway()+'</g>'+toran()
 +peacock(352,110,False,2.2)+peacock(1088,110,True,2.4)
 +ele+tig+kolam()+diya(505,782)+diya(935,782)+urli()+frieze())

