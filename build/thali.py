INK,RED4,YEL='#2A110C','#CF3B28','#F6CF3A'
def stroke(d,w=8,col=INK,extra=''):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def fill(d,col,extra=''):
    return f'<path d="{d}" fill="{col}" {extra}/>'
def shape(d,col,w=8):
    return f'<path d="{d}" fill="{col}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'

def bloom(x,y,r,c):
    s=''.join(f'<ellipse cx="{x}" cy="{y-r*.55:.0f}" rx="{r*.27:.0f}" ry="{r*.5:.0f}" fill="{c}" stroke="{INK}" stroke-width="4.5" transform="rotate({a} {x} {y})"/>' for a in range(0,360,36))
    return s+f'<circle cx="{x}" cy="{y}" r="{r*.3:.0f}" fill="#8A3B12" stroke="{INK}" stroke-width="4.5"/>'
def plate4():
    cx,cy,rx,ry=1440,520,740,280
    s=shape(f'M{cx-rx} {cy}A{rx} {ry} 0 0 0 {cx+rx} {cy}L{cx+rx} {cy+55}A{rx} {ry} 0 0 1 {cx-rx} {cy+55}Z','url(#gold)')
    s+=f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#E5B34C" stroke="{INK}" stroke-width="9"/>'
    s+=f'<ellipse cx="{cx}" cy="{cy+8}" rx="{rx-58}" ry="{ry-36}" fill="#C78F33" stroke="{INK}" stroke-width="7"/>'
    s+=fill(f'M{cx-690} {cy}C{cx-640} {cy-150} {cx-350} {cy-232} {cx} {cy-232}C{cx-330} {cy-190} {cx-600} {cy-110} {cx-690} {cy}Z','#F9DB80')
    s+=fill(f'M{cx+690} {cy+20}C{cx+640} {cy+170} {cx+350} {cy+245} {cx+40} {cy+250}C{cx+360} {cy+200} {cx+600} {cy+130} {cx+690} {cy+20}Z','#F9DB80')
    s+=''.join(f'<circle cx="{cx+(rx-28)*math.cos(i*math.pi/40):.0f}" cy="{cy+3+(ry-17)*math.sin(i*math.pi/40):.0f}" r="9" fill="#FFF0B8"/>' for i in range(80))
    s+=f'<g transform="translate({cx} {cy+10}) scale(1 .34)"><g class="spin-fast" fill="none" stroke="#8C5E1E" stroke-width="9">'
    s+=''.join(f'<path d="M0-340Q80-450 0-560Q-80-450 0-340" transform="rotate({a})"/><circle cy="-500" r="18" transform="rotate({a+15})"/>' for a in range(0,360,30))
    s+='<circle r="330"/><circle r="580"/></g></g>'
    # sandalwood sticks
    for d in ('M1150 450L1630 340','M1190 490L1660 385'):
        s+=stroke(d,52)+stroke(d,38,'#A8331F')+stroke(d,9,'#E2683F',extra='transform="translate(0 -9)"')
    # kalash
    body='M1770 300C1690 345 1682 468 1762 532L1780 566C1820 592 1886 592 1926 566L1944 532C2024 468 2016 345 1936 300C1914 272 1916 240 1950 205L1756 205C1790 240 1792 272 1770 300Z'
    s+=shape(body,'url(#gold)',9)+fill('M1760 340C1725 390 1730 470 1782 520C1765 460 1765 390 1790 335Z','#FCE59A')+fill('M1925 330C1985 385 1975 470 1915 540C1945 470 1948 400 1902 330Z','#9A6A24')
    s+=stroke('M1770 300Q1852 330 1936 300M1714 410Q1852 456 1990 410',8)
    s+=f'<ellipse cx="1852" cy="196" rx="122" ry="36" fill="url(#gold)" stroke="{INK}" stroke-width="9"/><ellipse cx="1852" cy="194" rx="88" ry="21" fill="#4A2A10" stroke="{INK}" stroke-width="6"/>'
    # incense holder and sticks
    for tx,ty in [(726,-96),(830,-128),(1011,-122),(1111,-128)]:
        s+=stroke(f'M1008 428L{tx} {ty}',11,'#241208')+f'<circle cx="{tx}" cy="{ty}" r="13" fill="#FF8A3C"/>'
    s+=''.join(f'<g transform="translate({tx} {ty}) scale(2.3)"><path class="smoke" d="M0 0c-22-30 24-50 0-84s20-52 0-86" fill="none" stroke="#FBF7EC" stroke-width="3" stroke-linecap="round" style="animation-delay:{d}s"/></g>' for tx,ty,d in [(726,-106,0),(1111,-138,1.1)])
    s+=shape('M940 440C976 470 968 505 924 548C890 612 1122 612 1092 548C1048 505 1040 470 1076 440Z','url(#gold)',9)+fill('M936 560C945 535 975 505 985 470C990 520 975 560 962 582Z','#FCE59A')
    s+=f'<ellipse cx="1008" cy="432" rx="108" ry="33" fill="url(#gold)" stroke="{INK}" stroke-width="9"/><ellipse cx="1008" cy="430" rx="72" ry="18" fill="#6E4516"/>'
    for x,y,r,c in [(884,484,60,YEL),(882,590,66,YEL),(1192,520,64,YEL),(1045,650,50,'#EE7B22'),(1252,652,74,RED4),(1648,566,60,YEL),(1706,656,70,RED4),(1842,624,62,YEL),(1994,600,60,'#EFBFC4')]:
        s+=bloom(x,y,r,c)
    # brass lamp in the same outlined style
    s+='<circle class="glow" cx="1452" cy="420" r="230" fill="url(#g)"/>'
    s+=shape('M1412 610L1395 650C1420 668 1484 668 1508 650L1492 610Z','url(#gold)',9)
    s+=shape('M1282 528C1290 590 1350 626 1452 626C1554 626 1614 590 1622 528Z','url(#gold)',9)+fill('M1310 546C1326 582 1360 604 1404 612C1370 590 1352 570 1346 548Z','#FCE59A')+fill('M1594 546C1578 584 1540 606 1500 614C1538 590 1554 568 1556 548Z','#9A6A24')
    s+=f'<ellipse cx="1452" cy="528" rx="170" ry="48" fill="url(#gold)" stroke="{INK}" stroke-width="9"/><ellipse cx="1452" cy="528" rx="132" ry="32" fill="#B4561C" stroke="{INK}" stroke-width="6"/>'
    s+=f'<g class="flame" style="transform-origin:1452px 524px">'+shape('M1452 330C1500 400 1520 460 1500 500C1482 534 1422 534 1404 500C1384 460 1404 400 1452 330Z','#FF9B2F',8)+fill('M1452 400C1478 440 1486 476 1472 498C1462 514 1442 514 1432 498C1418 476 1426 440 1452 400Z','#FFF0A8')+'</g>'
    return s
