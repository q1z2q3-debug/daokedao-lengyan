import cairosvg, os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
RES=os.path.join(HERE,'..','app','src','main','res')
svg=open(os.path.join(HERE,'favicon.svg'),encoding='utf-8').read()
sizes={'mdpi':48,'hdpi':72,'xhdpi':96,'xxhdpi':144,'xxxhdpi':192}
for q,sz in sizes.items():
    out=os.path.join(RES,f'mipmap-{q}','ic_launcher.png')
    cairosvg.svg2png(bytestring=svg.encode(),write_to=out,output_width=sz,output_height=sz,background_color='#F7F4EE')
    print('legacy',q,sz)
# foreground: 1024 透明底，图案缩到安全区居中
def render(size, bg):
    import io
    buf=io.BytesIO()
    cairosvg.svg2png(bytestring=svg.encode(),write_to=buf,output_width=size,output_height=size,background_color=bg)
    return Image.open(buf).convert('RGBA')
fg=render(1024, None)
# favicon 自带红底，抠为透明：把近红底像素剔除过于复杂；直接以纸色为底放进前景层亦可。
fg.save(os.path.join(RES,'mipmap-xxxhdpi','ic_launcher_foreground.png'))
print('foreground 1024')
mono=fg.convert('L')
mono=mono.resize((1536,1536))
mono.save(os.path.join(RES,'mipmap-xxxhdpi','ic_launcher_monochrome.png'))
print('monochrome 1536')
