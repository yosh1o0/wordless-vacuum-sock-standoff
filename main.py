import os, zlib, struct, math
W=H=1024
px=bytearray(W*H*3)
def setp(x,y,c):
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3; px[i:i+3]=bytes(c)
def blend(x,y,c,a):
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3
        for k in range(3): px[i+k]=int(px[i+k]*(1-a)+c[k]*a)
def rect(x0,y0,x1,y1,c):
    for y in range(max(0,y0),min(H,y1)):
        for x in range(max(0,x0),min(W,x1)): setp(x,y,c)
def ellipse(cx,cy,rx,ry,c,a=1.0):
    for y in range(int(cy-ry),int(cy+ry)+1):
        for x in range(int(cx-rx),int(cx+rx)+1):
            if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1:
                if a>=1: setp(x,y,c)
                else: blend(x,y,c,a)
def circle(cx,cy,r,c,a=1.0): ellipse(cx,cy,r,r,c,a)
def poly(pts,c,a=1.0):
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    for y in range(max(0,int(min(ys))),min(H,int(max(ys))+1)):
        nodes=[]
        for i in range(len(pts)):
            x1,y1=pts[i]; x2,y2=pts[(i+1)%len(pts)]
            if (y1<=y<y2) or (y2<=y<y1): nodes.append(x1+(y-y1)*(x2-x1)/(y2-y1))
        nodes.sort()
        for i in range(0,len(nodes)-1,2):
            for x in range(max(0,int(nodes[i])),min(W,int(nodes[i+1])+1)):
                if a>=1: setp(x,y,c)
                else: blend(x,y,c,a)
def line(x1,y1,x2,y2,w,c,a=1.0):
    n=max(abs(x2-x1),abs(y2-y1),1)
    for i in range(int(n)+1):
        t=i/n; circle(x1+(x2-x1)*t,y1+(y2-y1)*t,w/2,c,a)
def arc(cx,cy,r,a0,a1,w,c):
    steps=80
    prev=None
    for i in range(steps+1):
        t=a0+(a1-a0)*i/steps; p=(cx+r*math.cos(t),cy+r*math.sin(t))
        if prev: line(prev[0],prev[1],p[0],p[1],w,c)
        prev=p

# room: warm wall gradient, floor, skirting
for y in range(H):
    if y<620:
        t=y/620; c=(int(246-28*t),int(214-34*t),int(164-30*t))
    else:
        t=(y-620)/404; c=(int(166-42*t),int(108-30*t),int(66-18*t))
    rect(0,y,W,y+1,c)
# floor boards
for i in range(7): line(0,650+i*58,W,630+i*58,4,(126,78,46),0.55)
for x in range(-200,1200,210): line(x,1024,x+260,620,4,(126,78,46),0.35)
rect(0,600,W,626,(255,238,205))
# window with high-noon sun, left
rect(74,74,384,470,(112,72,44)); rect(94,94,364,450,(174,220,232))
circle(286,168,52,(255,214,92)); circle(286,168,70,(255,226,130),0.35)
poly([(94,450),(190,330),(286,450)],(128,170,150)); poly([(220,450),(330,318),(364,450)],(105,154,132))
rect(220,94,238,450,(112,72,44)); rect(94,262,364,280,(112,72,44))
# sunbeam across rug
poly([(150,450),(364,450),(860,850),(430,900)],(255,230,150),0.28)
# picture frame (abstract cactus, no text)
rect(690,92,940,330,(96,60,38)); rect(712,114,918,308,(250,232,190))
ellipse(815,292,92,18,(222,178,112))
rect(798,176,832,292,(62,138,92)); ellipse(815,176,17,24,(62,138,92))
rect(752,214,776,268,(62,138,92)); rect(752,252,800,268,(62,138,92))
rect(856,198,880,258,(62,138,92)); rect(830,242,880,258,(62,138,92))
circle(815,150,13,(232,92,92))
# sofa hint right background
rect(650,430,1024,610,(94,124,150)); rect(650,430,1024,492,(112,144,170))
rect(676,500,820,600,(82,110,136)); rect(840,500,990,600,(82,110,136))
ellipse(735,545,52,34,(238,196,96)); ellipse(915,545,52,34,(210,105,92))
# big rug, western pattern
ellipse(512,800,492,205,(154,52,48))
ellipse(512,800,458,182,(196,82,62))
ellipse(512,800,410,156,(238,196,132))
ellipse(512,800,356,130,(176,66,58))
for k in range(24):
    a=k*math.pi/12; x=512+430*math.cos(a); y=800+168*math.sin(a)
    poly([(x,y-13),(x+13,y),(x,y+13),(x-13,y)],(255,226,160))
# long duel shadows toward each other
ellipse(360,858,250,34,(70,35,28),0.35)
ellipse(720,858,190,28,(70,35,28),0.35)

# ---- robot vacuum, left, gunslinger ----
# dust / motion puffs behind
for cx,cy,r in [(105,790,34),(78,828,26),(140,838,22),(118,752,20)]:
    circle(cx,cy,r,(245,226,190),0.75); circle(cx-8,cy-8,r//2,(255,244,214),0.8)
# body: thick disc with shading
ellipse(310,790,218,112,(38,44,54))
ellipse(310,758,218,112,(72,86,102))
ellipse(310,742,202,98,(104,124,144))
ellipse(310,730,176,80,(138,160,180))
# top panel rings
ellipse(310,728,128,54,(92,112,132)); ellipse(310,724,112,45,(150,172,190))
# lidar turret
ellipse(252,664,62,30,(42,50,62)); rect(190,632,314,666,(58,70,86)); ellipse(252,632,62,28,(96,116,138))
ellipse(252,628,38,16,(150,176,198)); circle(252,626,10,(255,92,84))
# front bumper + sensor eyes (angry, facing sock to the right)
poly([(430,724),(522,762),(522,820),(430,846)],(48,58,72))
ellipse(478,762,34,24,(24,30,40))
circle(466,760,10,(255,255,255)); circle(492,760,10,(255,255,255))
circle(470,762,5,(18,20,28)); circle(496,762,5,(18,20,28))
line(448,736,478,748,9,(20,24,32)); line(508,736,482,748,9,(20,24,32))
# determined mouth slit
line(462,800,500,796,7,(24,30,40))
# cowboy hat settled onto the body, tilted toward the sock
ellipse(368,642,108,27,(122,76,40)); ellipse(368,634,102,23,(150,96,52))
poly([(314,634),(330,566),(406,566),(422,634)],(166,108,58))
poly([(314,634),(422,634),(418,610),(318,610)],(92,54,32))
ellipse(368,568,42,15,(190,130,76))
circle(368,621,9,(255,196,72))
# side brush like a hovering gun hand, held short of the sock's toe
line(498,844,548,818,14,(52,60,72))
for dx,dy in [(34,-30),(46,-10),(46,12),(32,32),(12,42)]:
    line(548,818,548+dx,818+dy,9,(255,196,72))
    circle(548+dx,818+dy,8,(255,214,96))
circle(548,818,17,(70,82,98)); circle(548,818,8,(255,196,72))
# wheel hint
ellipse(300,872,58,24,(28,32,40)); ellipse(300,868,34,13,(70,80,94))

# ---- stubborn sock, right, standing its ground ----
# sock shadow + planted foot
ellipse(770,872,150,26,(70,35,28),0.30)
# body: upright tube bending to toe pointing left toward vacuum
poly([(742,470),(838,470),(838,760),(850,828),(790,868),(650,868),(612,842),(628,800),(700,772),(742,740)],(245,242,235))
# shading side
poly([(800,470),(838,470),(838,760),(850,828),(800,856)],(214,210,200))
# heel bulge, shaded so it reads as part of the sock
ellipse(826,776,30,46,(224,220,208))
arc(826,776,30,math.radians(-70),math.radians(90),5,(196,192,180))
# toe cap
ellipse(652,834,48,36,(214,64,64)); poly([(612,842),(650,800),(700,812),(700,868),(650,868)],(214,64,64))
# stripes at cuff
rect(742,470,838,502,(214,64,64)); rect(742,510,838,536,(52,96,164)); rect(742,544,838,566,(255,196,72))
# ribbing
for x in range(756,832,14): line(x,474,x,566,4,(190,186,176),0.7)
# angry face on sock
circle(772,632,13,(255,255,255)); circle(812,632,13,(255,255,255))
circle(767,634,6,(24,26,34)); circle(807,634,6,(24,26,34))
line(750,606,780,620,9,(36,38,48)); line(834,606,806,620,9,(36,38,48))
arc(792,682,24,math.radians(200),math.radians(340),7,(36,38,48))
ellipse(758,664,13,8,(244,170,160),0.7); ellipse(826,664,13,8,(244,170,160),0.7)
# tiny bandana worn low as a western scarf, clear of the face
poly([(742,706),(838,706),(792,762)],(178,44,52))
circle(792,714,15,(140,32,42)); poly([(792,714),(832,756),(802,764)],(178,44,52))
# sock's little arm-like fold, hand hovering (stubborn pose)
line(742,690,682,724,20,(245,242,235)); line(742,690,682,724,6,(205,200,190))
for dx,dy in [(-30,-8),(-34,10),(-24,28)]:
    line(682,724,682+dx,724+dy,10,(245,242,235))
# sweat / tension drops
for cx,cy in [(716,596),(862,606),(884,664)]:
    poly([(cx,cy-20),(cx+12,cy+12),(cx-12,cy+12)],(120,196,232)); circle(cx,cy+10,12,(120,196,232))
# tumbleweed yarn ball between them
circle(612,884,34,(196,150,92))
for a in range(0,360,30):
    r=math.radians(a); arc(612,884,30,r,r+2.2,5,(150,104,58))
line(576,884,648,884,5,(150,104,58))
# dust puffs at sock foot + vacuum front
for cx,cy,r in [(640,892,20),(612,908,15),(548,892,18),(902,884,20),(932,902,14)]:
    circle(cx,cy,r,(245,226,190),0.8)
# tension marks (no text): short radiating lines midway
for x1,y1,x2,y2 in [(560,640,592,618),(572,690,608,690),(560,742,592,762)]:
    line(x1,y1,x2,y2,8,(120,64,44))

out=os.environ.get("ENTRY_OUTPUT_DIR","/output"); os.makedirs(out,exist_ok=True)
raw=b"".join(b"\x00"+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
def chunk(t,d): return struct.pack(">I",len(d))+t+d+struct.pack(">I",zlib.crc32(t+d)&0xffffffff)
png=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(raw,9))+chunk(b"IEND",b"")
path=os.path.join(out,"entry.png"); open(path,"wb").write(png)
print(path, W, H, len(png))
