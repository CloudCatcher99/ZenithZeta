import sys
W,H=1400,600
X0=780; S=0.85
V=1.3; Y0=430
def x(m): return X0+m*S
def y(e): return Y0-e*V
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Segoe UI,Helvetica,Arial,sans-serif">',
f'<rect width="{W}" height="{H}" fill="#0f1b2b"/>',
'<text x="20" y="34" fill="#fff" font-size="24" font-weight="700">Zenith Hub: cross-section, west to east (vertical exaggerated)</text>',
'<text x="20" y="58" fill="#9fb3c8" font-size="14">Glasshouse Gardens (W) | Lagoon and Spire | Cascade Harbor (E). Layers L-2 to L4.</text>']
# ground profile: terraces both sides
prof=[(-640,75),(-600,75),(-450,75),(-450,45),(-300,45),(-300,20),(-150,20),(-150,0),(-40,0),(-40,0),(40,0),(150,0),(150,20),(300,20),(300,45),(450,45),(450,75),(600,75),(640,75)]
pts=" ".join(f"{x(a):.1f},{y(e):.1f}" for a,e in prof)
o.append(f'<polygon points="{x(-640):.1f},{y(-60):.1f} {pts} {x(640):.1f},{y(-60):.1f}" fill="#33475e"/>')
# lagoon water
o.append(f'<rect x="{x(-150):.1f}" y="{y(0)-2:.1f}" width="{(300)*S:.1f}" height="14" fill="#2f86c4"/>')
# underground layers
o.append(f'<rect x="{x(-560):.1f}" y="{y(-12):.1f}" width="{1120*S:.1f}" height="{10*V:.1f}" fill="#1d2c3f" stroke="#7fd3ff" stroke-dasharray="4 4"/>')
o.append(f'<text x="{x(-555):.1f}" y="{y(-12)+12:.1f}" fill="#7fd3ff" font-size="12">L-1 Underground: metro concourse, cisterns, vaults, service tunnels (-15 m)</text>')
o.append(f'<rect x="{x(-420):.1f}" y="{y(-40):.1f}" width="{840*S:.1f}" height="{14*V:.1f}" fill="#2a1d2b" stroke="#ff5d73" stroke-dasharray="10 6"/>')
o.append(f'<text x="{x(-415):.1f}" y="{y(-40)+14:.1f}" fill="#ff9aa8" font-size="12">L-2 Undercity: Tube loop, Old City ruins, Deep Gate G6 (-40 m)</text>')
# spire
o.append(f'<polygon points="{x(-30):.1f},{y(0):.1f} {x(-12):.1f},{y(220):.1f} {x(12):.1f},{y(220):.1f} {x(30):.1f},{y(0):.1f}" fill="#dff6ff" fill-opacity="0.85"/>')
o.append(f'<text x="{x(0):.1f}" y="{y(222)-6:.1f}" text-anchor="middle" fill="#fff" font-size="13" font-weight="700">Zenith Spire L4 (+220 m)</text>')
# halo bridge
o.append(f'<line x1="{x(-95):.1f}" y1="{y(12):.1f}" x2="{x(-30):.1f}" y2="{y(12):.1f}" stroke="#fff" stroke-width="4"/><line x1="{x(30):.1f}" y1="{y(12):.1f}" x2="{x(95):.1f}" y2="{y(12):.1f}" stroke="#fff" stroke-width="4"/>')
# buildings
import random; random.seed(4)
for a0,a1,base in [(-590,-460,75),(-440,-310,45),(-290,-160,20),(160,290,20),(310,440,45),(460,590,75)]:
    a=a0
    while a<a1-15:
        w=random.randint(18,32); h=random.randint(18,55)
        o.append(f'<rect x="{x(a):.1f}" y="{y(base+h):.1f}" width="{w*S:.1f}" height="{h*V:.1f}" fill="#7fb6d9" fill-opacity="0.55" stroke="#cfefff" stroke-width="1"/>')
        a+=w+random.randint(6,14)
# cascade
o.append(f'<polyline points="{x(600):.1f},{y(75):.1f} {x(450):.1f},{y(75):.1f} {x(450):.1f},{y(45):.1f} {x(300):.1f},{y(45):.1f} {x(300):.1f},{y(20):.1f} {x(150):.1f},{y(20):.1f} {x(150):.1f},{y(0):.1f}" fill="none" stroke="#7ff0ff" stroke-width="6" stroke-opacity="0.8"/>')
# Great keyaki
o.append(f'<circle cx="{x(-240):.1f}" cy="{y(80):.1f}" r="38" fill="#8fe39a" fill-opacity="0.8"/><rect x="{x(-243):.1f}" y="{y(80):.1f}" width="6" height="{60*V:.1f}" fill="#8a6a4a"/>')
# skyline line arc
o.append(f'<path d="M{x(-600):.1f},{y(140):.1f} Q{x(-300):.1f},{y(200):.1f} {x(-20):.1f},{y(150):.1f}" fill="none" stroke="#ffd84d" stroke-width="3" stroke-dasharray="3 6"/>')
o.append(f'<path d="M{x(20):.1f},{y(150):.1f} Q{x(300):.1f},{y(200):.1f} {x(600):.1f},{y(140):.1f}" fill="none" stroke="#ffd84d" stroke-width="3" stroke-dasharray="3 6"/>')
o.append(f'<text x="{x(-600):.1f}" y="{y(205):.1f}" fill="#ffd84d" font-size="12">Skyline Line: grapple anchors on rooftops/masts (L3 to L4)</text>')
# layer labels on left
for e,t in [(220,"L4 Summit / sky"),(100,"L3 Rooftops +95 to +130"),(75,"Upper terraces +75 (rim, gates)"),(45,"Middle terraces +45"),(20,"Lower terraces +20"),(0,"L0 Lagoon 0 m")]:
    o.append(f'<line x1="10" y1="{y(e):.1f}" x2="{x(-640):.1f}" y2="{y(e):.1f}" stroke="#ffffff" stroke-opacity="0.15"/>')
    o.append(f'<text x="12" y="{y(e)-4:.1f}" fill="#e8f4ff" font-size="12">{t}</text>')
# updraft
for a in (-375,375):
    o.append(f'<line x1="{x(a):.1f}" y1="{y(45):.1f}" x2="{x(a):.1f}" y2="{y(150):.1f}" stroke="#b6ffea" stroke-width="3" stroke-dasharray="2 5"/>')
    o.append(f'<text x="{x(a)-45:.1f}" y="{y(158):.1f}" fill="#b6ffea" font-size="11">Updraft fountain</text>')
o.append(f'<text x="{x(500):.1f}" y="{y(125):.1f}" fill="#7ff0ff" font-size="12">The Cascade</text>')
o.append(f'<text x="{x(-275):.1f}" y="{y(80)+50:.1f}" fill="#8fe39a" font-size="12">Great Keyaki</text>')
o.append(f'<text x="{x(-630):.1f}" y="{y(-60)+30:.1f}" fill="#9fb3c8" font-size="12">W rim wall / Gate 2</text><text x="{x(500):.1f}" y="{y(-60)+30:.1f}" fill="#9fb3c8" font-size="12">E rim wall / Gate 4</text>')
o.append('</svg>')
open(sys.argv[1],"w").write("\n".join(o))
