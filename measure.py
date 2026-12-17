from PIL import Image
im=Image.open('/downloads/bw-prep/ref-header.png').convert('RGB'); px=im.load()
W,H=im.size
def isgold(p):
    r,g,b=p
    return r>150 and g>85 and b<165 and (r-b)>55 and (g-b)>25
def iscream(p):
    r,g,b=p
    return r>235 and g>215 and b>185
for x in range(0,W,32):
    runs=[]; start=None
    for y in range(70,250):
        if isgold(px[x,y]):
            if start is None: start=y
        else:
            if start is not None and y-start>=2: runs.append((start,y-1))
            start=None
    cy=None
    for y in range(70,250):
        if iscream(px[x,y]) and iscream(px[x,y+1]) and iscream(px[x,y+2]): cy=y;break
    print(x,'cream',cy,'gold',runs)
