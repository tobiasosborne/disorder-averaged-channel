"""Scientific figure for the sampled Abel shape, read from stats.out."""
from math import log2
from PIL import Image, ImageDraw, ImageFont

blocks={}
for line in open('stats.out'):
    k,*rest=line.split()
    if k.endswith('.csv'):
        block={}
        blocks[k]=block
    else:
        block[k]=[float(x) for x in rest]

img=Image.new('RGB',(1400,670),'white')
draw=ImageDraw.Draw(img)
font_path='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
regular=ImageFont.truetype(font_path,24)
small=ImageFont.truetype(font_path,20)
heading=ImageFont.truetype(font_path,30)
palette=['#205881','#9e4a0b','#397047','#704986']
lefts=(126,774)
top,bottom,width=92,528,546
ypos=lambda f: bottom-(f+.04)*(bottom-top)/1.07
for j,left in enumerate(lefts,1):
    xpos=lambda s: left+(width-16)*log2(1+128*s)/log2(129)+8
    for v in (0,.2,.4,.6,.8,1):
        p=ypos(v)
        draw.line((left,p,left+width,p),fill='#dce2e8',width=2)
        if j==1:
            draw.text((left-12,p),f'{v:.1f}',font=small,fill='#222c32',anchor='rm')
    for s,lab in ((0,'0'),(1/128,'1/128'),(1/32,'1/32'),(1/8,'1/8'),(1/2,'1/2'),(1,'1')):
        p=xpos(s)
        draw.line((p,top,p,bottom),fill='#e8edf0',width=2)
        draw.text((p,bottom+16),lab,font=small,fill='#222c32',anchor='mt')
    draw.line((left,top,left,bottom,left+width,bottom),fill='#29333c',width=2)
    draw.text((left+width/2,56),('Axis' if j==1 else 'Diagonal'),font=heading,fill='#222c32',anchor='mm')
    draw.text((left+width/2,578),'s/π',font=regular,fill='#222c32',anchor='mm')
    xs=[0,1/128,1/64,1/32,1/16,1/8,1/4,1/2,1]
    labels=[None]+[f'pi/{k}-{j}' for k in (128,64,32)]
    labels += [f'{i}:{i if j==2 else 0}' for i in [1,2,4,8,16]]
    for col,block in zip(palette,blocks.values()):
        y=[1]+[block[k][0] for k in labels[1:]]
        err=[0]+[block[k][1] for k in labels[1:]]
        draw.line([(xpos(x),ypos(v)) for x,v in zip(xs,y)],fill=col,width=3)
        for x,v,e in zip(xs,y,err):
            x=xpos(x)
            a,b=ypos(v+e),ypos(v-e)
            draw.line((x,a,x,b),fill=col,width=2)
            draw.line((x-5,a,x+5,a),fill=col,width=2)
            draw.line((x-5,b,x+5,b),fill=col,width=2)
            p=ypos(v)
            draw.ellipse((x-4,p-4,x+4,p+4),fill=col)
ylab=Image.new('RGBA',(252,45))
ImageDraw.Draw(ylab).text((126,22),'Sampled Abel F',font=regular,fill='#222c32',anchor='mm')
ylab=ylab.rotate(90,expand=True)
img.paste(ylab,(14,185),ylab)
draw.text((405,636),'λ/J',font=regular,fill='#222c32',anchor='mm')
for i,(c,t) in enumerate(zip(palette,('1','0.3','0.1','0.03'))):
    x=483+120*i
    draw.line((x,635,x+29,635),fill=c,width=3)
    draw.text((x+44,636),t,font=regular,fill='#222c32',anchor='lm')
img.save('abel_shape.png')
