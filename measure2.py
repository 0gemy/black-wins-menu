from PIL import Image
im=Image.open('/downloads/bw-prep/ref-header.png').convert('RGB'); px=im.load()
W,H=im.size

def iscream(p):
    r,g,b=p
    return r>232 and g>212 and b>180

def isgold(p):
    r,g,b=p
    return r>150 and g>85 and b<170 and (r-b)>50 and (g-b)>20

def isdark(p):
    r,g,b=p
    return r<200 and g<80 and b<80

rows=[]
for x in range(0,W,16):
    # cream top: scan up from bottom (y=340) while cream
    y=H-6
    while y>60 and iscream(px[x,y]): y-=1
    creamTop=y+1
    # gold band top: from creamTop-1 scan up while gold
    y=creamTop-1
    while y>60 and not isgold(px[x,y]): 
        if iscream(px[x,y]): break
        y-=1
    goldBot=y if isgold(px[x,y]) else None
    y2=y
    while y2>60 and isgold(px[x,y2]): y2-=1
    goldTop=(y2+1) if goldBot is not None else None
    rows.append((x,creamTop,goldTop,goldBot))
for r in rows:
    x,c,gt,gb=r
    th=(gb-gt+1) if (gt is not None and gb is not None) else None
    print(f'x={x:4d} cream={c:4d} goldTop={gt} goldBot={gb} thick={th}')
