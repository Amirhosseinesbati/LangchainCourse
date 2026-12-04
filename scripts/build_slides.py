"""Editorial lecture renderer: editable native PowerPoint objects, Persian RTL."""
import json
import re
from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Inches, Pt

BG="F6F1E8"; INK="24314B"; BLUE="2949AC"; ACCENT="B44C42"; PALE="E6E9F3"
MUTED="5C6170"; LINE="D4CFC4"; DARK="17243B"; WHITE="FFFFFF"
FONT="Vazirmatn"; LATIN="DejaVu Sans"; MONO="DejaVu Sans Mono"
W=13.333; H=7.5


def color(s):
    return RGBColor.from_string(s)


def is_rtl(value):
    return bool(re.search(r"[\u0600-\u06ff]",value))


def shape(slide,x,y,w,h,fill,border=None,kind=MSO_SHAPE.RECTANGLE):
    obj=slide.shapes.add_shape(kind,Inches(x),Inches(y),Inches(w),Inches(h))
    obj.fill.solid()
    obj.fill.fore_color.rgb=color(fill)
    if border:
        obj.line.color.rgb=color(border)
        obj.line.width=Pt(.8)
    else:
        obj.line.fill.background()
    style=obj._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}style")
    if style is not None:
        obj._element.remove(style)
    return obj


def text(slide,content,x,y,w,h,size=26,fg=INK,rtl=None,bold=False,font=None,align=None,anchor=MSO_ANCHOR.MIDDLE):
    content=str(content)
    rtl=is_rtl(content) if rtl is None else rtl
    obj=slide.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h))
    frame=obj.text_frame
    frame.clear()
    frame.word_wrap=True
    frame.margin_left=frame.margin_right=Inches(.04)
    frame.margin_top=frame.margin_bottom=Inches(.02)
    frame.vertical_anchor=anchor
    for i,line in enumerate(content.split("\n")):
        p=frame.paragraphs[0] if i==0 else frame.add_paragraph()
        p.alignment=align if align is not None else (PP_ALIGN.RIGHT if rtl else PP_ALIGN.LEFT)
        p.space_before=Pt(0)
        p.space_after=Pt(0)
        p._p.get_or_add_pPr().set("rtl","1" if rtl else "0")
        run=p.add_run()
        run.text=line
        f=run.font
        f.name=font or (FONT if rtl else LATIN)
        f.size=Pt(size)
        f.bold=bold
        f.color.rgb=color(fg)
        rpr=run._r.get_or_add_rPr()
        rpr.set("lang","fa-IR" if rtl else "en-US")
        for tag in ("a:ea","a:cs"):
            family=OxmlElement(tag)
            family.set("typeface",font or (FONT if rtl else LATIN))
            rpr.append(family)
    return obj


def blank(prs):
    s=prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid()
    s.background.fill.fore_color.rgb=color(BG)
    return s


def footer(s,uid,n,total):
    shape(s,.63,7.00,12.07,.012,LINE)
    text(s,f"{uid}   /   {n:02d} / {total:02d}",.65,7.08,4,.23,10,MUTED,False)
    text(s,"دوره مهندسی هوش مصنوعی",7.5,7.08,5.17,.23,11,MUTED,True)


def cover(prs,data,d,total):
    s=blank(prs)
    shape(s,0,0,.19,H,BLUE)
    text(s,"مهندسی هوش مصنوعی",8.0,.38,4.65,.45,16,BLUE,True,True)
    title=d["title"]
    for brand in ("AvalAI","avalai","اول‌ ای‌آی"):
        title=title.replace(brand,"ارائه‌دهنده مدل")
    title=title.replace("×"," ").strip()
    body=re.sub(r"(?i)avalai","ارائه‌دهنده مدل",d.get("body",""))
    body=body.replace("mock HTTP","قرارداد HTTP")
    shape(s,5.0,1.32,.014,4.95,LINE)
    text(s,title,5.43,1.43,7.22,2.50,36 if len(title)<65 else 29,INK,True,True)
    text(s,body,5.5,4.16,7.12,1.63,23 if len(body)<135 else 19,MUTED,True)
    shape(s,11.38,6.12,1.24,.05,ACCENT)
    # Quiet chapter index; no partner logo or vendor slogan.
    shape(s,.75,1.65,3.8,3.85,PALE)
    text(s,data["id"].split(".")[0],1.02,2.08,3.25,.78,38,BLUE,False,True,align=PP_ALIGN.CENTER)
    text(s,data["id"].split(".")[-1],1.02,2.99,3.25,1.39,66,INK,False,True,align=PP_ALIGN.CENTER)
    text(s,"شماره درس",1.02,4.65,3.25,.44,18,BLUE,True,align=PP_ALIGN.CENTER)
    footer(s,data["id"],1,total)
    return s


def common(prs,title,uid,n,total):
    s=blank(prs)
    text(s,title,.68,.44,11.98,1.14,31 if len(title)<65 else 26,INK,True,True)
    shape(s,11.72,1.65,.95,.045,ACCENT)
    footer(s,uid,n,total)
    return s


def rtl_positions(n,left=.8,right=12.53):
    """First semantic step is rightmost; steps continue toward the left."""
    if n<1:
        raise ValueError("empty flow")
    width=(right-left)/n
    return [right-(i+.5)*width for i in range(n)]


def flow(s,d):
    items=d["items"]
    centers=rtl_positions(len(items))
    width=min(2.6,11.6/len(items)-.16)
    for i,((label,body),cx) in enumerate(zip(items,centers)):
        if i+1<len(items):
            nx=centers[i+1]
            text(s,"←",nx+.32,2.57,cx-nx-.64,.56,25,BLUE,False,True,align=PP_ALIGN.CENTER)
        shape(s,cx-.34,2.48,.68,.68,BLUE if i%2==0 else BG,BLUE,MSO_SHAPE.OVAL)
        text(s,str(i+1),cx-.32,2.50,.64,.59,19,WHITE if i%2==0 else BLUE,False,True,align=PP_ALIGN.CENTER)
        text(s,label,cx-width/2,3.34,width,.65,19,INK,None,True,align=PP_ALIGN.CENTER)
        text(s,body,cx-width/2,4.07,width,1.05,19,MUTED,None,align=PP_ALIGN.CENTER)
    text(s,d.get("body",""),.86,5.68,11.65,.85,22,INK,True)


def code_slide(s,d):
    src=d["code"]
    lines=src.splitlines() or [""]
    longest=max(map(len,lines))
    wide=longest>52 or len(lines)>11
    cw=11.9 if wide else 8.15
    ch=3.55 if wide else 4.65
    size=min(23,max(12,int((cw-.5)*72/(.61*max(1,longest)))),max(12,int((ch-.65)*72/(1.3*len(lines)))))
    shape(s,.72,2.00,cw,ch,DARK)
    text(s,d.get("language","PYTHON"),.94,2.14,cw-.44,.27,11,"C9D2EA",False,True)
    text(s,src,.94,2.53,cw-.44,ch-.65,size,"F2F1EE",False,font=MONO,anchor=MSO_ANCHOR.TOP)
    if wide:
        text(s,d.get("body",""),.82,5.74,11.74,.94,20,INK,True)
    else:
        text(s,"در این مثال",9.15,2.11,3.46,.65,23,BLUE,True,True)
        text(s,d.get("body",""),9.12,2.92,3.5,3.47,20,INK,True,anchor=MSO_ANCHOR.TOP)


def comparisons(s,d):
    items=d["items"]
    row=min(1.05,4.68/max(1,len(items)))
    for i,(label,body) in enumerate(items):
        y=2.02+i*row
        text(s,f"{i+1:02d}",12.03,y,.55,row-.12,18,ACCENT,False,True,align=PP_ALIGN.RIGHT)
        text(s,label,8.34,y,3.47,row-.12,21,BLUE,None,True,align=PP_ALIGN.RIGHT)
        text(s,body,.9,y,7.12,row-.12,22,INK,None,align=PP_ALIGN.RIGHT)
        shape(s,.84,y+row-.04,11.82,.012,LINE)


def build(data,out):
    prs=Presentation()
    prs.slide_width=Inches(W)
    prs.slide_height=Inches(H)
    total=len(data["slides"])
    for i,d in enumerate(data["slides"],1):
        typ=d["type"]
        if typ=="title":
            cover(prs,data,d,total)
            continue
        s=common(prs,d["title"],data["id"],i,total)
        if typ=="flow":
            flow(s,d)
        elif typ=="code":
            code_slide(s,d)
        elif typ=="cards":
            comparisons(s,d)
        elif typ=="formula":
            shape(s,.81,2.25,11.7,2.08,PALE)
            eq=d["equation"]
            text(s,eq,1.02,2.45,11.27,1.68,30 if len(eq)<65 else 23,BLUE,False,font=LATIN,align=PP_ALIGN.CENTER)
            text(s,d["body"],.86,4.83,11.61,1.50,24,INK,True)
        elif typ=="bars":
            values=d["values"]
            labels=d["labels"]
            if not values or len(values)!=len(labels) or min(values)<0 or max(values)<=0:
                raise ValueError("invalid bar data")
            scale=max(values)
            row=3.32/len(values)
            for k,(label,value) in enumerate(zip(labels,values)):
                y=2.04+k*row
                text(s,label,.86,y,2.45,row-.1,18,MUTED,None)
                shape(s,3.4,y+.13,7.18,min(.39,row*.55),PALE)
                if value>0:
                    shape(s,3.4,y+.13,7.18*value/scale,min(.39,row*.55),BLUE if value<scale else ACCENT)
                text(s,f"{value:.4g}",10.85,y,1.68,row-.1,18,INK,False)
            text(s,d["body"],.86,5.64,11.6,.93,21,INK,True)
        elif typ=="matrix":
            values=d["values"]
            n=len(values)
            cols=len(values[0])
            cell=min(1.10,3.48/n,8.2/cols)
            x0=6.66-cols*cell/2
            y0=2.07
            for r,row in enumerate(values):
                for c,value in enumerate(row):
                    tint=max(0,min(1,float(value)))
                    fill="".join(f"{round(a+(b-a)*tint):02X}" for a,b in zip((230,233,243),(41,73,172)))
                    x=x0+c*cell
                    y=y0+r*cell
                    shape(s,x,y,cell-.045,cell-.045,fill,BG)
                    text(s,f"{value:.2f}",x+.03,y+.03,cell-.10,cell-.10,19,WHITE if tint>.57 else INK,False,align=PP_ALIGN.CENTER)
            text(s,"Rows: queries / Columns: keys",.8,5.49,11.73,.37,15,MUTED,False,align=PP_ALIGN.CENTER)
            text(s,d["body"],.86,5.99,11.6,.71,20,INK,True)
        elif typ=="bullets":
            row=min(1.40,4.67/max(1,len(d["items"])))
            for k,line in enumerate(d["items"]):
                y=2.02+k*row
                text(s,f"{k+1:02d}",11.95,y,.64,row-.12,18,ACCENT,False,True,align=PP_ALIGN.RIGHT)
                text(s,line,.85,y,10.75,row-.12,23 if len(line)<120 else 20,INK,True)
                if k<len(d["items"])-1:
                    shape(s,.86,y+row-.03,11.71,.012,LINE)
        else:
            raise ValueError(f"Unknown slide type: {typ}")
    prs.save(out)


if __name__=="__main__":
    import sys
    build(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")),sys.argv[2])
