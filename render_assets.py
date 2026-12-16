"""Render the original, deterministic profile artwork. Requires Pillow and NumPy."""
from pathlib import Path
import math
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
ASSETS.mkdir(exist_ok=True)
W, H = 1200, 460
IVORY = (239, 242, 229)
LIME = (210, 239, 116)
MUTED = (154, 170, 157)
MONO_FALLBACK = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
SANS_FALLBACK = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FONT_DEFAULTS = {
 'regular': '/usr/share/fonts/truetype/artifacts/dm-sans/DMSans_400Regular.ttf',
 'bold': '/usr/share/fonts/truetype/artifacts/dm-sans/DMSans_700Bold.ttf',
 'display': '/usr/share/fonts/truetype/artifacts/space-grotesk/SpaceGrotesk_700Bold.ttf',
 'mono': MONO_FALLBACK,
}
FONT_ENV = {'regular':'PROFILE_SANS_REGULAR', 'bold':'PROFILE_SANS_BOLD', 'display':'PROFILE_DISPLAY_BOLD', 'mono':'PROFILE_MONO'}
def font(size, kind='regular'):
 p = os.environ.get(FONT_ENV[kind], FONT_DEFAULTS[kind])
 if not Path(p).exists():
  p = MONO_FALLBACK if kind == 'mono' else SANS_FALLBACK
 if Path(p).exists(): return ImageFont.truetype(p, size)
 # Pillow's bundled default font keeps the source usable across operating systems.
 return ImageFont.load_default(size=size)

def txt(d, p, s, size, color=IVORY, kind='regular'):
 d.text(p, s, font=font(size, kind), fill=color, anchor='lt')

def bg(width,height):
 yy,xx = np.mgrid[0:height,0:width]
 field = np.exp(-((xx-width*.78)/(width*.36))**2-((yy-height*.48)/(height*.8))**2)
 a = np.zeros((height,width,3),dtype=np.uint8)
 for i,(base,lift) in enumerate([(10,6),(17,13),(16,6)]):
  a[:,:,i] = base+field*lift
 return Image.fromarray(a)

def base_banner():
 im = bg(W,H)
 d=ImageDraw.Draw(im)
 d.rounded_rectangle((1,1,W-2,H-2),radius=22,outline=(42,58,46),width=2)
 d.line((40,75,1160,75),fill=(41,57,44),width=1)
 d.rounded_rectangle((40,26,71,57),radius=8,fill=LIME)
 txt(d,(46,33),'SL',15,(18,27,19),'bold')
 txt(d,(85,34),'STEPHIN LIJI',15,IVORY,'mono')
 txt(d,(884,34),'KANNUR, KERALA / INDIA',14,MUTED,'mono')
 txt(d,(42,110),'LANGUAGE. VISION. POSSIBILITY.',15,LIME,'mono')
 txt(d,(38,151),'Generative AI',77,IVORY,'display')
 txt(d,(38,234),'Specialist.',77,LIME,'display')
 txt(d,(42,340),'Turning human ideas into intelligent systems.',23,(192,205,189))
 d.line((40,398,1160,398),fill=(41,57,44),width=1)
 txt(d,(42,420),'MACHINE LEARNING ENGINEER',13,MUTED,'mono')
 txt(d,(719,420),'CONTEXT  /  MODELS  /  INTERFACES',13,MUTED,'mono')
 return im

def sculpture(im, phase):
 d=ImageDraw.Draw(im)
 # A slowly deforming point torus, rendered as a design study rather than a metric.
 samples=[]
 pitch=.66+.055*math.sin(phase)
 yaw=.18+.14*math.sin(phase)
 for j in range(42):
  v=2*math.pi*j/42
  for k in range(118):
   u=2*math.pi*k/118
   wave=1+.095*math.sin(3*u+phase)+.055*math.cos(2*v-phase)
   r=1.04+.43*math.cos(v)*wave
   x=r*math.cos(u)
   y=r*math.sin(u)
   z=.43*math.sin(v)*wave+.11*math.sin(3*u+phase)
   # Tilt and rotate, with an unbroken loop at phase = 2*pi.
   y,z=y*math.cos(pitch)-z*math.sin(pitch),y*math.sin(pitch)+z*math.cos(pitch)
   x,z=x*math.cos(yaw)+z*math.sin(yaw),-x*math.sin(yaw)+z*math.cos(yaw)
   x,y=x*.94-y*.34,x*.34+y*.94
   sx,sy=928+x*137,239+y*100
   if 720<sx<1156 and 95<sy<386:
    depth=(z+1.55)/3.1
    samples.append((depth,sx,sy))
 for depth,x,y in sorted(samples):
  t=.18+.82*depth
  color=tuple(round(a+(b-a)*t) for a,b in zip((31,53,37),LIME))
  r=.56+depth*.91
  d.ellipse((x-r,y-r,x+r,y+r),fill=color)
 # Deliberate fine registration marks, no simulated operational telemetry.
 for x,y,sx,sy in [(747,105,1,1),(1145,105,-1,1),(747,373,1,-1),(1145,373,-1,-1)]:
  d.line((x+sx*13,y,x,y,x,y+sy*13),fill=(77,96,66),width=1)
 return im

def banner():
 frames=[]
 base=base_banner()
 for i in range(64):
  frame=sculpture(base.copy(),2*math.pi*i/64)
  if i==0:
   frame.save(ASSETS/'generative-banner.png')
   palette=frame.quantize(colors=128,method=Image.Quantize.MEDIANCUT)
  frames.append(frame.quantize(palette=palette,dither=Image.Dither.NONE))
 frames[0].save(ASSETS/'generative-banner.gif',save_all=True,append_images=frames[1:],duration=100,loop=0,optimize=True,disposal=1)
 print('Banner:',(ASSETS/'generative-banner.gif').stat().st_size,'bytes; 64 frames')

def cover():
 im=bg(1200,350)
 d=ImageDraw.Draw(im)
 d.rounded_rectangle((1,1,1198,348),radius=20,outline=(42,58,46),width=2)
 txt(d,(40,31),'SELECTED WORK / 01',14,LIME,'mono')
 txt(d,(38,76),'FIXBOT',73,IVORY,'display')
 txt(d,(42,167),'A device problem.',25,IVORY)
 txt(d,(42,201),'A clearer path to repair.',25,MUTED)
 txt(d,(42,294),'MIXTRAL  /  YOLOv8  /  FLASK  /  REACT',14,LIME,'mono')
 # This is a clearly labelled conceptual output illustration.
 d.rounded_rectangle((650,30,1162,318),radius=14,fill=(18,30,24),outline=(58,76,48),width=1)
 d.ellipse((671,51,679,59),fill=LIME)
 txt(d,(692,48),'STRUCTURED GUIDANCE',14,IVORY,'mono')
 txt(d,(673,91),'01',16,LIME,'mono')
 txt(d,(722,90),'Understand the symptoms',19,IVORY,'bold')
 txt(d,(722,118),'Device + description + optional media',14,MUTED)
 d.line((722,149,1135,149),fill=(48,65,49),width=1)
 txt(d,(673,167),'02',16,LIME,'mono')
 txt(d,(722,166),'Explore possible causes',19,IVORY,'bold')
 txt(d,(722,194),'Language guidance + visual analysis',14,MUTED)
 d.line((722,225,1135,225),fill=(48,65,49),width=1)
 txt(d,(673,244),'03',16,LIME,'mono')
 txt(d,(722,243),'Follow a practical repair guide',19,IVORY,'bold')
 txt(d,(722,272),'Tools, steps, and safety considerations',14,MUTED)
 im.save(ASSETS/'fixbot-cover.png')

if __name__=='__main__':
 banner()
 cover()
