"""python3 placeholders.py   Draws plain stand-in laptop pages, so the film runs without the app that was on screen in the original. Swap in your own 1440x900 pictures with the same names."""
import os
from PIL import Image, ImageDraw
D=os.path.dirname(os.path.abspath(__file__)); os.makedirs(D+'/app/scr',exist_ok=True)
def page(name,fill):
    p=f'{D}/{name}'
    if os.path.exists(p): return
    im=Image.new('RGB',(1440,900),(12,14,18)); d=ImageDraw.Draw(im); d.rectangle((0,0,300,900),fill=(18,21,27)); d.rounded_rectangle((360,90,900,150),12,fill=(225,228,232))
    for i in range(6): d.rounded_rectangle((360,330+i*80,1300-(i*97)%360,358+i*80),8,fill=(70,76,86))
    for i in range(12): d.rectangle((360+i*78,220,428+i*78,260),fill=(190,230,60) if i<fill else (38,43,51))
    im.save(p)
page('halve-page.png',0); page('app/scr/g000.png',0); page('app/scr/h0-00.png',0)
for q in (1,2,3):
    for k in range(28): page(f'app/scr/h{q}-{k:02d}.png',q*4)
for i,d_ in enumerate((1,14,37,60)):
    for k in range(4): page(f'app/scr/d{d_}-{k}.png',i*3+k)
