exec(open(os.path.join(HERE, 'motifs.py'), encoding='utf-8').read())
import math, random, json
random.seed(5)
VB='0 0 1600 1000'
G3='url(#gold)'
def svg(inner,cls='',extra='',style=''):
    return f'<svg class="layer {cls}" viewBox="{VB}" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" style="{style}" {extra}>{inner}</svg>'

# ---------- shared ornaments ----------
def halo(cx,cy,op):
    s=f'<g fill="none" stroke="var(--gold)" opacity="{op}">'
    for r,n,ln,cls in [(250,24,54,'spin'),(350,36,64,'spinr'),(455,48,72,'spin')]:
        s+=f'<g class="{cls}" style="transform-origin:{cx}px {cy}px"><circle cx="{cx}" cy="{cy}" r="{r}" stroke-width="1.5"/><circle cx="{cx}" cy="{cy}" r="{r+8}"/>'
        for i in range(n):
            w=r*math.pi/n*.8
            s+=f'<path d="M{cx-w:.1f} {cy-r-8}Q{cx-w:.1f} {cy-r-ln*.7:.0f} {cx} {cy-r-ln}Q{cx+w:.1f} {cy-r-ln*.7:.0f} {cx+w:.1f} {cy-r-8}" transform="rotate({i*360/n:.2f} {cx} {cy})"/>'
        s+='</g>'
    return s+'</g>'
def petal_layer(n,cls,dur,dmax,y0,ymax_spread,sizes,op=1):
    s=f'<g opacity="{op}">'
    for i in range(n):
        x=int(i*1600/n+random.randint(-20,20)); d=(24 if cls=='idle' else dur)+random.random()
        delay=-random.random()*d if cls=='idle' else random.random()*dmax
        s+=f'<g transform="translate({x} {y0+random.randint(-ymax_spread,ymax_spread)})"><g class="{cls}" style="animation-duration:{d:.2f}s;animation-delay:{delay:.2f}s"><path d="{PETAL}" transform="rotate({random.randint(0,360)}) scale({random.choice(sizes)})" fill="{random.choice([ROSE,MARI,PINK,PINK,JAS])}" stroke="var(--gold)" stroke-width=".4"/></g></g>'
    return s+'</g>'
def dust(n):
    return ''.join(f'<circle class="dust" cx="{random.randint(20,1580)}" cy="{random.randint(250,900)}" r="{random.choice([1.5,2,2.5,3.2])}" fill="var(--gold)" style="animation-duration:{4+random.random()*5:.1f}s;animation-delay:-{random.random()*8:.1f}s"/>' for _ in range(n))
def curtain(flip):
    t='translate(1600 0) scale(-1 1)' if flip else ''
    s=f'<g transform="{t}"><g class="swing-in">'
    edge='M300 0C268 80 170 130 128 220C108 282 80 312 44 322C78 384 96 480 150 575'
    s+=f'<path d="M0 0H300C268 80 170 130 128 220C108 282 80 312 44 322C78 384 96 480 150 575Q70 560 0 610Z" fill="url(#silk)"/>'
    for d in ['M230 0C200 100 90 200 30 316','M170 0C150 110 80 220 20 316','M100 0C90 130 50 240 10 316','M34 330C60 420 66 500 92 562','M16 330C30 440 24 520 34 590']:
        s+=f'<path d="{d}" fill="none" stroke="#2E0C15" stroke-width="9" opacity=".45"/>'
    s+=f'<path d="{edge}" fill="none" stroke="{G3}" stroke-width="11"/><path d="{edge}" fill="none" stroke="{JAS}" stroke-width="3" stroke-dasharray="2 14" stroke-linecap="round"/>'
    s+=f'<path d="M0 302Q30 322 52 312V332Q30 344 0 326Z" fill="{G3}"/>'
    s+=f'<g class="sway" style="transform-origin:38px 334px"><path d="M38 334v54" stroke="{GOLD}" stroke-width="4"/><circle cx="38" cy="394" r="11" fill="{G3}"/><path d="M27 400L18 462H58L49 400Z" fill="{G3}"/>'+''.join(f'<path d="M{x} 418v44" stroke="#6E5027"/>' for x in range(26,56,6))+'</g>'
    return s+'</g></g>'
def valance():
    s=f'<path d="M0 0H1600V14'+''.join(f'q-25 30-50 0' for _ in range(32))+f'Z" fill="url(#silk)"/>'
    s+=f'<path d="M1600 14'+''.join(f'q-25 30-50 0' for _ in range(32))+f'" fill="none" stroke="{G3}" stroke-width="4"/>'
    s+=''.join(f'<circle class="sway" cx="{x}" cy="24" r="5" fill="{G3}" style="transform-origin:{x}px 8px"/>' for x in range(50,1600,50))
    return s
def lamp(x,ln,delay,scale=1):
    s=f'<g class="lower" style="animation-delay:{delay}s"><g class="swing" style="transform-origin:{x}px 0px;animation-delay:-{delay*3+x%7*.3:.1f}s">'
    s+=f'<path d="M{x} 0V{ln}" stroke="{GOLD}" stroke-width="3" stroke-dasharray="9 4"/><g transform="translate({x} {ln}) scale({scale})">'
    s+=f'<circle class="glow" cx="0" cy="12" r="56" fill="url(#g)"/><path d="M-10 0h20l6 12h-32z" fill="{G3}"/><g class="flame" style="transform-origin:0px 30px"><path d="M0 4C11 18 10 28 0 31C-10 28-11 18 0 4z" fill="{MARI}"/><path d="M0 16q6 10 0 13q-6-3 0-13z" fill="{JAS}"/></g>'
    s+=f'<path d="M-36 30Q-28 60 0 62T36 30Q0 42-36 30Z" fill="{G3}" stroke="#6E5027"/><path d="M-12 62h24l-6 12h-12z" fill="{G3}"/>'
    s+=''.join(f'<path d="M{a} {b}v14" stroke="{GOLD}"/><circle cx="{a}" cy="{b+18}" r="4" fill="{G3}"/>' for a,b in [(-28,48),(0,74),(28,48)])
    return s+'</g></g></g>'
def parrot(y,delay,dur,sc):
    return (f'<g class="fly" style="animation-delay:{delay}s;animation-duration:{dur}s"><g transform="translate(-80 {y}) scale({sc})">'
      f'<path d="M-52 8L-6 -4Q10 -16 30 -10Q44 -18 52 -6L44 -4Q44 8 28 10Q6 16 -8 6Z" fill="{LEAF}"/><path d="M52-6q8 2 4 11q-2-6-9-7z" fill="{ROSE}"/><circle cx="40" cy="-9" r="2" fill="{JAS}"/>'
      f'<path class="flap" style="transform-origin:8px -4px" d="M-6-2C-8-30 6-42 22-46C18-30 24-12 20-2Z" fill="#6F9460" stroke="{GOLD}"/></g></g>')

defs=(f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
 f'<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EBD39A"/><stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="#8A6733"/></linearGradient>'
 f'<linearGradient id="pillar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8A6733"/><stop offset=".4" stop-color="#F0DBA6"/><stop offset="1" stop-color="#9A7640"/></linearGradient>'
 f'<linearGradient id="silk" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7A2A3E"/><stop offset=".55" stop-color="{WINE}"/><stop offset="1" stop-color="#3D1320"/></linearGradient>'
 f'<radialGradient id="g"><stop offset="0" stop-color="{MARI}" stop-opacity=".7"/><stop offset="1" stop-color="{MARI}" stop-opacity="0"/></radialGradient>'
 f'<radialGradient id="aura"><stop offset="0" stop-color="#F6D58E" stop-opacity=".55"/><stop offset="1" stop-color="#F6D58E" stop-opacity="0"/></radialGradient>'
 f'<radialGradient id="night" cx=".5" cy=".52" r=".7"><stop offset="0" stop-color="#7A2A3E"/><stop offset=".6" stop-color="#47141F"/><stop offset="1" stop-color="#220A10"/></radialGradient>'
 f'</defs></svg>')

# ---------- backdrop ----------
def temple(cx,w,h):
    d=f'M{cx-w} 830V{830-h*.3:.0f}'
    y=830-h*.3; hw=w
    for i in range(5):
        y2=y-h*.11; d+=f'H{cx-hw+w*.1:.0f}V{y2:.0f}'; hw-=w*.16; y=y2
    d+=f'H{cx-hw:.0f}Q{cx-hw*1.2:.0f} {y-h*.14:.0f} {cx} {y-h*.16:.0f}Q{cx+hw*1.2:.0f} {y-h*.14:.0f} {cx+hw:.0f} {y:.0f}'
    for i in range(5):
        hw+=w*.16; y2=y+h*.11; d+=f'H{cx+hw-w*.1:.0f}V{y2:.0f}'; y=y2
    return d+f'H{cx+w}V830Z'
skyline=''.join(f'<path d="{temple(x,w,h)}"/>' for x,w,h in [(60,70,230),(190,100,330),(330,56,190),(470,44,140),(620,36,110),(980,36,110),(1130,44,140),(1270,56,190),(1420,100,330),(1545,70,230)])
back=(f'<ellipse cx="800" cy="500" rx="640" ry="470" fill="url(#aura)"/>'+halo(800,500,.32)
 +f'<g fill="var(--gold)" opacity=".13">{skyline}</g>'
 +'<g opacity=".45">'+wheel(262,742,86,0)+wheel(1338,742,86,0)+'</g>'
 +petal_layer(46,'idle',8,0,-40,30,[.55,.7,.85],.7)+petal_layer(30,'idle',6,0,-40,30,[1,1.25,1.5])
 +dust(46)+parrot(150,-2,17,.9)+parrot(196,-3.2,17,.65)+parrot(118,-11,23,.7)
 +curtain(False)+curtain(True)+valance())
back=back.replace('@@','')

burst=petal_layer(90,'fall',2.6,1.1,-30,60,[.8,1,1.3,1.6])

# ---------- gateway ----------
def beam(y,delay):
    x0,x1=318,1282
    top=f'M{x0} {y}Q800 {y-22} {x1} {y}'; bot=f'V{y+34}Q800 {y+12} {x0} {y+34}'
    s=f'<path d="{top}{bot}Z" fill="{G3}" stroke="#7A5A2C" stroke-width="1.5"/>'
    s+=f'<path d="M{x0+10} {y+8}Q800 {y-14} {x1-10} {y+8}M{x0+10} {y+27}Q800 {y+5} {x1-10} {y+27}" fill="none" stroke="{JAS}" stroke-width="1.2" opacity=".8"/>'
    for i in range(20):
        x=372+i*45; yy=y+17-11*(1-((x-800)/482)**2)
        s+=f'<circle cx="{x}" cy="{yy:.1f}" r="7" fill="{WINE}" stroke="{JAS}" stroke-width="1.2"/><circle cx="{x}" cy="{yy:.1f}" r="2.4" fill="#F0DBA6"/>'
    for ex,m in [(x0,1),(x1,-1)]:
        s+=f'<g transform="translate({ex} {y}) scale({m} 1)"><path d="M2 0C-52-10-58 56-12 56C22 56 22 16-4 16C-22 18-18 40-4 36" fill="none" stroke="{G3}" stroke-width="11" stroke-linecap="round"/><circle cx="-8" cy="27" r="5" fill="{ROSE}"/></g>'
    return s
def gateway():
    s=''
    for x in (350,1214):
        s+=f'<rect x="{x}" y="200" width="36" height="630" fill="url(#pillar)" stroke="#7A5A2C"/>'
        s+=''.join(f'<path d="M{x+d} 420V770" stroke="{WINE}" stroke-width="1.4" opacity=".7"/>' for d in (10,18,26))
        for y,w,h in [(808,76,22),(790,62,18),(776,50,14),(396,62,16),(380,76,16)]:
            s+=f'<rect x="{x+18-w/2}" y="{y}" width="{w}" height="{h}" rx="3" fill="{G3}" stroke="#7A5A2C"/>'
        s+=''.join(f'<circle cx="{x+18}" cy="{y}" r="17" fill="{G3}" stroke="#7A5A2C"/><circle cx="{x+18}" cy="{y}" r="10" fill="{WINE}"/>'+flower(x+18,y,9,PINK) for y in (480,600,720))
    for x in range(430,1170,90):
        for y in (222,280):
            s+=''.join(f'<rect x="{x+d}" y="{y-2}" width="9" height="34" fill="url(#pillar)"/>' for d in (0,28))
    s+=beam(190,0)+beam(248,0)+beam(306,0)
    pet=''.join(f'<path d="M800 172Q{800+dx*.4:.0f} {172-h*.8:.0f} {800+dx} {172-h}Q{800+dx*1.1:.0f} {172-h*.3:.0f} 800 172Z"/>' for dx,h in [(-86,20),(-62,42),(-34,56),(0,68),(34,56),(62,42),(86,20)])
    s+=f'<g fill="{PINK}" stroke="{ROSE}" stroke-width="1.5">{pet}</g><path d="M722 172Q800 196 878 172Z" fill="{G3}"/>'
    return s
def toran():
    s='<g class="drop">'
    lens=[132,92,60,52,38,32,26,24,26,32,38,52,60,92,132]; n=len(lens)
    xs=[402+i*(796/(n-1)) for i in range(n)]
    top=lambda x: 340-11*(1-((x-800)/482)**2)
    s+=f'<path d="M{xs[0]:.0f} {top(xs[0]):.0f}'+''.join(f'Q{(a+b)/2:.0f} {top(a)+28:.0f} {b:.0f} {top(b):.0f}' for a,b in zip(xs,xs[1:]))+f'" fill="none" stroke="{MARI}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 9"/>'
    for i,x in enumerate(xs):
        y=top(x); ln=lens[i]
        g=f'<path d="M{x:.0f} {y:.0f}v{ln}" stroke="{GOLD}"/>'
        for k in range(max(1,int(ln//18))): g+=flower(round(x),round(y+9+k*18),10,[MARI,PINK,JAS,MARI,ROSE][(k+i)%5])
        g+=f'<path d="M{x:.0f} {y+ln:.0f}q13 16 0 38q-13-22 0-38z" fill="{LEAF}"/>'
        s+=f'<g class="sway" style="transform-origin:{x:.0f}px {y:.0f}px;animation-delay:-{i*.41:.2f}s">{g}</g>'
    return s+'</g>'

def big_elephant():
    x,y,sc=34,830-180*1.36,1.36
    body=[d for i,d in enumerate(ELE) if i not in (1,2,5,6,7,8)]
    s=f'<g transform="translate({x} {y:.0f}) scale({sc})"><g class="fade1"><path d="{ELE[0]}" fill="var(--card)"/><path d="{ELE[6]}Z" fill="{WINE}" stroke="{GOLD}" stroke-width="3"/><path d="{ELE[8]}" fill="{GOLD}"/><path d="M93 66q14 8 28 0M94 92q14 8 28 0" fill="none" stroke="{JAS}" stroke-dasharray="1 4" stroke-width="2.5" stroke-linecap="round"/>'
    s+=f'<path d="M166 40Q190 46 186 66L178 92L168 66Q150 48 166 40Z" fill="{G3}"/><circle cx="175" cy="56" r="4" fill="{ROSE}"/>'
    s+=''.join(f'<path d="M{a} 169h{w}" stroke="{G3}" stroke-width="6"/>' for a,w in [(64,23),(151,28)])+'</g>'
    s+=line(body,.9,1.9)+'<g class="swing-tail" style="transform-origin:41px 94px">'+line([ELE[5]],1.2,1.9)+'</g><g class="ear" style="transform-origin:152px 58px">'
    s+=f'<path class="fade1" d="{ELE[1]}" fill="{PINK}" opacity=".55"/>'+line([ELE[1],ELE[2]],1.2,1.9)+'</g></g>'
    return s
def big_tiger():
    x,y,sc=1232,830-150*1.28,1.28
    s=f'<g transform="translate({x} {y:.0f}) scale({sc})"><g class="fade1"><path d="{TIG[1]}" fill="#EDBE72"/><path d="{TIG[0]}" fill="#EDBE72"/></g>'
    body=[d for i,d in enumerate(TIG) if i not in (2,3,4)]
    s+=line(body,1.1,1.9,'#5B1E2D')+'<g class="swing-tail" style="transform-origin:232px 68px"><path d="'+TIG[2]+f'" fill="none" stroke="#EDBE72" stroke-width="9" stroke-linecap="round"/>'+line([TIG[2]],1.4,1.9,'#5B1E2D')+'</g>'
    s+='<g class="blink" style="transform-origin:71px 58px">'+line([TIG[3],TIG[4]],1.4,1.9,'#5B1E2D')+'</g></g>'
    return s
def big_peacock(x,flip,delay):
    s=f'<g transform="translate({x} 190) scale({-1.2 if flip else 1.2} 1.2)"><path class="fade1" d="M-14 -36C-72 -30 -112 46 -114 196C-78 180 -34 96 -4 -12Z" fill="{GREEN}" opacity=".92"/></g>'
    p=peacock(0,0,False,delay).replace('var(--leaf)','#8FB57C').replace('fill="var(--bg)"',f'fill="{LEAF}"')
    body=f'<path class="fade1" d="M-20 -28C-18 -48 4 -56 22 -50C40 -62 22 -76 34 -92C38 -102 53 -102 54 -90L68 -85L53 -82C46 -74 47 -66 51 -58C58 -40 44 -12 18 -9C0 -7 -16 -15 -20 -28Z" fill="#2F5D62"/>'
    return s+f'<g transform="translate({x} 190) scale({-1.2 if flip else 1.2} 1.2)">{body}{p}</g>'

def water():
    s=f'<rect x="0" y="912" width="1600" height="88" fill="{GREEN}"/><path d="M0 912H1600" stroke="{G3}" stroke-width="6"/>'
    for i in range(34):
        x=random.randint(0,1560); y=random.randint(928,990)
        s+=f'<path class="shimmer" d="M{x} {y}h{random.randint(16,46)}" stroke="{JAS}" stroke-width="1.5" stroke-linecap="round" style="animation-delay:-{random.random()*3:.1f}s"/>'
    for i in range(9):
        y=random.randint(938,976); d=26+random.random()*14
        item=(f'<circle cx="0" cy="-6" r="26" fill="url(#g)"/><ellipse cx="0" cy="8" rx="24" ry="6" fill="{PINK}" opacity=".8"/><path d="M-16 0Q-10 12 0 12T16 0Q0 5-16 0Z" fill="#8A4A2B" stroke="{GOLD}"/><g class="flame" style="transform-origin:0px 0px"><path d="M0-18C7-9 6-2 0 0C-6-2-7-9 0-18z" fill="{MARI}"/></g>' if i%2==0 else
              ''.join(f'<path d="M0 8Q{dx*.3:.0f} {8-h} {dx} {8-h}Q{dx} 6 0 8Z" fill="{PINK}" stroke="{ROSE}"/>' for dx,h in [(-22,8),(22,8),(-12,17),(12,17),(0,20)])+f'<ellipse cx="-24" cy="10" rx="15" ry="4" fill="{LEAF}"/>')
        s+=f'<g transform="translate(0 {y})"><g class="float" style="animation-duration:{d:.1f}s;animation-delay:-{i*d/9:.1f}s"><g class="bob">{item}</g></g></g>'
    return s
def steps():
    s=f'<rect x="0" y="830" width="1600" height="82" fill="var(--card)"/><path d="M0 830H1600M0 838H1600" stroke="{GOLD}" stroke-width="1.5"/>'
    mini=''.join(f'<path d="{d}"/>' for d in ELE[:6])
    for x0 in (14,1200):
        for i in range(4):
            x=x0+i*100
            s+=f'<g transform="translate({x} 858) scale(.27)" fill="none" stroke="var(--line)" stroke-width="6" stroke-linejoin="round">{mini}</g><path d="M{x+84} 898q-11-12 0-28q11 16 0 28z" fill="{PINK}"/>'
    s+=''.join(f'<path d="M{x} 848q10 12 20 0" fill="none" stroke="var(--gold)"/>' for x in range(0,1600,20))
    return s

front=('<path d="M0 830H1600" stroke="var(--gold)"/>'+steps()+water()
 +'<g class="rise">'+gateway()+'</g>'+toran()
 +big_peacock(326,False,1.2)+big_peacock(1274,True,1.35)
 +lamp(82,470,.5,1.1)+lamp(214,560,.8,.8)+lamp(1386,560,.8,.8)+lamp(1518,470,.5,1.1)
 +big_elephant()+big_tiger()
 +'<g transform="translate(80 84)">'+kolam()+'</g>'
 +diya(548,880)+diya(1052,880)+diya(468,866)+diya(1132,866)
 +'<g transform="translate(80 66)">'+urli()+'</g>'
 +f'<text x="800" y="108" text-anchor="middle" style="font-family:{DISP};font-size:50px;fill:var(--greet)">Nirasana</text>')
greet=(f'<text id="greet" x="800" y="552" text-anchor="middle" style="font-family:{DISP};font-size:{{{{fs}}}}px;fill:var(--greet)">{{{{text}}}}<tspan class="caret" fill="var(--gold)" style="font-weight:100">|</tspan></text>'
 f'<text x="800" y="622" text-anchor="middle" style="font-family:{UI};font-size:28px;fill:var(--body)">Welcome to Nirasana. Come in, sit a while.</text>')
flourish=(f'<g fill="none" stroke="var(--gold)" stroke-width="2" stroke-linecap="round">'
 +''.join(P(d,delay=0) for d in ['M790 586C740 586 720 572 680 576C650 580 650 596 668 594C682 590 676 578 664 582','M810 586C860 586 880 572 920 576C950 580 950 596 932 594C918 590 924 578 936 582'])
 +f'</g><path class="pop" d="M800 576l9 10l-9 10l-9-10z" fill="var(--gold)" style="transform-origin:800px 586px"/>')

# ---------- loader: aarti ----------
SKIN,SKD='#C98F68','#8E583A'
def stroke_finger(d,w):
    return f'<path d="{d}" fill="none" stroke="{SKD}" stroke-width="{w+3}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{SKIN}" stroke-width="{w}" stroke-linecap="round"/>'
def arm():
    s=f'<path d="M-560 640C-500 480 -390 290 -312 168C-294 138 -306 82 -276 44C-250 26 -214 44 -196 66C-176 94 -190 134 -214 172C-262 270 -316 430 -348 640Z" fill="{SKIN}" stroke="{SKD}" stroke-width="2"/>'
    for d,w,tip in [('M-240 100Q-180 128 -118 98',30,(-118,98)),('M-248 126Q-192 160 -126 130',29,(-126,130)),('M-258 150Q-210 184 -154 162',28,(-154,162)),('M-268 170Q-232 202 -192 192',24,(-192,192))]:
        s+=stroke_finger(d,w)+f'<circle cx="{tip[0]}" cy="{tip[1]}" r="{w*.34:.0f}" fill="#A5302F" opacity=".75"/>'
    s+=f'<path d="M-240 100l20 7M-248 127l20 9" stroke="{SKD}" opacity=".5"/><path d="M-188 116l6 27" stroke="{G3}" stroke-width="7" stroke-linecap="round"/>'
    # mehendi
    h='#7A2E1E'
    s+=f'<g fill="none" stroke="{h}" stroke-width="2" transform="translate(-262 130)"><circle r="13"/><circle r="5" fill="{h}"/>'
    s+=''.join(f'<path d="M0-16Q8-26 0-34Q-8-26 0-16" transform="rotate({a})"/>' for a in range(0,360,45))
    s+=''.join(f'<circle cx="0" cy="-40" r="1.8" fill="{h}" transform="rotate({a+22})"/>' for a in range(0,360,45))
    s+=f'</g><path d="M-270 92q22-14 12-32q-14-10-18 6q4 10 12 2M-240 150q18 6 30-8" fill="none" stroke="{h}" stroke-width="2"/>'
    # sleeve and bangles
    s+=f'<path d="M-436 370Q-372 396 -312 372C-326 450 -340 540 -348 640L-560 640C-520 540 -480 446 -436 370Z" fill="url(#silk)"/>'
    for off,w in [(0,26),(30,6)]:
        s+=f'<path d="M{-436-off*.55} {370+off}Q{-372-off*.45} {396+off} {-312-off*.2} {372+off}" fill="none" stroke="{G3}" stroke-width="{w}"/>'
    s+=f'<path d="M-436 370Q-372 396 -312 372" fill="none" stroke="{JAS}" stroke-width="4" stroke-linecap="round" stroke-dasharray="1 10"/>'
    s+=''.join(f'<path d="{PETAL}" transform="translate({x} {y}) scale(.7)" fill="#F0DBA6"/>' for x,y in [(-440,470),(-390,520),(-460,560),(-400,610),(-495,610)])
    for k,(col,w) in enumerate([(G3,11),('#B3202F',7),('#B3202F',7),(G3,5),('#1F6B48',7),('#1F6B48',7),(G3,5),('#B3202F',7),('#B3202F',7),(G3,11)]):
        y=182+k*14.5; d=y-168; xo=-312-d*.66; xi=-216-d*.45
        s+=f'<path d="M{xo-4:.0f} {y:.0f}Q{(xo+xi)/2:.0f} {y+30:.0f} {xi+4:.0f} {y:.0f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    return s
def thumb():
    return (f'<path d="M-296 100C-292 46 -240 10 -194 22C-168 28 -146 44 -154 58C-164 70 -188 56 -208 58C-234 62 -232 96 -244 124Z" fill="{SKIN}"/>'
      f'<path d="M-296 100C-292 46 -240 10 -194 22C-168 28 -146 44 -154 58C-164 70 -188 56 -208 58C-234 62 -232 96 -244 124" fill="none" stroke="{SKD}" stroke-width="2"/>'
      f'<ellipse cx="-166" cy="46" rx="11" ry="7" transform="rotate(28 -166 46)" fill="#A5302F"/><path d="M-228 30q-6 18 2 34" stroke="{G3}" stroke-width="7" fill="none" stroke-linecap="round"/>')
def thali():
    s=f'<path d="M-270 0C-262 66 -150 108 0 108S262 66 270 0Z" fill="url(#gold)" stroke="#6E5027" stroke-width="2"/>'
    s+=f'<ellipse rx="270" ry="86" fill="url(#gold)" stroke="#6E5027" stroke-width="2"/><ellipse rx="244" ry="74" fill="#B98F4E" stroke="#F6E3B0" stroke-width="3"/>'
    s+=''.join(f'<circle cx="{257*math.cos(i*math.pi/36):.1f}" cy="{80*math.sin(i*math.pi/36):.1f}" r="3.4" fill="#F9EBC0"/>' for i in range(72))
    s+='<g transform="scale(1 .3)"><g class="spin-fast" fill="none" stroke="#7A5A2C" stroke-width="3">'
    s+=''.join(f'<path d="M0-120Q34-168 0-226Q-34-168 0-120" transform="rotate({a})"/><circle cy="-198" r="7" transform="rotate({a+15})"/>' for a in range(0,360,30))
    s+='<circle r="110"/><circle r="228"/></g></g>'
    # bowls, incense, bell
    for x,y,c in [(-150,-12,'#B3202F'),(148,-16,'#E0A21E')]:
        s+=f'<path d="M{x-36} {y}Q{x-30} {y+30} {x} {y+30}T{x+36} {y}Z" fill="url(#gold)" stroke="#6E5027"/><ellipse cx="{x}" cy="{y}" rx="36" ry="11" fill="#8A6733"/><path d="M{x-28} {y}Q{x} {y-30} {x+28} {y}Q{x} {y+8} {x-28} {y}Z" fill="{c}"/>'
    s+=f'<path d="M84-34L100-150M98-32L126-142" stroke="#5A3A22" stroke-width="3"/><circle cx="100" cy="-150" r="4" fill="#FF8A3C"/><circle cx="126" cy="-142" r="4" fill="#FF8A3C"/>'
    s+=''.join(f'<path class="smoke" d="M{x} {y}c-22-30 24-50 0-84s20-52 0-86" fill="none" stroke="{JAS}" stroke-width="3" stroke-linecap="round" style="animation-delay:{d}s"/>' for x,y,d in [(100,-154,0),(126,-146,.9)])
    s+=f'<path d="M-96-34q-4-42 18-44q22 2 18 44q-18 8-36 0z" fill="url(#gold)" stroke="#6E5027"/><path d="M-78-78v-22" stroke="#6E5027" stroke-width="7" stroke-linecap="round"/>'
    for x,y,r,c in [(-205,2,22,MARI),(-176,22,17,PINK),(-118,36,24,'#E0A21E'),(-70,48,18,ROSE),(-30,42,21,JAS),(30,46,23,MARI),(74,44,17,PINK),(118,32,24,ROSE),(170,22,19,MARI),(208,0,18,JAS),(-46,-44,16,PINK),(44,-46,18,'#E0A21E')]:
        s+=f'<ellipse cx="{x+r}" cy="{y+4}" rx="{r*.8:.0f}" ry="{r*.32:.0f}" fill="{LEAF}"/>'+flower(x,y,r,c)
    s+='<g transform="translate(0 -6) scale(1.7) translate(0 -10)">'+diya(0,10)+'</g>'
    return s
exec(open(os.path.join(HERE, 'thali.py'), encoding='utf-8').read())
