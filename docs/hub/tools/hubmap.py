import math, sys
out = sys.argv[1]
CX=630; CY=550; S=0.7  # px per metre
def P(b,r): return (CX+r*S*math.sin(math.radians(b)), CY-r*S*math.cos(math.radians(b)))
D=[("GTF","Gatefront Concourse",180,"#7fd3ff"),("JZQ","Jazz Quarter",225,"#c98bff"),("GDN","Glasshouse Gardens",270,"#8fe39a"),
   ("AER","Aero Heights",315,"#9fe8ff"),("FND","Foundry Row",0,"#ffb36b"),("ACD","Academy &amp; Observatory",45,"#ffe27a"),
   ("HRB","Cascade Harbor",90,"#6fc7e0"),("SKY","Skyport",135,"#ff9fc4")]
NPC=[
(1,"SPR","G",200,62,"Mission board plaza at the foot of the Spire"),
(2,"SPR","I",300,24,"Spire lobby atrium, ground floor"),
(3,"SPR","R",60,24,"Spire summit observation ring (+220 m)"),
(4,"SPR","G",115,105,"Halo Bridge over the Crown Pool, east span, beside the music kiosk"),
(5,"GTF","G",180,555,"Gate 1 arch plaza, next to the gate console"),
(6,"GTF","I",168,420,"Transit Hall ticket lounge"),
(7,"GTF","R",195,360,"Billboard gantry above the South Spoke"),
(8,"GTF","U",186,250,"Metro Central, platform 2"),
(9,"JZQ","I",225,330,"Bluenote Dome club, stage-side booth"),
(10,"JZQ","G",242,470,"Rain-glass arcade, record stall"),
(11,"JZQ","R",213,410,"Rooftop bandstand on the Saxophone Tower"),
(12,"JZQ","H",232,195,"Speakeasy behind a door under the Upper Loop stairs"),
(13,"GDN","G",270,262,"Great Keyaki root plaza"),
(14,"GDN","I",286,380,"Biodome 2 hydroponics lab"),
(15,"GDN","R",258,520,"Canopy walk on top of the vertical farm stack"),
(16,"GDN","U",274,330,"Irrigation cistern, pump gallery"),
(17,"AER","I",315,340,"Bubble Tower 3 apartment lobby"),
(18,"AER","R",304,470,"Sky pool deck on Bubble Tower 1"),
(19,"AER","G",326,205,"Upper terrace tram stop"),
(20,"AER","H",332,575,"Maintenance ledge on the canal wall below the outer terrace (grapple only)"),
(21,"FND","I",0,380,"Main forge workshop"),
(22,"FND","G",348,250,"Loading yard under the Big Crane"),
(23,"FND","R",12,485,"Cab of the Big Crane"),
(24,"FND","U",6,315,"Checkpoint in the Deep Gate access tunnel"),
(25,"ACD","I",45,350,"Library atrium mezzanine"),
(26,"ACD","R",56,525,"Observatory dish catwalk"),
(27,"ACD","G",34,225,"Lecture garden amphitheatre"),
(28,"ACD","U",50,290,"Server vault, cold aisle"),
(29,"HRB","G",84,575,"Canal pier at the foot of the Cascade"),
(30,"HRB","R",78,175,"Lookout at the Cascade source, Crown edge"),
(31,"HRB","I",100,340,"Teahouse behind the waterfall"),
(32,"HRB","U",100,120,"Old City ruins inside the mountain core, under the Crown"),
(33,"SKY","R",135,560,"Airship mast mooring ring, beside Gate 5"),
(34,"SKY","I",142,400,"Pilot lounge in the control tower"),
(35,"SKY","G",124,270,"Courier depot ramp on the Upper Loop"),
]
LAYER={"G":"Street / terrace","I":"Interior","R":"Rooftop / high","U":"Underground","H":"Hidden"}
if out=="table":
    names=dict((d[0],d[1]) for d in D); names["SPR"]="Spire Crown"
    print("| ID | District | Layer | Marker (bearing°, radius m) | Location |\n|---|---|---|---|---|")
    for n,d,l,b,r,t in NPC:
        print(f"| `NPC_{n:02d}` | {names[d]} (`{d}`) | {LAYER[l]} | {b}°, {r} m | {t} |")
    sys.exit()
o=[]
W,H=1600,1110
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Segoe UI,Helvetica,Arial,sans-serif">')
o.append(f'<rect width="{W}" height="{H}" fill="#0f1b2b"/>')
o.append('<text x="20" y="34" fill="#fff" font-size="24" font-weight="700">Zenith Hub: top-down layout (greybox plan, not to final scale)</text>')
o.append('<text x="20" y="58" fill="#9fb3c8" font-size="14">North is up. Centre is HIGHEST: terraces step DOWN from the Crown (+120 m) to the canal (0 m). 1 grid ring = 150 m. Diameter ~1.2 km.</text>')
# wedges
def wedge(b,r0,r1,col,op):
    a0,a1=b-22.5,b+22.5
    x0,y0=P(a0,r1);x1,y1=P(a1,r1);x2,y2=P(a1,r0);x3,y3=P(a0,r0)
    return f'<path d="M{x0:.1f},{y0:.1f} A{r1*S},{r1*S} 0 0 1 {x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} A{r0*S},{r0*S} 0 0 0 {x3:.1f},{y3:.1f} Z" fill="{col}" fill-opacity="{op}" stroke="#0f1b2b" stroke-width="2"/>'
for code,name,b,col in D:
    o.append(wedge(b,150,300,col,0.72)); o.append(wedge(b,300,450,col,0.50)); o.append(wedge(b,450,600,col,0.30))
# outer canal (water at ground level) + rim edge
o.append(f'<circle cx="{CX}" cy="{CY}" r="{615*S}" fill="none" stroke="#2f86c4" stroke-width="{30*S}"/>')
o.append(f'<circle cx="{CX}" cy="{CY}" r="{600*S}" fill="none" stroke="#e8f4ff" stroke-width="3"/>')
# crown plateau (highest)
o.append(f'<circle cx="{CX}" cy="{CY}" r="{150*S}" fill="#e9f7ff"/>')
o.append(f'<circle cx="{CX}" cy="{CY}" r="{95*S}" fill="#7fd3ff" fill-opacity="0.8"/>')
o.append(f'<circle cx="{CX}" cy="{CY}" r="{55*S}" fill="#e9f7ff"/>')
o.append(f'<circle cx="{CX}" cy="{CY}" r="{75*S}" fill="none" stroke="#ffffff" stroke-width="5"/>')
o.append(f'<circle cx="{CX}" cy="{CY}" r="{40*S}" fill="#ffffff" stroke="#9fb3c8" stroke-width="3"/>')
o.append(f'<text x="{CX}" y="{CY+5}" text-anchor="middle" font-size="12" font-weight="700" fill="#0f1b2b">SPIRE</text>')
# loops
for r,lab in [(150,"Crown Loop"),(300,"Upper Loop"),(450,"Middle Loop")]:
    o.append(f'<circle cx="{CX}" cy="{CY}" r="{r*S}" fill="none" stroke="#ffffff" stroke-width="3" stroke-opacity="0.85"/>')
# undercity tube
o.append(f'<circle cx="{CX}" cy="{CY}" r="{225*S}" fill="none" stroke="#ff5d73" stroke-width="3" stroke-dasharray="10 7"/>')
# spokes
for code,name,b,col in D:
    x0,y0=P(b,40);x1,y1=P(b,600)
    o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#ffffff" stroke-width="5" stroke-opacity="0.9"/>')
# undercity spokes (4)
for b in (0,90,180,270):
    x0,y0=P(b,40);x1,y1=P(b,225)
    o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#ff5d73" stroke-width="3" stroke-dasharray="10 7"/>')
# skyline grapple line (rooftop route) zig-zag ring at ~ 380/520
pts=[]
for i in range(16):
    b=i*22.5+11.25; r=390 if i%2 else 520
    pts.append(P(b,r))
pts.append(pts[0])
o.append('<polyline points="'+" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)+'" fill="none" stroke="#ffd84d" stroke-width="3" stroke-dasharray="3 6"/>')
# grind rails: terrace-edge rails (thin) + two Sonic-style spiral rails
RAIL="#ff4fd8"
for r in (158,308,458,592):
    o.append(f'<circle cx="{CX}" cy="{CY}" r="{r*S}" fill="none" stroke="{RAIL}" stroke-width="1.6" stroke-opacity="0.9"/>')
for start in (200,20):
    pts=[]
    for i in range(0,181):
        t=i/180; b=start+t*540; r=150+t*450
        pts.append(P(b,r))
    o.append('<polyline points="'+" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)+f'" fill="none" stroke="{RAIL}" stroke-width="4"/>')
# spoke handrails (rail on each spoke, offset)
for code,name,b,col in D:
    x0,y0=P(b+3,160);x1,y1=P(b+1.2,592)
    o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{RAIL}" stroke-width="1.6"/>')
# Spire ziplines (guy-wires to each Upper terrace)
for code,name,b,col in D:
    x0,y0=P(b+8,40);x1,y1=P(b+8,270)
    o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#ff4fd8" stroke-width="2" stroke-dasharray="1 4" stroke-linecap="round"/>')
# boost panels on spirals
for start in (200,20):
    for t in (0.15,0.35,0.55,0.75,0.95):
        x,y=P(start+t*540,150+t*450)
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#fff" stroke="{RAIL}" stroke-width="2"/>')
# cascade
x0,y0=P(94,600);x1,y1=P(94,150)
o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#7ff0ff" stroke-width="12" stroke-opacity="0.55"/>')
# district labels
for code,name,b,col in D:
    x,y=P(b+14,650); sb=math.sin(math.radians(b+14)); anc="middle" if abs(sb)<0.3 else ("start" if sb>0 else "end")
    o.append(f'<text x="{x:.1f}" y="{y+5:.1f}" text-anchor="{anc}" font-size="15" font-weight="700" fill="{col}" stroke="#0f1b2b" stroke-width="3" paint-order="stroke">{name}</text>')
# landmarks
LM=[("L1",240,32,"Zenith Spire"),("L2",280,232,"Great Keyaki"),("L3",222,330,"Bluenote Dome"),("L4",310,470,"Bubble Towers"),
    ("L5",354,445,"Big Crane"),("L6",46,560,"Observatory Dish"),("L7",96,420,"The Cascade"),("L8",150,575,"Airship Mast"),("L9",180,75,"Halo Bridge")]
for k,b,r,n in LM:
    x,y=P(b,r)
    o.append(f'<polygon points="{x:.1f},{y-11:.1f} {x+10:.1f},{y:.1f} {x:.1f},{y+11:.1f} {x-10:.1f},{y:.1f}" fill="#ffffff" stroke="#0f1b2b" stroke-width="2"/>')
    o.append(f'<text x="{x:.1f}" y="{y+4:.1f}" text-anchor="middle" font-size="9" font-weight="700" fill="#0f1b2b">{k[1:]}</text>')
# gates
G=[("G1",180,612,"Besieged Suburb (alpha)"),("G2",270,612,"Zone TBD"),("G3",0,612,"Zone TBD"),("G4",90,612,"Zone TBD"),("G5",135,600,"Sky Gate"),("G6",352,335,"Deep Gate (L-2)")]
for g,b,r,n in G:
    x,y=P(b,r)
    o.append(f'<rect x="{x-17:.1f}" y="{y-13:.1f}" width="34" height="26" rx="6" fill="#ff7a3d" stroke="#fff" stroke-width="3"/>')
    o.append(f'<text x="{x:.1f}" y="{y+5:.1f}" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">{g}</text>')
# NPCs
for n,d,l,b,r,t in NPC:
    x,y=P(b,r); lab=str(n)
    if l=="G": sh=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="#ffffff" stroke="#0f1b2b" stroke-width="2"/>'
    elif l=="I": sh=f'<rect x="{x-10:.1f}" y="{y-10:.1f}" width="20" height="20" fill="#ffffff" stroke="#0f1b2b" stroke-width="2"/>'
    elif l=="R": sh=f'<polygon points="{x:.1f},{y-13:.1f} {x+12:.1f},{y+9:.1f} {x-12:.1f},{y+9:.1f}" fill="#ffd84d" stroke="#0f1b2b" stroke-width="2"/>'
    elif l=="U": sh=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="#0f1b2b" stroke="#ff5d73" stroke-width="3"/>'
    else: sh=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="#0f1b2b" stroke="#ffffff" stroke-width="2" stroke-dasharray="3 2"/>'
    fc="#0f1b2b" if l in "GIR" else "#ffffff"
    o.append(sh+f'<text x="{x:.1f}" y="{y+4:.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="{fc}">{lab}</text>')
# compass
o.append(f'<text x="{CX}" y="{CY-600*S-34}" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">N</text>')
# legend
lx=1250; ly=110
def li(svg,txt):
    global ly
    o.append(f'<g transform="translate({lx},{ly})">{svg}</g><text x="{lx+34}" y="{ly+5}" fill="#e8f4ff" font-size="14">{txt}</text>'); ly+=30
o.append(f'<text x="{lx}" y="{ly-30}" fill="#fff" font-size="17" font-weight="700">Legend</text>')
li('<line x1="0" y1="0" x2="24" y2="0" stroke="#fff" stroke-width="5"/>','Spoke avenue (radial, outward = downhill)')
li('<line x1="0" y1="0" x2="24" y2="0" stroke="#ff4fd8" stroke-width="4"/>','Spiral Rail (Sonic-style speed line)')
li('<line x1="0" y1="0" x2="24" y2="0" stroke="#ff4fd8" stroke-width="1.6"/>','Edge and handrails (skate grinds)')
li('<line x1="0" y1="0" x2="24" y2="0" stroke="#ff4fd8" stroke-width="2" stroke-dasharray="1 4" stroke-linecap="round"/>','Spire zipline (hang and slide)')
li('<circle cx="12" cy="0" r="5" fill="#fff" stroke="#ff4fd8" stroke-width="2"/>','Boost panel on rail')
li('<line x1="0" y1="0" x2="24" y2="0" stroke="#fff" stroke-width="3"/>','Loop road (ring, circuit)')
li('<line x1="0" y1="0" x2="24" y2="0" stroke="#ffd84d" stroke-width="3" stroke-dasharray="3 6"/>','Skyline Line (rooftop grapple route)')
li('<line x1="0" y1="0" x2="24" y2="0" stroke="#ff5d73" stroke-width="3" stroke-dasharray="10 7"/>','Undercity Tube (L-2 tunnels)')
li('<line x1="0" y1="0" x2="24" y2="0" stroke="#7ff0ff" stroke-width="10" stroke-opacity="0.55"/>','The Cascade (Crown to canal slide)')
li('<circle cx="12" cy="0" r="9" fill="none" stroke="#fff" stroke-width="5"/>','Halo Bridge (ring over Crown Pool)')
li('<rect x="0" y="-11" width="26" height="22" rx="5" fill="#ff7a3d" stroke="#fff" stroke-width="2"/>','Gate to another zone')
li('<polygon points="12,-11 22,0 12,11 2,0" fill="#fff"/>','Landmark (L1 to L9)')
ly+=10
o.append(f'<text x="{lx}" y="{ly}" fill="#fff" font-size="17" font-weight="700">NPC markers (35)</text>'); ly+=30
li('<circle cx="12" cy="0" r="9" fill="#fff" stroke="#0f1b2b" stroke-width="2"/>','Street / terrace')
li('<rect x="3" y="-9" width="18" height="18" fill="#fff"/>','Interior')
li('<polygon points="12,-11 23,8 1,8" fill="#ffd84d"/>','Rooftop / high')
li('<circle cx="12" cy="0" r="9" fill="#0f1b2b" stroke="#ff5d73" stroke-width="3"/>','Underground')
li('<circle cx="12" cy="0" r="9" fill="#0f1b2b" stroke="#fff" stroke-width="2" stroke-dasharray="3 2"/>','Hidden (needs movement skill)')
ly+=10
o.append(f'<text x="{lx}" y="{ly}" fill="#fff" font-size="17" font-weight="700">Terrace tint</text>'); ly+=24
for t in ["White centre = Crown plateau (+120 m)","Strong = Upper terraces (+80 m)","Mid = Middle terraces (+45 m)","Faint = Outer terraces (+15 m)","Blue ring = canal (0 m), gates"]:
    o.append(f'<text x="{lx}" y="{ly}" fill="#e8f4ff" font-size="14">{t}</text>'); ly+=22
o.append('</svg>')
open(out,"w").write("\n".join(o))
