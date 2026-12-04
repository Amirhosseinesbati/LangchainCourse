import json
from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Inches, Pt

BG='F8FAFC'; INK='17233B'; MUTED='475569'; TEAL='0E7490'; LINE='CBD5E1'; DARK='0F172A'; WHITE='FFFFFF'
FONT='Vazirmatn'; LATIN='DejaVu Sans'; MONO='DejaVu Sans Mono'

def color(s): return RGBColor.from_string(s)
def shape(slide, x,y,w,h, fill, border=None):
    obj=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    obj.fill.solid(); obj.fill.fore_color.rgb=color(fill)
    if border: obj.line.color.rgb=color(border)
    else: obj.line.fill.background()
    return obj

def text(slide, content, x,y,w,h, size=26, fg=INK, rtl=True, bold=False, font=None, align=None):
    obj=slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame=obj.text_frame; frame.clear(); frame.word_wrap=True
    frame.margin_left=frame.margin_right=Inches(.04)
    frame.margin_top=frame.margin_bottom=Inches(.02)
    frame.vertical_anchor=MSO_ANCHOR.MIDDLE
    for i, line in enumerate(content.split('\n')):
        p=frame.paragraphs[0] if i==0 else frame.add_paragraph()
        p.alignment=align or (PP_ALIGN.RIGHT if rtl else PP_ALIGN.LEFT)
        p._p.get_or_add_pPr().set('rtl','1' if rtl else '0')
        run=p.add_run(); run.text=line
        f=run.font; f.name=font or (FONT if rtl else LATIN); f.size=Pt(size); f.bold=bold; f.color.rgb=color(fg)
        rpr=run._r.get_or_add_rPr()
        cs=OxmlElement('a:cs'); cs.set('typeface',font or (FONT if rtl else LATIN)); rpr.append(cs)
    return obj

def common(prs,title,kicker,n,total):
    s=prs.slides.add_slide(prs.slide_layouts[6]); s.background.fill.solid(); s.background.fill.fore_color.rgb=color(BG)
    shape(s,0,0,13.333,.12,TEAL); text(s,kicker,.65,.25,12.0,.38,13,TEAL,False,True)
    text(s,title,.65,.80,12.03,1.00,33,INK,True,True)
    shape(s,.65,6.96,12.03,.015,LINE)
    text(s,'LANGCHAINCOURSE   /   PYTHON EDITION',.65,7.05,9,.25,10,MUTED,False)
    text(s,f'{n:02d} / {total:02d}',11.3,7.05,1.38,.25,10,MUTED,False,align=PP_ALIGN.RIGHT)
    return s

def build(data,out):
    prs=Presentation(); prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)
    for i,d in enumerate(data['slides'],1):
        s=common(prs,d['title'],f"{data['id']}  /  {d.get('label','CORE')}",i,len(data['slides']))
        if d['type']=='title':
            shape(s,8.05,2.1,4.62,3.98,TEAL)
            text(s,d['tag'],8.35,2.5,4.03,2.9,37,WHITE,False,True)
            text(s,d['body'],.76,2.1,6.8,3.6,28,INK,True)
        elif d['type']=='cards':
            for k,(label,body) in enumerate(d['items']):
                x=6.9 if k%2==0 else .7; y=2.0+(k//2)*2.12
                shape(s,x,y,5.75,1.92,'FFFFFF',LINE)
                text(s,label,x+.2,y+.13,5.35,.43,19,TEAL,False,True)
                text(s,body,x+.2,y+.64,5.35,1.08,23,INK,True)
        elif d['type']=='code':
            shape(s,.7,2.05,11.93,2.75,DARK)
            text(s,d['code'],.98,2.30,11.33,2.23,22,'E2E8F0',False,font=MONO)
            text(s,d['body'],.75,5.04,11.83,1.25,24,INK,True)
        elif d['type']=='flow':
            for k,(label,body) in enumerate(d['items']):
                x=.72+k*3.13
                shape(s,x,2.48,2.81,2.5,'FFFFFF',LINE)
                text(s,label,x+.12,2.68,2.57,.65,20,TEAL,False,True,align=PP_ALIGN.CENTER)
                text(s,body,x+.18,3.52,2.45,1.15,21,INK,True,align=PP_ALIGN.CENTER)
                if k<len(d['items'])-1: text(s,'→',x+2.80,3.35,.33,.5,20,TEAL,False,True)
            text(s,d['body'],.75,5.45,11.83,.85,23,MUTED,True)
        elif d['type']=='formula':
            shape(s,.7,2.1,11.93,2.75,DARK)
            text(s,d['equation'],.98,2.35,11.33,2.15,27,'E2E8F0',False,font=LATIN,align=PP_ALIGN.CENTER)
            text(s,d['body'],.75,5.04,11.83,1.25,24,INK,True)
        elif d['type']=='bars':
            values=d['values']; labels=d['labels']
            if not values or len(values)!=len(labels) or min(values)<0 or max(values)<=0:
                raise ValueError('invalid bar data')
            scale=max(values)
            for k,(label,value) in enumerate(zip(labels,values)):
                y=2.05+k*(3.25/len(values))
                text(s,label,.8,y,2.0,.48,18,MUTED,False)
                shape(s,3.0,y+.04,7.5,.35,'E2E8F0')
                if value>0: shape(s,3.0,y+.04,7.5*value/scale,.35,TEAL)
                text(s,f'{value:.4g}',10.7,y,1.75,.48,18,INK,False)
            text(s,d['body'],.75,5.46,11.83,.85,22,INK,True)
        elif d['type']=='matrix':
            values=d['values']; n=len(values); cols=len(values[0])
            cell=min(1.2,3.0/n,6.8/cols)
            x0=6.65-cols*cell/2; y0=2.12
            for row_i,row in enumerate(values):
                for col_i,value in enumerate(row):
                    tint=round(255-190*value)
                    fill=f'{tint:02X}{round(255-95*value):02X}{round(255-70*value):02X}'
                    x=x0+col_i*cell; y=y0+row_i*cell
                    shape(s,x,y,cell-.04,cell-.04,fill,LINE)
                    text(s,f'{value:.2f}',x+.02,y+.02,cell-.08,cell-.08,20,INK,False,align=PP_ALIGN.CENTER)
            text(s,'Rows: queries / Columns: keys',.75,4.76,11.83,.42,16,MUTED,False,align=PP_ALIGN.CENTER)
            text(s,d['body'],.75,5.46,11.83,.85,22,INK,True)
        else:
            for k,line in enumerate(d['items']):
                y=2.03+k*1.04
                shape(s,12.43,y+.22,.15,.45,TEAL)
                text(s,line,.85,y,11.35,.90,25,INK,True)
    prs.save(out)

if __name__=='__main__':
    import sys
    build(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')),sys.argv[2])
