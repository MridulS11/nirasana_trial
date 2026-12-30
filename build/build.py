"""Builds index.html. Run from anywhere: python3 build/build.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'hero.py'), encoding='utf-8').read())
import os, random, math
random.seed(21)
OUT=os.path.join(HERE, os.pardir, '')

def S(vb,inner,cls='',extra=''):
    return f'<svg class="{cls}" viewBox="{vb}" {extra}>{inner}</svg>'
HIDE='aria-hidden="true" focusable="false"'

# ---------- gateway, parametrised so phones get a taller, narrower one ----------
def gate(half,base,pk=1.0,strands=15):
    top=200; pl,pr=800-half-18,800+half-18
    f=lambda y: 400+(y-400)*((base-60)-400)/(770-400)
    s=''
    for x in (pl,pr):
        s+=f'<rect x="{x}" y="{top}" width="36" height="{base-top}" fill="url(#pillar)" stroke="#7A5A2C"/>'
        s+=''.join(f'<path d="M{x+d} 420V{base-60}" stroke="{WINE}" stroke-width="1.4" opacity=".7"/>' for d in (10,18,26))
        for y,w,h in [(base-22,76,22),(base-40,62,18),(base-54,50,14),(396,62,16),(380,76,16)]:
            s+=f'<rect x="{x+18-w/2}" y="{y}" width="{w}" height="{h}" rx="3" fill="{G3}" stroke="#7A5A2C"/>'
        s+=''.join(f'<circle cx="{x+18}" cy="{f(y):.0f}" r="17" fill="{G3}" stroke="#7A5A2C"/><circle cx="{x+18}" cy="{f(y):.0f}" r="10" fill="{WINE}"/>'+flower(x+18,round(f(y)),9,PINK) for y in (480,600,720))
    x0,x1=800-half-50,800+half+50
    for k in range(int((2*half-110)//90)+1):
        x=800-(int((2*half-110)//90)*90+37)/2+k*90
        for y in (222,280):
            s+=''.join(f'<rect x="{x+d:.0f}" y="{y-2}" width="9" height="34" fill="url(#pillar)"/>' for d in (0,28))
    for y in (190,248,306):
        path=f'M{x0} {y}Q800 {y-22} {x1} {y}'
        s+=f'<path d="{path}V{y+34}Q800 {y+12} {x0} {y+34}Z" fill="{G3}" stroke="#7A5A2C" stroke-width="1.5"/>'
        s+=f'<path d="M{x0+10} {y+8}Q800 {y-14} {x1-10} {y+8}M{x0+10} {y+27}Q800 {y+5} {x1-10} {y+27}" fill="none" stroke="{JAS}" stroke-width="1.2" opacity=".8"/>'
        n=int((x1-x0-100)//45)
        for i in range(n+1):
            x=800-n*22.5+i*45; yy=y+17-11*(1-((x-800)/(half+50))**2)
            s+=f'<circle cx="{x:.0f}" cy="{yy:.1f}" r="7" fill="{WINE}" stroke="{JAS}" stroke-width="1.2"/><circle cx="{x:.0f}" cy="{yy:.1f}" r="2.4" fill="#F0DBA6"/>'
        for ex,m in [(x0,1),(x1,-1)]:
            s+=f'<g transform="translate({ex} {y}) scale({m} 1)"><path d="M2 0C-52-10-58 56-12 56C22 56 22 16-4 16C-22 18-18 40-4 36" fill="none" stroke="{G3}" stroke-width="11" stroke-linecap="round"/><circle cx="-8" cy="27" r="5" fill="{ROSE}"/></g>'
    pet=''.join(f'<path d="M800 172Q{800+dx*.4:.0f} {172-h*.8:.0f} {800+dx} {172-h}Q{800+dx*1.1:.0f} {172-h*.3:.0f} 800 172Z"/>' for dx,h in [(-86,20),(-62,42),(-34,56),(0,68),(34,56),(62,42),(86,20)])
    s+=f'<g fill="{PINK}" stroke="{ROSE}" stroke-width="1.5">{pet}</g><path d="M722 172Q800 196 878 172Z" fill="{G3}"/>'
    g=f'<g class="enter rise">{s}</g>'
    # garland
    full=[132,92,60,52,38,32,26,24,26,32,38,52,60,92,132]
    lens=full if strands==15 else [110,70,46,32,26,22,26,32,46,70,110]
    a,b=pl+52,pr-16
    xs=[a+i*((b-a)/(strands-1)) for i in range(strands)]
    tp=lambda x: 340-11*(1-((x-800)/(half+50))**2)
    t='<g class="enter drop">'
    t+=f'<path d="M{xs[0]:.0f} {tp(xs[0]):.0f}'+''.join(f'Q{(p+q)/2:.0f} {tp(p)+28:.0f} {q:.0f} {tp(q):.0f}' for p,q in zip(xs,xs[1:]))+f'" fill="none" stroke="{MARI}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 9"/>'
    for i,x in enumerate(xs):
        y=tp(x); ln=lens[i]
        q=f'<path d="M{x:.0f} {y:.0f}v{ln}" stroke="{GOLD}"/>'
        for k in range(max(1,int(ln//18))): q+=flower(round(x),round(y+9+k*18),10,[MARI,PINK,JAS,MARI,ROSE][(k+i)%5])
        q+=f'<path d="M{x:.0f} {y+ln:.0f}q13 16 0 38q-13-22 0-38z" fill="{LEAF}"/>'
        t+=f'<g class="sway" style="transform-origin:{x:.0f}px {y:.0f}px;animation-delay:-{i*.41:.2f}s">{q}</g>'
    t+='</g>'
    birds=''
    for x,flip,d in [(800-half-42,False,1.2),(800+half+42,True,1.35)]:
        birds+=f'<g class="enter appear" transform="translate({x} 190) scale({pk}) translate({-x} -190)">{big_peacock(x,flip,d)}</g>'
    return g+t+birds

gate_wide=S('180 40 1240 790',gate(432,830),'gate-art gate-wide',HIDE)
gate_tall=S('408 60 784 1220',gate(290,1280,.8,11),'gate-art gate-tall',HIDE)

# ---------- floor: frieze, water, lamps ----------
def floor():
    mini=''.join(f'<path d="{d}"/>' for d in ELE[:6])
    s=f'<rect x="-900" y="830" width="3400" height="82" fill="var(--card)"/><path d="M-900 830H2500M-900 838H2500" stroke="{GOLD}" stroke-width="1.5"/>'
    for x0 in (-786,-386,14,1200,1614,2014):
        for i in range(4):
            x=x0+i*100
            s+=f'<g transform="translate({x} 858) scale(.27)" fill="none" stroke="var(--line)" stroke-width="6" stroke-linejoin="round">{mini}</g><path d="M{x+84} 898q-11-12 0-28q11 16 0 28z" fill="{PINK}"/>'
    s+=''.join(f'<path d="M{x} 848q10 12 20 0" fill="none" stroke="var(--gold)"/>' for x in range(-900,2500,20))
    w=water().replace('x="0" y="912" width="1600"','x="-900" y="912" width="3400"').replace('M0 912H1600','M-900 912H2500')
    return (s+w+diya(548,880)+diya(1052,880)+diya(468,866)+diya(1132,866)
            +'<g transform="translate(80 84)">'+kolam()+'</g><g transform="translate(80 66)">'+urli()+'</g>')

def lamp_svg(cls,ln,delay,sc):
    return S(f'-60 0 120 {ln+112}',lamp(0,ln,delay,sc),f'lamp {cls}',HIDE)

# ---------- petals handled by canvas; static backdrop ----------
halo_svg=S('300 0 1000 1000',halo(800,500,.32),'halo',HIDE)
skyline_svg=S('0 480 1600 350',f'<g fill="var(--gold)" opacity=".13">{skyline}</g><g opacity=".45">{wheel(262,742,86,0)}{wheel(1338,742,86,0)}</g>','skyline',HIDE+' preserveAspectRatio="xMidYMax slice"')
parrots=S('0 0 1600 260',parrot(150,-2,17,.9)+parrot(196,-3.2,17,.65)+parrot(118,-11,23,.7),'parrots',HIDE+' preserveAspectRatio="xMidYMin slice"')
curt=S('0 0 310 620',curtain(False),'curtain-art',HIDE+' preserveAspectRatio="xMinYMin meet"')
val=S('0 0 1600 40',valance(),'valance',HIDE+' preserveAspectRatio="xMinYMin slice"')
ele=S('28 572 346 262',big_elephant(),'animal elephant',HIDE)
tig=S('1222 626 366 208',big_tiger(),'animal tiger',HIDE)

flourish_svg=S('560 556 480 56',flourish,'flourish',HIDE)

# ---------- loader ----------
thali_svg=S('-430 -385 860 620',
    '<g transform="translate(0 30)">'
    '<circle class="trail" r="66" cx="0" cy="-16" pathLength="1" fill="none" stroke="#FFD58A" stroke-width="7" stroke-linecap="round" opacity=".6"/>'
    f'<g class="aarti"><circle class="breathe" cx="0" cy="-70" r="230" fill="url(#aura)"/><g transform="scale(.475) translate(-1440 -520)">{plate4()}</g></g></g>',
    'loader-thali','role="img" aria-label="A brass aarti thali with a lit diya, incense and flowers, circling slowly"')
def swag():
    s=f'<path d="M0 0H1600V18'+'q-40 46-80 0'*20+f'Z" fill="#2E0C15"/><path d="M1600 18'+'q-40 46-80 0'*20+f'" fill="none" stroke="{G3}" stroke-width="4"/>'
    for x in range(80,1600,80):
        s+=f'<g class="sway" style="transform-origin:{x}px 20px;animation-delay:-{x%9*.2:.1f}s"><path d="M{x} 20v54" stroke="{GOLD}"/>'+flower(x,44,13,MARI)+flower(x,68,13,PINK)+f'<path d="M{x} 78q14 18 0 40q-14-22 0-40z" fill="{LEAF}"/></g>'
    return s
swag_svg=S('0 0 1600 124',swag(),'loader-swag',HIDE+' preserveAspectRatio="xMidYMin slice"')
loader_halo=S('300 20 1000 1000',f'<g style="--gold:#D9B877">{halo(800,520,.28)}</g>','loader-halo',HIDE)

# ---------- courtyard ----------
temple_svg=S('118 6 214 352',
    vimana(225,356,0).replace('v-24m-7 8h14','v-5m-9 0h18m-9 0c-12-3-10-15 0-15s12 12 0 15m0-15v-10'),
    'side temple','role="img" aria-label="Line drawing of a temple tower"')
chariot_svg=S('868 44 214 314',chariot(975,356,0),'side chariot','role="img" aria-label="Line drawing of a temple chariot"')
wheel_svg=S('488 134 224 224',wheel(600,246,104,0),'backwheel',HIDE)
court_lamps=lamp_svg('court-left',300,0,1)+lamp_svg('court-right',300,.4,1)
# ---------- the window with its peacock, and a pointing hand ----------
FRAME='M30 430V196C8 100 76 46 128 34Q146 28 150 6Q154 28 172 34C224 46 292 100 270 196V430'
INNER='M46 430V198C28 116 86 66 134 52Q148 47 150 34Q152 47 166 52C214 66 272 116 254 198V430'
dots=''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="var(--gold)"/>' for x in (38,262) for y in range(214,420,18))
peacock_art=(f'<svg class="motif" x="62" y="78" width="176" height="276" viewBox="-125 -130 210 330" overflow="visible">{peacock(0,0,False,0)}</svg>')
# the sill: a brass ledge with a row of lotus petals hanging beneath it
sill=('<rect x="10" y="426" width="280" height="11" rx="3" fill="url(#gold)"/>'
      '<rect x="20" y="440" width="260" height="4" rx="2" fill="var(--gold)"/>')
for k in range(9):
    x=38+k*28
    sill+=(f'<path d="M{x-13} 446Q{x-12} 461 {x} 468Q{x+12} 461 {x+13} 446" fill="none" stroke="var(--gold)" stroke-width="1.8" stroke-linejoin="round"/>'
           f'<path d="M{x-5} 446Q{x-5} 454 {x} 459Q{x+5} 454 {x+5} 446Z" fill="{PINK}" opacity=".85"/>')
    if k<8: sill+=f'<circle cx="{x+14}" cy="452" r="2.4" fill="var(--gold)"/>'
window_svg=S('0 0 300 470',
    f'<path d="{FRAME}Z" class="pane"/><path d="{FRAME}" fill="none" stroke="url(#gold)" stroke-width="7"/>'
    f'<path d="{INNER}" fill="none" stroke="var(--gold)" stroke-width="1.5"/>{dots}{peacock_art}{sill}',
    'window-art',HIDE)
diya_svg=S('-50 -56 100 84',diya(0,0),'diya-art',HIDE)

finger_svg=S('0 0 200 104',
    '<g fill="none" stroke="#E4C684" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">'
    '<path fill="#E4C684" fill-opacity=".13" d="M14 43C14 37 20 34 28 34H84C94 25 107 17 122 17C142 17 152 28 170 29H196V75H170C154 77 140 88 119 88C108 88 98 86 97 79C87 80 82 74 87 68C77 67 74 58 83 54C79 53 77 51 75 50H28C20 50 14 48 14 43Z"/>'
    '<path d="M87 68Q98 66 108 69M83 54Q96 52 110 56M97 79Q106 78 113 80M92 38C106 45 123 44 134 34M19 39C23 36 29 36 33 39"/>'
    '<path d="M170 29Q175 52 170 75M179 29Q184 52 179 75"/></g>',
    'finger',HIDE)
# ---------- extra dressing for the second section ----------
def why_toran():
    s=''
    xs=list(range(0,1601,100))
    s+='<path d="M0 10'+''.join(f'Q{a+50} 62 {b} 10' for a,b in zip(xs,xs[1:]))+f'" fill="none" stroke="{MARI}" stroke-width="7" stroke-linecap="round" stroke-dasharray="1 11"/>'
    s+='<path d="M0 6'+''.join(f'Q{a+50} 40 {b} 6' for a,b in zip(xs,xs[1:]))+'" fill="none" stroke="var(--gold)" stroke-width="2"/>'
    for i,x in enumerate(xs):
        ln=(58,26)[i%2]
        g=f'<path d="M{x} 10v{ln}" stroke="{GOLD}"/>'
        for k in range(max(1,int(ln//18))): g+=flower(x,19+k*18,10,(MARI,PINK,JAS,ROSE)[(k+i)%4])
        g+=f'<path d="M{x} {10+ln}q13 15 0 34q-13-19 0-34z" fill="{LEAF}"/>'
        s+=f'<g class="sway" style="transform-origin:{x}px 10px;animation-delay:-{i*.37:.2f}s">{g}</g>'
    return s
def bell(ln,delay):
    g=(f'<path d="M0 0V{ln}" stroke="{GOLD}" stroke-width="3" stroke-dasharray="9 4"/><g transform="translate(0 {ln})">'
       f'<circle cy="7" r="7" fill="none" stroke="{G3}" stroke-width="4"/>'
       f'<path d="M-11 14Q-23 18 -25 46Q-26 60 -36 68H36Q26 60 25 46Q23 18 11 14Z" fill="{G3}" stroke="#6E5027" stroke-width="2"/>'
       f'<path d="M-24 40H24M-26 51H26" stroke="#6E5027" stroke-width="2"/><path d="M-37 68H37v7H-37z" fill="{G3}" stroke="#6E5027"/>'
       f'<circle cy="85" r="8" fill="{G3}"/></g>')
    return f'<g class="swing" style="transform-origin:0px 0px;animation-delay:-{delay}s">{g}</g>'
def bell_svg(cls,ln,delay):
    return S(f'-42 0 84 {ln+96}',bell(ln,delay),f'bell {cls}',HIDE)
toran_svg=S('0 0 1600 120',why_toran(),'why-toran',HIDE+' preserveAspectRatio="xMidYMin slice"')
bells=bell_svg('b1',230,0)+bell_svg('b2',130,1.3)+bell_svg('b3',130,.6)+bell_svg('b4',230,2)
mandala_svg=S('340 40 920 920',halo(800,500,1),'why-mandala',HIDE)
elephant_svg=S('28 572 346 262',big_elephant(),'why-elephant',HIDE)
floor_diyas=''.join(S('-50 -56 100 84',diya(0,0),'floor-diya',HIDE+f' style="--i:{i}"') for i in range(4))
import random
exec(open(os.path.join(HERE, 'city.py'), encoding='utf-8').read())
# ---------- third section: snow mountains and a temple after Kedarnath ----------
LINE_G='var(--tline)'; STONE='var(--stone)'; STONE_D='var(--stone-d)'; SNOW='#E9EEF1'

def mount(left,right,cap_y,fill,ridge=.55,cap=SNOW,low=1):
    if low!=1:
        drop=lambda y: round(620-(620-y)*low)
        left=[(x,drop(y)) for x,y in left]; right=[(x,drop(y)) for x,y in right]; cap_y=drop(cap_y)
    pts=left+right                       # left climbs to the peak, right comes down
    peak=left[-1]
    d='M'+'L'.join(f'{x} {y}' for x,y in pts)+f'L{pts[-1][0]} 620L{pts[0][0]} 620Z'
    s=f'<path d="{d}" fill="{fill}"/>'
    s+=f'<path d="M'+'L'.join(f'{x} {y}' for x,y in pts)+f'" fill="none" stroke="var(--ridge)" stroke-width="1.6" opacity="{ridge}" stroke-linejoin="round"/>'
    def cross(line):
        for (x0,y0),(x1,y1) in zip(line,line[1:]):
            if (y0-cap_y)*(y1-cap_y)<=0 and y0!=y1:
                return x0+(x1-x0)*(cap_y-y0)/(y1-y0)
    if cap_y:
        xl,xr=cross(left),cross([peak]+right)
        top=[(xl,cap_y)]+[p for p in pts if p[1]<cap_y and xl<=p[0]<=xr]+[(xr,cap_y)]
        rnd=random.Random(int(peak[0]*7+peak[1]))
        n=rnd.randint(5,6)
        zig=[(xr-(xr-xl)*(k+rnd.uniform(-.28,.28))/n, cap_y+(rnd.uniform(14,40) if k%2 else rnd.uniform(-24,0))) for k in range(1,n)]
        s+=f'<path d="M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in top+zig)+f'Z" fill="{cap}"/>'
    px,py=peak
    xr_base=right[-1][0]
    s+=(f'<path d="M{px} {py}L'+'L'.join(f'{x} {y}' for x,y in right)
        +f'L{xr_base} 620L{px+(xr_base-px)*.34:.0f} 620L{px+(xr_base-px)*.04+10:.0f} {py+(620-py)*.34:.0f}Z" fill="#0B1B2E" opacity=".13"/>')
    return s

peaks=(
    mount([(-20,470),(90,420),(170,385)],[(260,440),(330,470)],420,'var(--m1)',.3,'var(--cap1)',low=0.52)
   +mount([(250,480),(360,395),(430,340)],[(520,420),(640,480)],392,'var(--m1)',.3,'var(--cap1)',low=0.52)
   +mount([(560,500),(660,430),(720,392)],[(790,440),(860,500)],428,'var(--m1)',.3,'var(--cap1)',low=0.52)
   +mount([(690,520),(830,370),(900,300),(945,258)],[(1010,340),(1100,420),(1180,520)],338,'var(--m2)',.4,'var(--cap2)')
   +mount([(1280,460),(1400,300),(1470,200),(1515,150)],[(1560,215),(1640,290)],255,'var(--m2)',.45,'var(--cap2)')
   +mount([(830,560),(980,360),(1040,300),(1085,190),(1125,150),(1200,30)],[(1262,128),(1300,150),(1360,262),(1460,370),(1580,560)],200,'var(--m3)',.8)
   +mount([(-20,560),(90,515),(210,478)],[(330,535),(430,560)],500,'var(--m4)',.35,low=0.7)
   +mount([(380,575),(520,520),(640,488)],[(760,540),(860,575)],508,'var(--m4)',.35,low=0.7)
   +mount([(960,590),(1060,520),(1130,486)],[(1250,560),(1330,590)],506,'var(--m4)',.35)
   +mount([(1300,590),(1440,500),(1530,452)],[(1640,520)],478,'var(--m4)',.35))
drift=(f'<path d="M0 586C220 560 420 606 700 584S1120 560 1330 582S1520 574 1600 566V620H0Z" fill="{SNOW}"/>'
       f'<path d="M0 604C260 588 460 618 760 603S1240 590 1600 598" fill="none" stroke="#B9C8D5" stroke-width="2"/>')
peaks_svg=S('0 0 1600 620',peaks+drift,'peaks',HIDE+' preserveAspectRatio="xMaxYMax slice"')
moon_svg=S('0 0 60 60',f'<path d="M40 6A26 26 0 1 0 54 42A21 21 0 1 1 40 6Z" fill="{SNOW}"/>','moon',HIDE)

def kedar():
    g=lambda d,fill='none',w=2,extra='': f'<path d="{d}" fill="{fill}" stroke="{LINE_G}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
    s=''
    # the tower behind, its stone courses, and the timber canopy with the golden pot
    s+=g('M120 262L134 110H226L240 262Z',STONE_D)
    s+=''.join(g(f'M{132-(y-128)*.092:.0f} {y}H{228+(y-128)*.092:.0f}',w=1.2) for y in range(128,240,18))
    s+=g('M158 112L154 214M202 112L206 214',w=1)
    s+=g('M138 98H222V112H138Z',STONE)
    s+=g('M110 98L180 54L250 98Z','#5A3A2A')+g('M180 56L140 98M180 56L160 98M180 56V98M180 56L200 98M180 56L220 98',w=1)
    s+=g('M106 96H254V104H106Z','url(#gold)',1.2)
    s+='<ellipse cx="180" cy="45" rx="12" ry="9" fill="url(#gold)"/><rect x="175" y="33" width="10" height="5" fill="url(#gold)"/>'+g('M180 33V16').replace('var(--tline)','var(--pole)')+'<circle cx="180" cy="13" r="3.500" fill="var(--pole)"/>'
    # the front hall with its gable
    s+=g('M66 272H294V400H66Z',STONE)
    s+=''.join(g(f'M66 {y}H294',w=1,extra='opacity=".4"') for y in range(292,400,19))
    for x in (74,112,236,274): s+=g(f'M{x} 400V284H{x+12}V400M{x-3} 284H{x+15}',STONE_D,1.6)
    for x in (93,255): s+=g(f'M{x} 372V346Q{x+6} 332 {x+12} 346V372Z',STONE_D,1.4)
    s+=g('M146 400V336Q148 308 180 296Q212 308 214 336V400',STONE_D)
    s+=g('M156 400V340Q158 320 180 311Q202 320 204 340V400Z','#161D27',1.6)
    s+=f'<circle cx="180" cy="374" r="34" fill="url(#g)"/><g class="flame" style="transform-origin:180px 388px"><path d="M180 362C189 376 188 385 180 388C172 385 171 376 180 362Z" fill="{MARI}"/></g>'
    s+=g('M168 390Q180 402 192 390Z','url(#gold)',1.2)
    s+=g('M54 260H306V274H54Z',STONE_D)
    s+=g('M56 260L180 186L304 260Z',STONE)+g('M86 252L180 197L274 252Z',w=1.4)
    s+='<circle cx="180" cy="232" r="14" fill="#161D27" stroke="var(--tline)" stroke-width="2"/>'+g('M180 222V242M170 232H190',w=1.4)
    s+=g('M180 186V172')+'<circle cx="180" cy="168" r="5" fill="var(--pole)"/>'
    s+=g('M52 400H308V414H52ZM38 414H322V428H38Z',STONE_D)
    # Nandi, seated, facing the door
    s+=g('M-82 404H30V428H-82Z',STONE_D)
    s+=g('M-70 404C-78 378 -58 362 -32 366C-24 348 -6 350 -2 366C6 362 8 348 22 350C38 352 44 368 36 378L26 379C18 378 16 384 14 392C10 402 2 404 -8 404Z',STONE)
    s+=g('M10 352Q4 338 14 332M26 352Q34 340 28 331M8 360L-2 362M-46 404Q-34 388 -12 396M-70 394Q-82 398 -76 412')
    s+='<circle cx="24" cy="362" r="2.6" fill="var(--pole)"/>'+g('M2 372Q8 384 16 380',w=1.4)
    # flag pole on the right, prayer flags on the left
    s+=g('M340 428V142').replace('var(--tline)','var(--pole)')+'<circle cx="340" cy="138" r="4" fill="var(--pole)"/>'
    s+=f'<g class="flutter" style="transform-origin:340px 164px"><path d="M340 146Q362 150 388 162Q362 166 340 186Z" fill="{MARI}" stroke="{LINE_G}" stroke-width="1.4"/></g>'
    s+=g('M-76 428V206M110 100Q20 200 -76 208',w=1.4).replace('var(--tline)','var(--pole)')
    for i,t in enumerate((.12,.24,.36,.48,.6,.72,.84)):
        x=(1-t)**2*110+2*t*(1-t)*20+t*t*-76; y=(1-t)**2*100+2*t*(1-t)*200+t*t*208
        s+=f'<g class="sway" style="transform-origin:{x:.0f}px {y:.0f}px;animation-delay:-{i*.4:.1f}s"><path d="M{x-9:.0f} {y-2:.0f}L{x+9:.0f} {y+2:.0f}L{x-2:.0f} {y+24:.0f}Z" fill="{(MARI,PINK,JAS,LEAF,ROSE)[i%5]}"/></g>'
    return s
kedar_svg=S('-92 0 484 430',kedar(),'kedar','role="img" aria-label="Line drawing of a stone mountain temple after Kedarnath, with a seated Nandi and flags"')
sun_svg=S('-60 -60 120 120',
    f'<circle r="54" fill="{MARI}" opacity=".16"/><g class="rays" style="transform-origin:0px 0px" stroke="{MARI}" stroke-width="4" stroke-linecap="round">'
    +''.join(f'<path d="M0 -36V-{50 if k%2 else 56}" transform="rotate({k*30})"/>' for k in range(12))
    +f'</g><circle r="27" fill="#E8B04B" stroke="{MARI}" stroke-width="3"/>','sun',HIDE)
html=f'''<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Nirasana</title>
<meta name="description" content="Nirasana. Come in, sit a while.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Rozha+One&family=Martel:wght@300;400;600&family=Rasa:wght@600&family=Noto+Serif+Gurmukhi:wght@600&family=Noto+Serif+Tamil:wght@600&family=Playfair+Display:wght@600&display=swap">
<link rel="stylesheet" href="styles.css">
<script>document.documentElement.className='js'</script>
</head>
<body>
{defs}

<div class="loader" id="loader">
  <canvas class="petal-canvas" id="loader-petals" aria-hidden="true"></canvas>
  {loader_halo}
  {swag_svg}
  <p class="loader-name">Nirasana</p>
  {thali_svg}
  <p class="loader-note" role="status">Lighting the lamp for you</p>
  <button class="skip" id="skip" type="button">Skip</button>
</div>
<div class="iris-ring" id="ring" aria-hidden="true"></div>

<header class="site-head">
  <a class="wordmark" href="#top">Nirasana</a>
  <button class="mode" id="mode" type="button" aria-pressed="false">Dark mode</button>
</header>

<main id="top">
<section class="walk" id="walk" aria-label="Welcome">
  <div class="stage" id="stage">
    <div class="sky" aria-hidden="true">{halo_svg}{skyline_svg}</div>
    <canvas class="petal-canvas" id="hero-petals" aria-hidden="true"></canvas>
    {parrots}
    <div class="jaali" aria-hidden="true"></div>
  <div class="gate" id="gate">
      {gate_wide}
      {gate_tall}
      <h1 class="greeting" id="greeting"><span class="sr">Namaste. Welcome to Nirasana.</span><span aria-hidden="true"><span id="typed" lang="hi">नमस्ते</span><span class="caret"></span></span></h1>
      <div class="under">
        {flourish_svg}
        <p>Welcome to Nirasana. Come in, sit a while.</p>
        <button class="cta" id="step" type="button">Step inside</button>
      </div>
    </div>
    <div class="curtain left" aria-hidden="true">{curt}</div>
    <div class="curtain right" aria-hidden="true">{curt}</div>
    {val}
    <div class="lamps" aria-hidden="true">{lamp_svg('l1',470,.5,1.1)}{lamp_svg('l2',560,.8,.8)}{lamp_svg('l3',560,.8,.8)}{lamp_svg('l4',470,.5,1.1)}</div>
    <div class="floor" aria-hidden="true">{S('0 790 1600 210',floor(),'floor-art',HIDE)}</div>
    {ele}
    {tig}
  </div>
</section>

<section class="courtyard" id="courtyard" aria-labelledby="about-title">
  <div class="jaali" aria-hidden="true"></div>
  <div class="court-lamps" aria-hidden="true">{court_lamps}</div>
  <div class="story">
    {temple_svg}
    <div class="about">
      {wheel_svg}
      <h2 id="about-title">Nirasana?</h2>
      <p>Yes, Nirasana, a pretty unusual choice of name but if you did not check already, then Nirasana stands for Removal, Delusion or, for what I was looking for, Deletion, more specifically Delete. Again, a pretty unusual word but the word has a bigger meaning for me, will explore that further in this page itself.</p>
    </div>
    {chariot_svg}
  </div>
  <div class="zari" aria-hidden="true"></div>
</section>

<section class="why" id="why" aria-labelledby="why-title">
  <div class="jaali" aria-hidden="true"></div>
  {toran_svg}
  <div class="bells" aria-hidden="true">{bells}</div>
  <div class="why-grid">
    <div class="why-window">
      {window_svg}
    </div>
    <div class="why-col">
    {mandala_svg}
    <div class="why-text">
      <h2 id="why-title">Why Build This?</h2>
      <p>This is my hobby project meant to guide the visitor towards a complete profile of mine and hold the name Nirasana as the signature. This was specifically built to harness the power of AI agents in the world of aesthetically pleasing frontends.</p>
    </div>
    <div class="why-floor" aria-hidden="true">
      <div class="floor-row">{floor_diyas}</div>
      {elephant_svg}
    </div>
    </div>
  </div>
  <div class="veil" aria-hidden="true"></div>
  <button class="why-lamp" id="why-lamp" type="button" aria-pressed="false">
    <span class="lamp-spot">{diya_svg}<span class="nudge">{finger_svg}</span></span>
    <span class="lamp-label">Light the lamp</span>
  </button>
  <div class="zari" aria-hidden="true"></div>
</section>

<section class="summit" id="summit" aria-labelledby="summit-title">
  <div class="jaali" aria-hidden="true"></div>
  <div class="range" aria-hidden="true">{peaks_svg}</div>
  <button class="orb" id="orb" type="button"><span class="orb-face">{sun_svg}{moon_svg}</span></button>
  <canvas class="petal-canvas" id="summit-snow" aria-hidden="true"></canvas>
  <div class="summit-grid">
    <div class="summit-text">
      <h2 id="summit-title">Who am I though?</h2>
      <p>I am an always curious software engineer from India, <span class="shine">one</span> out of many around this globe, not my first field of interest but one of many along the way of life. Now, it’s all about enjoying what I can get my hands on and Nirasana is just a result of it.</p>
    </div>
    {kedar_svg}
  </div>
  <div class="zari" aria-hidden="true"></div>
</section>

<section class="city" id="city" aria-labelledby="city-title">
  <div class="jaali" aria-hidden="true"></div>
  <div class="city-text">
    <h2 id="city-title">Your heading here</h2>
    <p>The words for this section go here. Send me the heading and the text, and they will take this place.</p>
  </div>
  <div class="city-view">{city_svg}</div>
  <div class="zari" aria-hidden="true"></div>
  <footer>
    <p>Nirasana</p>
    <button class="replay" id="replay" type="button">Replay the welcome</button>
  </footer>
</section>
</main>
<script src="main.js"></script>
</body>
</html>
'''
open(OUT+'index.html','w',encoding='utf-8').write(html)
print(len(html))
