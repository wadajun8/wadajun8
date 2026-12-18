import math, random, os
W,H=800,180
OUT=os.path.dirname(os.path.abspath(__file__)); os.makedirs(OUT,exist_ok=True)
MODES={"light":dict(bg="#ffffff",fg="#1f2328",sub="#59636e",dim="#d0d7de",acc="#0F6E56"),
       "dark":dict(bg="#0d1117",fg="#e6edf3",sub="#9198a1",dim="#30363d",acc="#5DCAA5")}
FONT="font-family=\"'Segoe UI','Hiragino Sans','Noto Sans JP','Yu Gothic',sans-serif\""
def text(c,x,anchor="start"):
    return (f'<text x="{x}" y="88" {FONT} font-size="30" font-weight="500" fill="{c["fg"]}" text-anchor="{anchor}">Autonomous Mobile Robots</text>'
            f'<text x="{x}" y="120" {FONT} font-size="16" fill="{c["sub"]}" text-anchor="{anchor}">自律移動ロボットの研究</text>')
def wrap(c,body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" rx="12" fill="{c["bg"]}"/>{body}</svg>'
def scan(c):
    random.seed(1); rx,ry=110,95; s=""
    # room walls: rectangle 20..300 x 20..160 with doorway
    for i in range(0,360,3):
        a=math.radians(i); dx,dy=math.cos(a),math.sin(a)
        ts=[]
        for wall in [(20,None),(300,None)]:
            if dx: t=(wall[0]-rx)/dx; ts.append(t) if t>0 else None
        for wall in [20,160]:
            if dy: t=(wall-ry)/dy; ts.append(t) if t>0 else None
        t=min(ts)
        px,py=rx+dx*t+random.uniform(-1.5,1.5),ry+dy*t+random.uniform(-1.5,1.5)
        if 200<px<250 and py<25: continue
        if i%9==0: s+=f'<line x1="{rx}" y1="{ry}" x2="{px:.1f}" y2="{py:.1f}" stroke="{c["acc"]}" stroke-width="0.5" opacity="0.25"/>'
        s+=f'<circle cx="{px:.1f}" cy="{py:.1f}" r="1.6" fill="{c["acc"]}"/>'
    s+=f'<circle cx="{rx}" cy="{ry}" r="6" fill="{c["fg"]}"/>'
    return wrap(c,s+text(c,350))
def grid(c):
    random.seed(3); s=""; cs=12
    walls=set()
    for x in range(0,26): walls.add((x,1)); walls.add((x,13))
    for y in range(1,14): walls.add((0,y)); walls.add((25,y))
    for y in range(1,14): walls.add((9,y))
    for x in range(14,26): walls.add((x,7))
    for (x,y) in walls:
        if (x,y) in [(9,4),(9,5),(9,6),(19,7),(20,7),(21,7)]: continue
        s+=f'<rect x="{480+x*cs}" y="{y*cs}" width="{cs-2}" height="{cs-2}" rx="1.5" fill="{c["fg"]}" opacity="0.85"/>'
    for x in range(1,25):
        for y in range(2,13):
            if (x,y) not in walls and random.random()<0.5:
                s+=f'<rect x="{480+x*cs+4}" y="{y*cs+4}" width="2" height="2" fill="{c["dim"]}"/>'
    pts=[(3,11),(3,5),(12,5),(12,10),(20,10),(20,4),(23,4)]
    d="M"+" L".join(f"{480+x*cs+5},{y*cs+5}" for x,y in pts)
    s+=f'<path d="{d}" fill="none" stroke="{c["acc"]}" stroke-width="2.5" stroke-dasharray="5 5" stroke-linecap="round"/>'
    x,y=pts[-1]; s+=f'<circle cx="{480+x*cs+5}" cy="{y*cs+5}" r="6" fill="{c["acc"]}"/>'
    return wrap(c,text(c,40)+s)
def minimal(c):
    s=text(c,400,"middle")
    pts=[(150,150),(250,146),(330,152),(400,148),(470,152),(550,146),(650,150)]
    d="M"+" L".join(f"{x},{y}" for x,y in pts)
    s+=f'<path d="{d}" fill="none" stroke="{c["dim"]}" stroke-width="1.5"/>'
    for x,y in pts[:-1]: s+=f'<circle cx="{x}" cy="{y}" r="2.5" fill="{c["sub"]}"/>'
    s+=f'<circle cx="650" cy="150" r="5" fill="{c["acc"]}"/>'
    return wrap(c,s)
for m,c in MODES.items():
    open(f"{OUT}/banner-{m}.svg","w",encoding="utf-8").write(grid(c))
