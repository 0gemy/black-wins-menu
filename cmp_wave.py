from PIL import Image
ref = Image.open('/downloads/bw-prep/ref-header.png').convert('RGB').crop((0,0,1024,232))
live = Image.open('/downloads/bw-prep/top390.png').convert('RGB')
# banner occupies the top 212/1024*390 = 80.7 css px -> 161 device px at 2x
live = live.crop((0,0,780,162)).resize((1024,232), Image.LANCZOS)
W=1024; H=232
out = Image.new('RGB',(W,H*2+14),(255,255,255))
out.paste(ref,(0,0)); out.paste(live,(0,H+14))
out.save('/tmp/cmp_wave.png')
print('ok')
