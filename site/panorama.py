"""Original low-resolution illustration for the daylight edition."""
from math import sin, cos, pi, sqrt
from random import Random
from struct import pack
from zlib import crc32, compress

rng = Random(673)
rand = rng.randint
choose = rng.choice
W,H = 900,256
scene = [[None]*W for _ in range(H)]

def mix(a,b,x):
    return bytes(round(i*(1-x)+j*x) for i,j in zip(bytes.fromhex(a),bytes.fromhex(b))).hex()

def rect(x,y,w,h,c):
    x,y=int(x),int(y)
    a=max(0,x)
    b=min(W,x+int(w))
    if a>=b: return
    for j in range(max(y,0),min(H,y+int(h))):
        scene[j][a:b]=[c]*(b-a)

def line(x,y,u,v,c,t=1):
    n=max(1,int(max(abs(u-x),abs(v-y))))
    for i in range(n+1):
        rect(x+(u-x)*i/n,y+(v-y)*i/n,t,t,c)

def disk(x,y,r,c):
    for j in range(-r,r+1):
        w=int(sqrt(r*r-j*j))
        rect(x-w,y+j,2*w+1,1,c)

# Broad open sky for the title
for y in range(H):
    rect(0,y,W,1,mix('b5e5ff','fff6cd',min(1,y/184)))
for x,y,s in [(5,55,14),(78,69,11),(151,64,5),(248,120,7),(391,139,5),(665,92,7),(796,47,14),(852,69,9),(738,31,5),(47,27,5),(99,111,12),(540,124,7)]:
    blobs=[(x+i*s,y,rand(6,11)*s//10) for i in range(8)]
    blobs += [(x+3*s,y-s,2*s),(x+5*s,y-s,s),(x+s,y-s//2,s)]
    for off,c in [(4,'a4d5ef'),(2,'d9f0f3'),(0,'fffff1')]:
        for u,v,r in blobs: disk(u,v+off,r,c)
    rect(x-2*s,y+1,s*11,2,'fffff1')
    rect(x-3*s,y+6,s*3,1,'fffef4')

for x,y in [(171,77),(180,70),(194,79),(601,121),(616,115),(628,122),(215,96)]:
    line(x-4,y,x,y+2,'3c6484')
    line(x,y+2,x+4,y-2,'3c6484')

# Broken ridges, sunlit western faces and snowfields
for k,peaks in enumerate([
    [(-12,60),(37,94),(76,100),(154,118),(233,109),(311,144),(375,152),(469,154),(547,138),(651,100),(728,123),(800,97),(860,87),(912,66)],
    [(-5,99),(72,123),(121,108),(226,147),(272,130),(333,157),(435,173),(524,164),(594,133),(644,124),(732,145),(789,114),(849,129),(905,101)],
    [(17,125),(96,139),(192,133),(317,161),(402,178),(496,173),(593,160),(682,140),(743,148),(832,130),(890,126)]]):
    for x in range(W):
        top,c=min((h+abs(x-c)*(.64+.17*sin(c)) ,c) for c,h in peaks)
        top=int(top+sin(x*.18)*2+sin(x*.5)+rand(-1,1))
        for y in range(top,205):
            light=x<c+sin(y*.35)*3+sin(y*.91)*1.5-(y-top)*.22
            color=[('99c6e5','7096cc'),('6aafcd','517eb0'),('408ea0','386b96')][k][not light]
            if k<2 and y<120+15*k+sin(.48*x)*3+sin(x*.14)*5+sin(x)*2:
                color=('fffff0' if light else 'cce4f7')
            elif sin(x*.66+y*.48)+sin(x*.54+y*.42)>1.3:
                color=[('bdd8ea','82add5'),('7ebcd5','6090b9'),('559ba3','367696')][k][not light]
            scene[y][x]=color

for x in range(W):
    a=abs(x-450)/450
    y=int(183-36*a+sin(x*.063)*5+sin(x*.025)*6)
    rect(x,y-rand(1,7),1,100,'287b7d')
    rect(x,y,1,100,'4f9c78')
    y=int(187-24*a+sin(x*.038)*5)
    rect(x,y,1,100,'98c45f')
    rect(x,y+4,1,100,'77b65c')
    rect(x,int(207-19*a+sin(x*.03)*5),1,100,'b3d759')
for i in range(3200):
    x,y=rand(0,899),rand(184,255)
    rect(x,y,rand(1,8),1,choose(['83be50','e6e575','acce4d','61a354']))

# Keep the entire channel inside the arch, then widen past the footings.
channel = {}
bridge = 457
span = 30
for y in range(181,H):
    s=y-181
    mid=455+sin(.125*s)*s*.73
    r=int(6+s*.67+sin(.21*s)*5)
    original_radius = r
    bend = min(1, max(0, (201-y)/14, (y-225)/17))
    mid = bridge + (mid-bridge)*bend
    r = round(min(r,17) + max(0,r-17)*bend)
    rect(mid-r-4,y,2*r+8,1,'418668')
    rect(mid-r-2,y,2*r+4,1,'ffe59b')
    rect(mid-r,y,2*r,1,'228fc1')
    rect(mid-r+3,y,2*r-5,1,'43bddc')
    channel[y] = (mid, r)
    # Keep the scenery RNG sequence independent of the animation.
    for _ in range(4):
        rand(-original_radius, original_radius)
        rand(1, 9)
        choose(['9ff3ef','77deec'])

def fir(x,y,h):
    rect(x-1,y-h,3,h,'293749')
    for j in range(1,h-2):
        r=int(j*.28*(.66+(j%max(2,h//4))/h*2))
        rect(x-r,y-h+j,2*r+1,1,'123f50')
        rect(x-r,y-h+j,r+1,1,'14655b')
        rect(x-r,y-h+j,r//2+1,1,'319257' if j%5 else '8cb547')
for i in range(490):
    x=rand(0,899)
    if abs(x-450)>80:
        fir(x,rand(181,195),rand(6,24))

# A grassy escarpment
for x in range(W):
    if 241<x<620: continue
    a=abs(x-731) if x>600 else abs(x-128)
    y=int((158 if x>600 else 173)+max(0,a-58)*.62+sin(x*.12)*2)
    bottom=228+int(5*sin(x*.05))
    rect(x,y,1,bottom-y,'364567')
    for j in range(y,bottom):
        z=sin(x*.3+j*.08)+.6*sin(x*.87+j*.044)+.3*sin(x*2)+.18*sin(j)
        scene[j][x]=['303d60','505581','817897','b49a98','e1b695'][max(0,min(4,int(2+z*1.35)))]
    rect(x,y-2,1,rand(9,16),'296452')
    rect(x,y-4,1,rand(7,11),'62a443')
    rect(x,y-6,1,5,'b6d84e')
    if rand(0,5)==0: rect(x,y-6,5,1,'f5ee84')

# Arched stone bridge
for x in range(-span,span+1):
    y=203+x*x//94
    rect(bridge+x,y,1,6+x*x//80,'594760')
    rect(bridge+x,y,1,3,'d79a72')
    rect(bridge+x,y,1,1,'ffe9aa')
    if x%6==0:rect(bridge+x,y-2,2,3,'a66c64')
for x in range(247,638):
    distance = abs(x-bridge)-span
    if distance>0:
        y=212+int(6*sin((x-bridge-span)*.06)*min(1,distance/14))
        rect(x,y,1,4,'de9e5e')
        rect(x,y,1,3,'ffdc85')

def tower(x,y,h,r,roof=True):
    top=y-h
    rect(x-r-1,top,r*2+3,h,'313252')
    rect(x-r,top,2*r,h-1,'a98c99')
    rect(x-r,top,r+3,h-2,'ffdf9a')
    rect(x-r,top,2,h-2,'fff2be')
    for _ in range(h//2):
        rect(x+rand(-r,r-2),top+rand(1,h-2),2,1,'d4a47f')
    for j in range(top+7,y-4,12):
        rect(x-3,j,2,5,'443155')
        rect(x+4,j,2,4,'513552')
        rect(x-r,j+6,r+2,1,'e8ac72')
    rect(x-r-2,top-5,2*r+5,9,'464065')
    rect(x-r-2,top-4,2*r+4,6,'c78b75')
    rect(x-r-2,top-4,r+4,5,'ffe6ae')
    if roof:
        for i in range(3*r+6):
            w=int(i*.26+(i/(3*r+6))**4*r*.45)
            rect(x-w,top-3*r-10+i,2*w+1,1,'263064')
            rect(x-w+1,top-3*r-10+i,w+1,1,'305cc0' if i%5 else '4278ce')
            rect(x-w+1,top-3*r-10+i,w//3,1,'69cde9')
        rect(x,top-3*r-15,1,6,'493b58')
        disk(x,top-3*r-15,1,'fad550')
    else:
        for i in range(x-r-2,x+r+1,5): rect(i,top-8,3,5,'ffe4a1')

tower(706,147,51,8)
tower(750,148,55,7)
tower(729,147,70,10)
rect(683,122,93,30,'59446b')
for x in range(684,779,6):rect(x,118,4,8,'ffdea1')
tower(689,149,32,8)
tower(774,152,34,8)
rect(680,134,96,19,'ae7463')
rect(680,135,96,11,'e8b47d')
for x in range(681,776,5):rect(x,131,3,6,'ffdf9e')
tower(672,155,25,7,False)
tower(788,155,22,6,False)
tower(711,154,31,7,False)
tower(746,154,31,7,False)
disk(728,145,9,'684359')
disk(728,145,6,'241f45')
rect(722,145,13,9,'241f45')
rect(717,153,23,2,'f7c771')

def cottage(x,y,s):
    rect(x-s,y-s,2*s,s,'f7c888')
    rect(x+2,y-s,s-1,s,'a95b48')
    rect(x-2,y-6,3,6,'4e3154')
    rect(x+s//2,y-2*s,2,s,'925052')
    for j in range(s+2):
        rect(x-j,y-2*s-1+j,2*j+1,1,'9e2c36')
        rect(x-j,y-2*s-1+j,j+3,1,'f1542c' if j%3 else 'ff8031')

for x,y,s in [(99,168,10),(172,166,9),(190,170,7),(290,198,7),(323,193,6),(561,196,7),(594,193,5),(628,192,6)]: cottage(x,y,s)
# Windmill on the western bank
for j in range(39):
    d=7+j//7
    rect(135-d,129+j,2*d,1,'b57253')
    rect(135-d,129+j,d+3,1,'ffe0a2')
for j in range(15):
    rect(135-j,115+j,2*j,1,'af3634')
    rect(135-j,115+j,j,1,'f26026')
rect(131,156,6,12,'55304a')
rect(136,144,3,5,'503051')
for _ in range(200):
    x=rand(0,899)
    if x<80 or x>810 or 230<x<260 or 620<x<645:
        fir(x,rand(194,229),rand(13,50))
for x in range(W):
    y=int(252-abs(x-450)*.067+6*sin(x*.033))
    if abs(x-450)>116:
        rect(x,y,1,70,'559042')
        rect(x,y,1,4,'a9cf46')
for x in range(-10,920,13):
    if abs(x-450)>260 or (abs(x-450)>156 and rand(0,1)):
        fir(x,rand(237,254),rand(36,88) if x<82 or x>812 else rand(12,40))
for x in [9,40,65,834,859,889]:
    fir(x,254,rand(36,70))
for i in range(500):
    x,y=rand(0,899),rand(231,255)
    if abs(x-450)>131:
        rect(x,y,1,4,'2d7237')
        rect(x,y,2,2,choose(['ffea48','ff8542','fff5cf','ffa935']))

def block(name,data):
    return pack('>I',len(data))+name+data+pack('>I',crc32(name+data))

FRAMES = 12
FPS = 4
background = scene

def sails(phase):
    # The four identical blades repeat after a quarter turn.
    for i in range(4):
        a=pi*.31+(i+phase)*pi/2
        for j in range(1,33):
            x,y=134+cos(a)*j,132+sin(a)*j
            if j>8:
                line(x,y,x-sin(a)*7,y+cos(a)*7,'ffefba' if j%5 else 'cd8555',2)
            rect(x,y,2,2,'703d3c')
    disk(135,133,4,'803e36')
    disk(135,133,2,'ffae3e')


def flag(x, y, size, phase):
    rect(x,y,1,size+5,'423755')
    for i in range(size*2):
        wave = sin(.30*i - 4*pi*phase)
        top = y + round(wave * (2.1*i/(size*2)))
        rect(x+1+i,top,1,size-i*.26,'c32432')
        rect(x+1+i,top,1,2,'ff6742')


def current(frame):
    # Advect short reflections along the bends. The repeating pattern
    # moves one scanline per frame and never paints over the bridge.
    ripples = Random(87)
    for row in range(FRAMES):
        for lane in range(3):
            u = (lane + ripples.random()) / 3
            length = ripples.randint(3,8)
            color = ripples.choice(['91e7e8','70d6e5','6fd8e9'])
            for y in range(181+(row+frame)%FRAMES,H,FRAMES):
                mid,r = channel[y]
                start = round(mid-r+u*(2*r-length))
                for x in range(start,start+length):
                    if background[y][x] == '43bddc':
                        scene[y][x] = color


def render(frame):
    global scene
    scene = [row.copy() for row in background]
    phase = frame/FRAMES
    sails(phase)
    flag(729,21,13,phase)
    flag(689,68,10,phase+.1)
    current(frame)
    return [bytes.fromhex(''.join(row)) for row in scene]


def png(animated=False):
    """Encode a still or looping APNG. Transparent pixels retain the prior frame."""
    chunks = [b'\x89PNG\r\n\x1a\n',block(b'IHDR',pack('>IIBBBBB',W,H,8,2,0,0,0))]
    if animated:
        chunks.append(block(b'acTL',pack('>II',FRAMES,0)))
    # RGB with a transparent color key unused in the palette.
    chunks.append(block(b'tRNS',pack('>HHH',0,0,0)))
    sequence = 0
    for frame in range(FRAMES if animated else 1):
        rows = render(frame)
        if animated:
            control = pack('>IIIIIHHBB',sequence,W,H,0,0,1,FPS,0,int(frame>0))
            chunks.append(block(b'fcTL',control))
            sequence += 1
        if frame == 0:
            raw = b''.join(b'\0'+row for row in rows)
            chunks.append(block(b'IDAT',compress(raw,9)))
        else:
            delta = bytearray((W*3+1)*H)
            for y,(old,new) in enumerate(zip(previous,rows)):
                if old == new:
                    continue
                start = y*(W*3+1)+1
                for x in range(0,len(new),3):
                    if old[x:x+3] != new[x:x+3]:
                        delta[start+x:start+x+3] = new[x:x+3]
            chunks.append(block(b'fdAT',pack('>I',sequence)+compress(delta,6)))
            sequence += 1
        previous = rows
    return b''.join(chunks)+block(b'IEND',b'')
