import sys, random
# Cross-section, west to east, of the raised city: the Crown (centre) is the highest point.
W,H=1400,640
X0=780; S=0.85   # px per metre horizontally
V=1.1; Y0=520    # px per metre vertically, y of 0 m
def x(m): return X0+m*S
def y(e): return Y0-e*V
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Segoe UI,Helvetica,Arial,sans-serif">',
f'<rect width="{W}" height="{H}" fill="#0f1b2b"/>',
'<text x="20" y="34" fill="#fff" font-size="24" font-weight="700">Zenith Hub: cross-section, west to east (vertical exaggerated)</text>',
'<text x="20" y="58" fill="#9fb3c8" font-size="14">Glasshouse Gardens (W) | Crown and Spire | Cascade Harbor (E). The centre is the highest point. Layers L-2 to L4.</text>']
prof=[(-640,0),(-600,0),(-600,15),(-450,15),(-450,45),(-300,45),(-300,80),(-150,80),(-150,120),(150,120),(150,80),(300,80),(300,45),(450,45),(450,15),(600,15),(600,0),(640,0)]
pts=" ".join(f"{x(a):.1f},{y(e):.1f}" for a,e in prof)
o.append(f'<polygon points="{x(-640):.1f},{y(-62):.1f} {pts} {x(640):.1f},{y(-62):.1f}" fill="#33475e"/>')
# canal
for a in (-640,600): o.append(f'<rect x="{x(a):.1f}" y="{y(0)-2:.1f}" width="{40*S:.1f}" height="10" fill="#2f86c4"/>')
# crown pool
o.append(f'<rect x="{x(-95):.1f}" y="{y(120)-2:.1f}" width="{40*S:.1f}" height="8" fill="#7fd3ff"/><rect x="{x(55):.1f}" y="{y(120)-2:.1f}" width="{40*S:.1f}" height="8" fill="#7fd3ff"/>')
# underground
o.append(f'<rect x="{x(-540):.1f}" y="{y(-12):.1f}" width="{1080*S:.1f}" height="{10*V:.1f}" fill="#1d2c3f" stroke="#7fd3ff" stroke-dasharray="4 4"/>')
o.append(f'<text x="{x(-535):.1f}" y="{y(-12)+10:.1f}" fill="#7fd3ff" font-size="11">L-1 Underground: metro, cisterns, vaults, service tunnels (-15 m)</text>')
o.append(f'<rect x="{x(-420):.1f}" y="{y(-45):.1f}" width="{840*S:.1f}" height="{14*V:.1f}" fill="#2a1d2b" stroke="#ff5d73" stroke-dasharray="10 6"/>')
o.append(f'<text x="{x(-415):.1f}" y="{y(-45)+12:.1f}" fill="#ff9aa8" font-size="11">L-2 Undercity: Tube loop, Deep Gate G6 (-40 m)</text>')
o.append(f'<rect x="{x(-120):.1f}" y="{y(60):.1f}" width="{240*S:.1f}" height="{45*V:.1f}" fill="#2a1d2b" stroke="#ff5d73" stroke-dasharray="6 4"/>')
o.append(f'<text x="{x(0):.1f}" y="{y(60)+30:.1f}" text-anchor="middle" fill="#ff9aa8" font-size="11">Old City ruins inside the mountain core</text>')
# buildings
random.seed(4)
for a0,a1,base in [(-590,-460,15),(-440,-310,45),(-290,-160,80),(-145,-100,120),(100,145,120),(160,290,80),(310,440,45),(460,590,15)]:
    a=a0
    while a<a1-15:
        w=random.randint(16,30); h=random.randint(18,50)
        o.append(f'<rect x="{x(a):.1f}" y="{y(base+h):.1f}" width="{w*S:.1f}" height="{h*V:.1f}" fill="#7fb6d9" fill-opacity="0.55" stroke="#cfefff" stroke-width="1"/>')
        a+=w+random.randint(6,14)
# spire
o.append(f'<polygon points="{x(-30):.1f},{y(120):.1f} {x(-10):.1f},{y(320):.1f} {x(10):.1f},{y(320):.1f} {x(30):.1f},{y(120):.1f}" fill="#dff6ff" fill-opacity="0.9"/>')
o.append(f'<text x="{x(0):.1f}" y="{y(320)-6:.1f}" text-anchor="middle" fill="#fff" font-size="13" font-weight="700">Zenith Spire L4 (+320 m)</text>')
o.append(f'<line x1="{x(-80):.1f}" y1="{y(132):.1f}" x2="{x(-30):.1f}" y2="{y(132):.1f}" stroke="#fff" stroke-width="4"/><line x1="{x(30):.1f}" y1="{y(132):.1f}" x2="{x(80):.1f}" y2="{y(132):.1f}" stroke="#fff" stroke-width="4"/>')
o.append(f'<text x="{x(-150):.1f}" y="{y(140):.1f}" fill="#fff" font-size="11">Halo Bridge</text>')
# cascade east: crown down to canal
o.append(f'<polyline points="{x(150):.1f},{y(120):.1f} {x(150):.1f},{y(80):.1f} {x(300):.1f},{y(80):.1f} {x(300):.1f},{y(45):.1f} {x(450):.1f},{y(45):.1f} {x(450):.1f},{y(15):.1f} {x(600):.1f},{y(15):.1f} {x(600):.1f},{y(0):.1f}" fill="none" stroke="#7ff0ff" stroke-width="6" stroke-opacity="0.8"/>')
o.append(f'<text x="{x(400):.1f}" y="{y(110):.1f}" fill="#7ff0ff" font-size="12">The Cascade (Crown to canal)</text>')
# spiral rail (west side): long descending sweeps, drawn as smooth curve from crown edge to canal
RAIL="#ff4fd8"
o.append(f'<path d="M{x(-140):.1f},{y(150):.1f} C{x(-260):.1f},{y(150):.1f} {x(-330):.1f},{y(95):.1f} {x(-400):.1f},{y(75):.1f} S{x(-560):.1f},{y(40):.1f} {x(-600):.1f},{y(25):.1f}" fill="none" stroke="{RAIL}" stroke-width="4"/>')
o.append(f'<path d="M{x(140):.1f},{y(150):.1f} C{x(260):.1f},{y(150):.1f} {x(330):.1f},{y(95):.1f} {x(400):.1f},{y(75):.1f} S{x(560):.1f},{y(40):.1f} {x(600):.1f},{y(25):.1f}" fill="none" stroke="{RAIL}" stroke-width="4"/>')
o.append(f'<text x="{x(-600):.1f}" y="{y(215):.1f}" fill="{RAIL}" font-size="12">Spiral Rails: grind down from the Crown, boost panels to ride back up</text>')
# edge rails at each terrace lip
for a,e in [(-600,15),(-450,45),(-300,80),(-150,120),(150,120),(300,80),(450,45),(600,15)]:
    o.append(f'<circle cx="{x(a):.1f}" cy="{y(e)-3:.1f}" r="4" fill="{RAIL}"/>')
o.append(f'<text x="{x(-445):.1f}" y="{y(45)+16:.1f}" fill="{RAIL}" font-size="11">● edge rail on every terrace lip</text>')
# keyaki on upper terrace west
o.append(f'<circle cx="{x(-225):.1f}" cy="{y(135):.1f}" r="30" fill="#8fe39a" fill-opacity="0.8"/><rect x="{x(-227):.1f}" y="{y(135):.1f}" width="5" height="{55*V:.1f}" fill="#8a6a4a"/>')
o.append(f'<text x="{x(-262):.1f}" y="{y(175):.1f}" fill="#8fe39a" font-size="12">Great Keyaki</text>')
# layer labels
for e,t in [(320,"L4 Spire summit"),(120,"Crown plateau +120 (L3 roofs above)"),(80,"Upper terraces +80"),(45,"Middle terraces +45"),(15,"Outer terraces +15"),(0,"Canal 0 m, gates")]:
    o.append(f'<line x1="10" y1="{y(e):.1f}" x2="{x(-640):.1f}" y2="{y(e):.1f}" stroke="#ffffff" stroke-opacity="0.15"/>')
    o.append(f'<text x="12" y="{y(e)-4:.1f}" fill="#e8f4ff" font-size="12">{t}</text>')
o.append(f'<text x="{x(-640):.1f}" y="{y(-62)+20:.1f}" fill="#9fb3c8" font-size="12">W canal / Gate 2</text><text x="{x(540):.1f}" y="{y(-62)+20:.1f}" fill="#9fb3c8" font-size="12">E canal / Gate 4</text>')
o.append('</svg>')
open(sys.argv[1],"w").write("\n".join(o))
