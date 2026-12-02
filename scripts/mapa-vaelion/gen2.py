# Generador del mapa de Vaelion. Uso: cd scripts/mapa-vaelion && python3 gen2.py  (escribe mapa-vaelion.svg; copiarlo a content/vaelion/mapas/)
import math
exec(open('base.py').read())
X0,X1,H=-400,1780,940
W=X1-X0
out=[]
A=out.append
def pts(p): return " ".join(f"{a:.1f},{b:.1f}" for a,b in p)
def rot_rect(cx,cy,w,h,ang,cls="",style=""):
    return f'<rect x="{cx-w/2:.1f}" y="{cy-h/2:.1f}" width="{w}" height="{h}" transform="rotate({ang} {cx} {cy})" class="{cls}" style="{style}"/>'
def bridge(x1,y1,x2,y2,w):
    dx,dy=x2-x1,y2-y1; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; nx,ny=-uy,ux; h=w/2
    s=f'<g><polygon points="{pts([(x1+nx*h,y1+ny*h),(x2+nx*h,y2+ny*h),(x2-nx*h,y2-ny*h),(x1-nx*h,y1-ny*h)])}" class="deck"/>'
    s+=f'<line x1="{x1+nx*h:.1f}" y1="{y1+ny*h:.1f}" x2="{x2+nx*h:.1f}" y2="{y2+ny*h:.1f}" class="rail"/><line x1="{x1-nx*h:.1f}" y1="{y1-ny*h:.1f}" x2="{x2-nx*h:.1f}" y2="{y2-ny*h:.1f}" class="rail"/>'
    for i in range(1,int(L//28)):
        px,py=x1+ux*i*28,y1+uy*i*28
        s+=f'<line x1="{px+nx*(h+3):.1f}" y1="{py+ny*(h+3):.1f}" x2="{px-nx*(h+3):.1f}" y2="{py-ny*(h+3):.1f}" class="pier"/>'
    return s+'</g>'
def aqueduct(p):
    d=line(p) if len(p)>2 else f"M{p[0][0]},{p[0][1]} L{p[1][0]},{p[1][1]}"
    return f'<path d="{d}" class="aqb"/><path d="{d}" class="aqa"/><path d="{d}" class="aqc"/>'
def channel(p): return f'<path d="{line(p)}" class="chan"/>'

# ---------- docks ----------
def near(p,segs,r):
    for (a,b) in segs:
        ax,ay=a;bx,by=b;dx,dy=bx-ax,by-ay;t=max(0,min(1,((p[0]-ax)*dx+(p[1]-ay)*dy)/(dx*dx+dy*dy)))
        if math.hypot(p[0]-ax-t*dx,p[1]-ay-t*dy)<r: return True
    return False
bridge_segs=[((0,557),(500,482)),((905,420),(1380,420)),((960,392),(1060,385))]
def docks():
    s=""
    i_cliff0=coast.index((470,130)); 
    # port coast: from (990,320)-> around -> (470,130) ; cliffs from (525,152) to (990,320)
    start=coast.index((975,340)); seq=coast[start:]+coast[:coast.index((500,140))+1]
    # resample
    res=[]
    for a,b in zip(seq,seq[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,int(L//1))
        for k in range(n): res.append((a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n,(b[0]-a[0])/L,(b[1]-a[1])/L))
    acc=0; last=None
    for (x,y,ux,uy) in res:
        acc+=1
        harbor = 805<=x<=950 and 600<=y<=800
        south = y>820
        sp = 9 if harbor else (12 if south else 17)
        if acc<sp: continue
        acc=0
        if near((x,y),bridge_segs,22): continue
        nx,ny=uy,-ux
        L = 20 if harbor else (13 if south else 9)
        s+=f'<line x1="{x-nx*3:.1f}" y1="{y-ny*3:.1f}" x2="{x+nx*L:.1f}" y2="{y+ny*L:.1f}" class="dock"/>'
    return s

# ---------- landmarks ----------
P=[ # (n, name, x, y) Ciudad Portuaria
 (1,"Muelles del Elaris",842,700),(2,"Compañía Mercante del Horizonte",862,768),(3,"La Última Boya",648,852),
 (4,"Posada del Remo Rojo",735,842),(5,"Casa de las Sedas",440,300),(6,"Lonja de las Cuatro Cuencas",815,742),
 (7,"Aduana de los Dos Umbrales",946,478),(8,"Astilleros de la Quilla de Bronce",893,818),(9,"Patio de los Carreteros",430,565),
 (10,"Casa de la Marea Serena",490,738)]
M=[(11,"La Gran Arena",655,625),(12,"Foro de la Concordia",680,470),(13,"Mercado de los Mil Toldos",555,512),
 (14,"La Aguja de Etherion",608,490),(15,"Universidad Imperial de Vaelion",545,305),(16,"Basílica de la Balanza",683,446),
 (17,"Termas de las Siete Fuentes",568,668),(18,"Casa de los Clanes",715,652),(19,"Gran Biblioteca de los Anales",585,238),
 (20,"Parque de la Laguna",612,578),(21,"Jardines del Talud",662,380),(22,"Campos de los Clanes",728,700),(23,"Parque Oriental",838,515),(24,"Bosque del Risco",585,195)]
D=[(25,"Palacio Imperial de Vaelion",880,122),(26,"Gran Templo del Sol Justo",800,212),(27,"Jardines de la Madre Viva",680,272),
 (28,"Bastión de la Lanza",905,345),(29,"Templo de los Arcos Perfectos",850,325),(30,"Observatorio del Velo Arcano",995,195),
 (31,"Basílica de la Primera Luz",735,345),(32,"Templo de las Mil Voces",705,150),(33,"Pórtico de las Coronas",790,362),
 (34,"Anfiteatro de los Astros",905,250),(35,"Templo Silente (abandonado)",640,207)]

A(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{X0} 0 {W} {H}" font-family="Georgia, 'Palatino Linotype', serif">
<defs>
 <pattern id="waves" width="40" height="18" patternUnits="userSpaceOnUse"><path d="M2,10 q5,-5 10,0 t10,0" fill="none" stroke="#7fa3b5" stroke-width="0.9" opacity="0.55"/></pattern>
 <pattern id="pPort" width="12" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(28)">
  <rect width="12" height="10" fill="#e4d4ae"/>
  <rect x="0.5" y="0.5" width="5" height="4" fill="#b59a6c"/><rect x="6.5" y="0.5" width="5" height="4" fill="#a98e60"/>
  <rect x="0.5" y="5.5" width="3" height="4" fill="#a98e60"/><rect x="4.5" y="5.5" width="7" height="4" fill="#b59a6c"/></pattern>
 <pattern id="pMayA" width="20" height="18" patternUnits="userSpaceOnUse" patternTransform="rotate(-6)">
  <rect width="20" height="18" fill="#e8d9b2"/><rect x="1.8" y="1.8" width="16.4" height="14.4" fill="#c7aa76"/><rect x="5.5" y="5" width="9" height="8" fill="#e1cfa3"/></pattern>
 <pattern id="pMayB" width="20" height="18" patternUnits="userSpaceOnUse" patternTransform="rotate(24)">
  <rect width="20" height="18" fill="#e8d9b2"/><rect x="1.8" y="1.8" width="16.4" height="14.4" fill="#c7aa76"/><rect x="5.5" y="5" width="9" height="8" fill="#e1cfa3"/></pattern>
 <pattern id="pDiv" width="30" height="26" patternUnits="userSpaceOnUse" patternTransform="rotate(8)">
  <rect width="30" height="26" fill="#e3cf9c"/><rect x="2" y="2" width="15" height="10" fill="#b58f52"/><rect x="5" y="5" width="9" height="4" fill="#e3cf9c"/>
  <rect x="19" y="3" width="9" height="8" rx="1" fill="#a8b783"/><rect x="3" y="15" width="11" height="9" rx="1" fill="#a8b783"/><rect x="16" y="14" width="12" height="9" fill="#b58f52"/></pattern>
 <clipPath id="cIsl"><path d="{poly(coast)}"/></clipPath>
 <clipPath id="cMay"><path d="{poly(mayor)}"/></clipPath>
 <clipPath id="cDiv"><path d="{poly(divino)}"/></clipPath>
 <filter id="shadow" x="-5%" y="-5%" width="110%" height="110%"><feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#2b4a5a" flood-opacity="0.35"/></filter>
</defs>
<style>
 .deck{{fill:#d9cdb3}} .rail{{stroke:#4a3b2a;stroke-width:2}} .pier{{stroke:#4a3b2a;stroke-width:1.4}}
 .dock{{stroke:#5b4330;stroke-width:2.6;stroke-linecap:butt}}
 .blvd{{fill:none;stroke:#f3e9cf;stroke-width:6;stroke-linecap:round;stroke-linejoin:round}}
 .blvdE{{fill:none;stroke:#6f8a4a;stroke-width:9;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1.5 3}}
 .street{{fill:none;stroke:#f1e6c9;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}}
 .cer{{fill:none;stroke:#fbf2d6;stroke-width:7;stroke-linecap:round;stroke-linejoin:round}}
 .stairs{{fill:none;stroke:#7a5c34;stroke-width:6;stroke-dasharray:1.2 2.2}}
 .aqb{{fill:none;stroke:#3b2a1a;stroke-width:7;stroke-linecap:round;stroke-linejoin:round}}
 .aqa{{fill:none;stroke:#cfd9dc;stroke-width:5;stroke-linecap:round;stroke-linejoin:round}}
 .aqc{{fill:none;stroke:#3d87ad;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}}
 .chan{{fill:none;stroke:#3d87ad;stroke-width:1.8;stroke-dasharray:5 3;stroke-linecap:round}}
 .green{{fill:#a7bb7f;stroke:#6f8a4a;stroke-width:1}} .pond{{fill:#8fbfd4;stroke:#3d87ad;stroke-width:1.2}}
 .bld{{fill:#9c7440;stroke:#3b2a1a;stroke-width:1}} .tmp{{fill:#f2e6c4;stroke:#3b2a1a;stroke-width:1.3}}
 .gold{{fill:#e9c870;stroke:#3b2a1a;stroke-width:1.3}}
 .lbl{{fill:#3b2a1a;text-anchor:middle}} .zone{{font-size:21px;letter-spacing:3px;font-variant:small-caps;paint-order:stroke;stroke:#f3e9cf;stroke-width:4px;stroke-linejoin:round}}
 .small{{font-size:13px;fill:#5a4630;font-style:italic;text-anchor:middle}}
 .halo{{paint-order:stroke;stroke:#f3e9cf;stroke-width:3.5px;stroke-linejoin:round}}
 .water{{font-size:20px;fill:#3f6679;font-style:italic;letter-spacing:6px;text-anchor:middle}}
 .num{{font-size:9.5px;font-weight:bold;fill:#fff;text-anchor:middle;font-family:Arial,sans-serif}}
 .key{{font-size:13px;fill:#3b2a1a}} .keyh{{font-size:16px;letter-spacing:2px;font-variant:small-caps;fill:#3b2a1a}}
</style>
<rect x="{X0}" width="{W}" height="{H}" fill="#a9c6d3"/><rect x="{X0}" width="{W}" height="{H}" fill="url(#waves)"/>
<path d="{poly(coast)}" fill="none" stroke="#c9dde5" stroke-width="18" opacity="0.7"/>
<path d="{poly(coast)}" fill="none" stroke="#e3eef2" stroke-width="7" opacity="0.8"/>
''')
for p in islets: A(f'<path d="{poly(p)}" fill="#dccfae" stroke="#3b2a1a" stroke-width="2"/>')
# docks under the island so bases hide
A(docks())
# breakwaters + lighthouse
A('<path d="M940,800 C965,790 985,760 990,700" fill="none" stroke="#6b5a48" stroke-width="6" stroke-linecap="round"/>')
A('<path d="M948,560 C968,570 982,585 988,605" fill="none" stroke="#6b5a48" stroke-width="6" stroke-linecap="round"/>')
A('<circle cx="990" cy="698" r="5" fill="#f2e6c4" stroke="#3b2a1a" stroke-width="1.5"/><circle cx="990" cy="698" r="2" fill="#d9752b"/>')
# shipyard slipways
for i in range(5):
    A(rot_rect(872+i*9,836,4,16,-8,"",'fill:#8b6a45;stroke:#3b2a1a;stroke-width:.6'))
# island base + port blocks
A(f'<g filter="url(#shadow)"><path d="{poly(coast)}" fill="#e4d4ae" stroke="#3b2a1a" stroke-width="2.6"/></g>')
A(f'<g clip-path="url(#cIsl)"><rect x="350" y="40" width="720" height="870" fill="url(#pPort)" opacity="0.95"/>')
# port streets: waterfront quay road + lanes to gates
A(f'<path d="{poly(coast)}" fill="none" stroke="#efe3c2" stroke-width="9"/>')
for p in [[(690,800),(688,830),(695,870)],[(560,762),(535,790),(515,805)],[(755,636),(790,660),(830,668)],[(800,740),(860,735),(905,700)],[(470,320),(440,330),(405,345)],[(465,180),(440,165)],[(470,600),(440,615),(415,610)],[(912,520),(940,520),(960,500)],[(786,760),(840,790),(900,800)]]:
    A(f'<path d="{line(p)}" class="street" style="stroke-width:3.5"/>')
A('</g>')
# Mayor
A(f'<path d="{poly(mayor)}" fill="#e8d9b2"/>')
A('<g clip-path="url(#cMay)"><rect x="440" y="130" width="250" height="700" fill="url(#pMayA)"/><rect x="690" y="130" width="300" height="700" fill="url(#pMayB)"/>')
# Jardines del Talud (green belt below Divino wall) & Bosque del Risco (NW cliffs)
A(f'<path d="{line(orange)}" fill="none" stroke="#a7bb7f" stroke-width="30"/>')
A(f'<path d="{line(coast[coast.index((500,140)):coast.index((650,110))+1])}" fill="none" stroke="#8fa86a" stroke-width="34"/>')
A(f'<path d="{line(orange)}" fill="none" stroke="#6f8a4a" stroke-width="30" stroke-dasharray="1.5 4" opacity=".6"/>')
A(f'<path d="{line(coast[coast.index((500,140)):coast.index((650,110))+1])}" fill="none" stroke="#5f7a42" stroke-width="34" stroke-dasharray="2 4" opacity=".6"/>')
A('</g>')
# Divino
A(f'<path d="{poly(divino)}" fill="#e3cf9c"/>')
A('<g clip-path="url(#cDiv)"><rect x="590" y="40" width="460" height="370" fill="url(#pDiv)"/></g>')
# cliffs hachure (Mayor NW + Divino north/east)
A(f'<path d="{line(coast[coast.index((525,152)):coast.index((990,320))+1])}" fill="none" stroke="#6b5232" stroke-width="8" stroke-dasharray="1.5 4.5" transform="translate(0,5)" opacity="0.75"/>')

# ---------- streets (Vías Mayores de Recan) ----------
blv=[[(497,484),(530,492),(575,492),(620,478),(662,470)],
     [(908,422),(870,438),(820,448),(760,458),(700,466)],
     [(680,480),(672,530),(650,560),(648,600)],
     [(660,648),(675,700),(684,760),(690,800)],
     [(662,476),(620,540),(590,620),(570,700),(560,760)],
     [(700,480),(745,540),(760,590),(756,634)],
     [(640,465),(585,420),(555,360),(545,320)],[(545,290),(545,250),(560,200)],
     [(820,448),(860,500),(870,560),(840,600)]]
for p in blv: A(f'<path d="{line(p)}" class="blvdE"/>')
for p in blv: A(f'<path d="{line(p)}" class="blvd"/>')
sec=[[(700,466),(740,430),(775,410),(790,396)],[(500,420),(540,400),(580,380),(612,330)],[(600,560),(540,580),(490,600)],[(760,590),(800,560),(860,540),(905,505)],
     [(520,700),(570,700),(620,690),(650,650)],[(690,520),(760,520),(820,500)],[(600,420),(650,400),(720,412)],[(700,740),(745,730),(785,730)]]
for p in sec: A(f'<path d="{line(p)}" class="street"/>')
# Divino ceremonial avenue (switchbacks) + stairs
cer=[(790,396),(792,372),(820,330),(835,300),(780,280),(765,250),(800,230),(845,205),(860,172)]
A(f'<path d="{line(cer)}" class="cer" style="stroke:#7a5c34;stroke-width:10"/><path d="{line(cer)}" class="cer"/>')
for p in [[(700,300),(760,290),(780,280)],[(880,190),(930,215),(960,250),(940,300),(920,340)],[(835,300),(880,290),(920,280)],[(650,240),(700,250),(765,250)],[(720,170),(760,195),(800,230)]]:
    A(f'<path d="{line(p)}" class="street" style="stroke:#f6ecd0"/>')
A('<path d="M560,345 L612,312" class="stairs"/><path d="M915,395 L925,365" class="stairs"/>')

# ---------- parks & lagoons ----------
A('<path d="M582,560 C590,540 625,538 645,552 C660,565 650,600 628,606 C600,612 575,590 582,560Z" class="green"/>')
A('<path d="M596,566 C605,553 628,555 636,566 C642,577 630,592 614,592 C600,592 590,580 596,566Z" class="pond"/>')
A(rot_rect(728,700,34,18,8,"green")); A(rot_rect(728,700,26,11,8,"",'fill:none;stroke:#f3e9cf;stroke-width:1'))
A('<path d="M815,500 C825,488 858,492 862,508 C864,525 840,535 822,528 C810,522 808,510 815,500Z" class="green"/>')
A('<circle cx="838" cy="512" r="5" class="pond"/>')
A('<rect x="545" y="650" width="46" height="34" rx="3" class="green" transform="rotate(-6 568 667)"/>')
for i in range(7): A(f'<circle cx="{552+i*5.5:.1f}" cy="{676-i*0.6:.1f}" r="2.1" class="pond"/>')
A(rot_rect(566,660,20,11,-6,"bld"))
for (x,y,a) in [(520,250,-6),(600,410,-6),(760,500,24),(880,470,24),(720,760,24),(540,560,-6),(620,740,-6),(820,630,24)]:
    A(rot_rect(x,y,13,10,a,'green'))
# Divino gardens
A('<path d="M640,258 C650,235 700,232 718,250 C735,268 722,300 690,305 C660,308 632,285 640,258Z" class="green"/>')
A('<path d="M655,262 C665,250 690,252 692,266 C692,280 672,284 660,278Z" class="pond"/><circle cx="705" cy="285" r="6" class="pond"/><circle cx="700" cy="258" r="3.5" class="pond"/>')
A(rot_rect(680,272,10,7,0,"tmp"))
A('<ellipse cx="880" cy="122" rx="108" ry="44" fill="#e9dcae" stroke="#8a6a2a" stroke-width="1.5" stroke-dasharray="4 3"/>')
A('<path d="M800,118 C810,95 850,92 860,108 C868,125 840,150 815,145 C800,140 795,130 800,118Z" class="green"/>')
A('<ellipse cx="828" cy="122" rx="14" ry="8" class="pond"/>')
A('<path d="M920,135 C935,150 965,150 975,135 C980,120 965,105 950,108 C930,112 915,122 920,135Z" class="green"/>')

# ---------- aqueducts ----------
A(aqueduct([(X0,597),(480,463)]))
A(aqueduct([(X1,388),(1065,388),(1005,325),(958,305)]))
for p in [[(515,463),(555,505),(600,560),(612,578)],[(612,592),(590,630),(570,660)],[(560,680),(520,700),(495,735)],[(515,463),(530,400),(545,320)],
          [(958,305),(930,240),(900,160)],[(958,305),(880,270),(800,260),(720,268)],[(900,330),(840,380),(780,420),(700,462)],[(690,480),(680,560),(660,620)],[(700,640),(745,660),(790,690),(830,705)]]:
    A(channel(p))
for (x,y) in [(515,463),(958,305)]: A(f'<circle cx="{x}" cy="{y}" r="6" fill="#cfe3ec" stroke="#3b2a1a" stroke-width="1.5"/><circle cx="{x}" cy="{y}" r="2.5" fill="#3d87ad"/>')

# ---------- Mayor landmarks ----------
A('<ellipse cx="655" cy="625" rx="17" ry="13.5" fill="#d8c08a" stroke="#3b2a1a" stroke-width="1.6"/><ellipse cx="655" cy="625" rx="9" ry="6" fill="#efe2bf" stroke="#3b2a1a" stroke-width="1"/>')
A('<rect x="662" y="458" width="38" height="22" fill="#f3e9cf" stroke="#3b2a1a" stroke-width="1.2"/><rect x="665" y="461" width="32" height="16" fill="none" stroke="#9c7440" stroke-dasharray="1.5 1.5"/>')
A('<rect x="666" y="443" width="32" height="10" class="bld"/>')
A('<path d="M535,500 C545,492 572,494 578,503 C582,515 568,526 548,524 C536,522 530,510 535,500Z" fill="#f0e3c2" stroke="#3b2a1a" stroke-width="1"/>')
for i in range(14): A(f'<rect x="{539+(i%7)*5.5}" y="{502+(i//7)*8}" width="3.5" height="3.5" fill="#b4553a"/>')
A(rot_rect(608,490,6,6,0,"bld")); A(rot_rect(545,305,40,28,-6,"",'fill:#f0e3c2;stroke:#3b2a1a;stroke-width:1.2'))
for (dx,dy) in [(-12,-6),(0,-6),(12,-6),(-12,6),(0,6),(12,6)]: A(rot_rect(545+dx,305+dy,8,7,-6,"bld"))
A(rot_rect(585,238,22,13,-10,"bld")); A(rot_rect(715,652,18,12,8,"bld"))
# ---------- Port landmarks ----------
A(rot_rect(815,742,22,12,-30,"bld")); A(rot_rect(862,768,14,9,-20,"bld")); A(rot_rect(946,478,12,16,0,"bld"))
A(rot_rect(430,565,26,18,10,"",'fill:#e9dcb8;stroke:#3b2a1a;stroke-width:1')); A(rot_rect(490,738,14,10,40,"bld"))
A(rot_rect(440,300,10,8,0,"bld")); A(rot_rect(648,852,7,6,0,"bld")); A(rot_rect(735,842,9,7,0,"bld"))
# ---------- Divino landmarks ----------
A(rot_rect(880,122,46,26,0,"gold")); A(rot_rect(880,122,30,12,0,"",'fill:#f6ecd0;stroke:#3b2a1a;stroke-width:.8'))
A(rot_rect(800,212,26,16,-20,"gold")); A(rot_rect(800,212,16,7,-20,"",'fill:#fff6da;stroke:#3b2a1a;stroke-width:.6'))
A('<g transform="translate(905,345)"><rect x="-10" y="-10" width="20" height="20" class="tmp"/>'+"".join(f'<circle cx="{a}" cy="{b}" r="3.2" class="tmp"/>' for a in (-10,10) for b in (-10,10))+'</g>')
A(rot_rect(850,325,22,12,15,"tmp")); A('<path d="M842,325 a4,4 0 0 1 8,0 M850,325 a4,4 0 0 1 8,0" transform="rotate(15 850 325)" fill="none" stroke="#3b2a1a"/>')
A('<circle cx="995" cy="195" r="10" class="tmp"/><circle cx="995" cy="195" r="5" fill="#5e6fa8" stroke="#3b2a1a"/>')
A(rot_rect(735,345,18,12,-10,"tmp")); A('<circle cx="735" cy="345" r="3" fill="#f6d36b"/>')
A(rot_rect(705,150,18,12,10,"tmp")); A('<path d="M772,372 h36 v-14 h-36z" fill="#f2e6c4" stroke="#3b2a1a"/><path d="M776,368 h28" stroke="#9c7440" stroke-dasharray="1.5 2"/>')
A('<path d="M890,256 a15,15 0 0 1 30,0 z" class="tmp"/><path d="M896,256 a9,9 0 0 1 18,0" fill="none" stroke="#3b2a1a" stroke-width=".8"/>')
A(rot_rect(640,207,14,10,-25,"",'fill:#8d8a85;stroke:#3b2a1a;stroke-width:1;stroke-dasharray:2 1.5'))

# ---------- walls ----------
for path,dark,light in [(line(blue),"#2a3f8f","#6f86d6"),(line(orange),"#a0620e","#f0b04a")]:
    A(f'<path d="{path}" fill="none" stroke="{dark}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><path d="{path}" fill="none" stroke="{light}" stroke-width="2.2" stroke-dasharray="6 6"/>')
def gate(x,y,ang,c="#3b2a1a",f="#c9a24a",w=16,h=10):
    return f'<g transform="translate({x},{y}) rotate({ang})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="2" fill="{c}"/><rect x="{-w/2+3}" y="{-h/2+2.5}" width="{w-6}" height="{h-5}" fill="{f}"/></g>'
for (x,y,a) in [(690,804,0),(560,762,45),(756,634,-40),(470,322,80),(470,600,70),(912,520,-60)]: A(gate(x,y,a,w=13,h=8))
for (x,y,a) in [(790,394,0),(612,318,70),(922,364,-30)]: A(gate(x,y,a,"#6b3e08","#f0b04a",13,8))
# ---------- bridges (on top: pass over port) ----------
A(bridge(X0,617,500,482,24)); A(bridge(X1,420,905,420,24))
# ramps down to port
A('<path d="M455,500 C445,520 440,540 432,556" fill="none" stroke="#4a3b2a" stroke-width="9"/><path d="M455,500 C445,520 440,540 432,556" fill="none" stroke="#d9cdb3" stroke-width="5"/>')
A('<path d="M935,432 C942,445 946,458 946,468" fill="none" stroke="#4a3b2a" stroke-width="9"/><path d="M935,432 C942,445 946,458 946,468" fill="none" stroke="#d9cdb3" stroke-width="5"/>')
for (x,y,a) in [(493,483,-8.5),(911,420,0)]: A(gate(x,y,a+90,w=30,h=16))

# ---------- markers ----------
cols={"P":"#3e6f8a","M":"#2a3f8f","D":"#a0620e"}
for grp,lst in (("P",P),("M",M),("D",D)):
    for n,name,x,y in lst:
        if x==0: continue
        A(f'<circle cx="{x}" cy="{y-13}" r="7.5" fill="{cols[grp]}" stroke="#fff" stroke-width="1.4"/><text class="num" x="{x}" y="{y-9.6}">{n}</text>')
# labels on map
A('<text class="lbl zone" x="790" y="575" style="font-size:24px">Ciudad Mayor</text><text class="small halo" x="790" y="592">40–85 m</text>')
A('<text class="lbl zone" x="872" y="276" style="font-size:18px">Distrito Divino</text><text class="small halo" x="872" y="290">105–145 m</text>')
A('<text class="lbl zone" x="880" y="182" style="font-size:14px">Palacio Imperial</text>')
A('<text class="lbl zone" x="700" y="918" style="font-size:18px">Ciudad Portuaria</text><text class="small halo" x="700" y="934">3–25 m</text><text class="small halo" x="428" y="420" transform="rotate(-84 428 420)" style="font-size:11px">Ciudad Portuaria</text>')
A('<text class="small halo" x="610" y="436" transform="rotate(-25 610 436)" style="font-size:11px">Vía Mayor de Poniente</text>')
A('<text class="small halo" x="840" y="434" transform="rotate(-14 840 434)" style="font-size:11px">Vía Mayor de Levante</text>')
A('<text class="small halo" x="878" y="672" style="font-size:12px">Puerto mayor</text>')
A('<text class="small" x="200" y="508" transform="rotate(-8.5 200 508)" style="font-size:17px;font-style:normal;letter-spacing:2px;fill:#3b2a1a">Puente Oeste</text>')
A('<text class="small" x="150" y="618" transform="rotate(-8.5 150 618)" style="font-size:12px">Acueducto Occidental</text>')
A('<text class="small" x="1220" y="455" style="font-size:17px;font-style:normal;letter-spacing:2px;fill:#3b2a1a">Puente Este</text>')
A('<text class="small" x="1220" y="378" style="font-size:12px">Acueducto Oriental (alto)</text>')
A('<text class="small" x="-200" y="660" transform="rotate(-8.5 -200 660)" style="font-size:12px">← a la península occidental</text>')
A('<text class="small" x="1640" y="455" style="font-size:12px">a la península oriental →</text>')
A('<text class="small" x="1010" y="40" style="font-size:12px">Riscos · sin acceso desde el lago</text>')
for (x,y) in [(200,330),(1200,250),(1200,880),(-120,860)]: A(f'<text class="water" x="{x}" y="{y}">LAGO ELARIS</text>')
# compass & scale
A('''<g transform="translate(1080,820)"><circle r="40" fill="#efe4c8" stroke="#3b2a1a" stroke-width="1.5" opacity="0.9"/>
 <polygon points="0,-34 7,0 0,34 -7,0" fill="#3b2a1a"/><polygon points="-34,0 0,-6 34,0 0,6" fill="#8a7458"/><polygon points="0,-34 7,0 -7,0" fill="#b23a2a"/>
 <text class="lbl" y="-45" style="font-size:15px;font-weight:bold">N</text></g>''')
A('<g transform="translate(1160,900)">'+''.join(f'<rect x="{i*75}" y="0" width="75" height="8" fill="{"#3b2a1a" if i%2==0 else "#efe4c8"}" stroke="#3b2a1a"/>' for i in range(3))
  +''.join(f'<text class="small" x="{i*75}" y="-5" style="font-style:normal">{i}{" km" if i==3 else ""}</text>' for i in range(4))+'<text class="small" x="112" y="26" style="font-size:11px">1 km ≈ 75 px · isla ≈ 11 × 9 km</text></g>')

# ---------- keys ----------
def keypanel(x,y,w,title,items,col,extra=""):
    h=34+len(items)*19+(10 if extra else 0)
    s=f'<g transform="translate({x},{y})"><rect width="{w}" height="{h}" rx="6" fill="#efe4c8" stroke="#3b2a1a" opacity="0.95"/>'
    s+=f'<text class="keyh" x="14" y="23">{title}</text>'
    for i,(n,name,_,_) in enumerate(items):
        yy=44+i*19
        s+=f'<circle cx="24" cy="{yy-4}" r="7.5" fill="{col}"/><text class="num" x="24" y="{yy-0.6}">{n}</text><text class="key" x="40" y="{yy}">{name}</text>'
    return s+'</g>', h
s,h=keypanel(-385,250,350,"Ciudad Portuaria",P,cols["P"]); A(s)
s2,h2=keypanel(1395,20,370,"Ciudad Mayor",M,cols["M"]); A(s2)
s3,h3=keypanel(1395,40+h2,370,"Distrito Divino",D,cols["D"]); A(s3)
# general legend
A(f'''<g transform="translate(-385,20)" class="key"><rect width="350" height="215" rx="6" fill="#efe4c8" stroke="#3b2a1a" opacity="0.95"/>
<text x="175" y="30" text-anchor="middle" style="font-size:24px;letter-spacing:4px;font-variant:small-caps">Vaelion</text>
<text x="175" y="48" text-anchor="middle" style="font-size:11px;font-style:italic">Capital del Imperio Vaeldoriano · año 1496</text>
<line x1="14" y1="70" x2="42" y2="70" stroke="#2a3f8f" stroke-width="6"/><text x="52" y="74">Muralla de la Ciudad Mayor</text>
<line x1="14" y1="90" x2="42" y2="90" stroke="#a0620e" stroke-width="6"/><text x="52" y="94">Muralla del Distrito Divino</text>
<rect x="18" y="104" width="20" height="10" rx="2" fill="#3b2a1a"/><text x="52" y="113">Puerta</text>
<line x1="14" y1="130" x2="42" y2="130" stroke="#4a3b2a" stroke-width="12"/><line x1="14" y1="130" x2="42" y2="130" stroke="#d9cdb3" stroke-width="8"/><text x="52" y="134">Puente fortificado (no a escala)</text>
<line x1="14" y1="150" x2="42" y2="150" class="aqb"/><line x1="14" y1="150" x2="42" y2="150" class="aqa"/><line x1="14" y1="150" x2="42" y2="150" class="aqc"/><text x="52" y="154">Acueducto · <tspan style="fill:#3d87ad">- - -</tspan> canal</text>
<line x1="14" y1="170" x2="42" y2="170" class="blvdE"/><line x1="14" y1="170" x2="42" y2="170" class="blvd"/><text x="52" y="174">Vías Mayores de Recan (bulevares)</text>
<rect x="14" y="182" width="13" height="11" class="green"/><rect x="29" y="182" width="13" height="11" class="pond"/><text x="52" y="192">Parques · lagunas y estanques</text>
<line x1="14" y1="205" x2="42" y2="205" stroke="#5b4330" stroke-width="2.6" stroke-dasharray="2.6 3"/><text x="52" y="209">Muelles</text></g>''')
A('</svg>')
open("mapa-vaelion.svg","w").write("\n".join(out))
