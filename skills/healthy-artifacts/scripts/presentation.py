"""Display helpers only. Never feed a rounded time back into an estimate."""
import math
from pathlib import Path


def duration(minutes):
    if not math.isfinite(minutes) or minutes < 0:
        raise ValueError("Invalid duration.")
    if not minutes:
        return "0 min"
    if minutes < .75:
        return "<15 sec" if minutes < .25 else "30 sec"
    quantum = 1 if minutes < 10 else 5 if minutes < 60 else 15
    n = math.floor(minutes/quantum + .5)*quantum
    hours, rest = divmod(n, 60)
    return " ".join(x for x in (f"{hours} hr" if hours else "", f"{rest} min" if rest else "") if x)


def time_for(result):
    return duration((result["shorter"]["total_minutes"]+result["longer"]["total_minutes"])/2)


def table(rows, title, first="Section", words=False, total=None):
    """Numeric fallback for clients without images."""
    heads = [first] + (["Words"] if words else []) + ["Approx. time","Cal/min","Calories"]
    lines = ["### "+title,"","| "+" | ".join(heads)+" |","|---|"+"---:|"*(len(heads)-1)]
    peak = max(r["rate"] for r in rows)
    largest = max(r["cost"] for r in rows)
    for r in rows:
        cells = [r["title"].replace("|",r"\|")]
        if words:
            cells.append(f'{r["words"]:,}' if r["words"] is not None else "—")
        for field, value in (("rate",r.get("text",f'{r["rate"]:.1f}')),("cost",f'{r["calories"]:,}')):
            high = r[field] == (peak if field == "rate" else largest)
            cells.append(f"**{value}**" if high else value)
        cells.insert(-2,r["minutes"])
        lines.append("| "+" | ".join(cells)+" |")
    if total:
        lines.append(f'| **Total** | {time_for(total)} | {total["label"]["rate_text"]} | {total["label"]["headline"]:,} |')
    return "\n".join(lines)


def chart(rows, path, title="Effort by section", scale=None, words=False, total=None):
    """Draw an inline PNG using local fonts. Warm rows identify the two maxima."""
    from PIL import Image, ImageDraw, ImageFont
    path=Path(path)
    if path.suffix.lower() != ".png" or not rows or len(rows)>40:
        raise ValueError("Provide 1–40 rows and a new PNG path.")
    def font(size, bold=False):
        for face in ("DejaVuSans", "LiberationSans"):
            try:
                return ImageFont.truetype(face+("-Bold" if bold else "")+".ttf",size)
            except OSError:
                pass
        raise OSError("Use numeric fallback if no suitable font is installed.")
    ink,green,rust,paper="#122c38","#00796a","#ad4214","#fcfaf4"
    normal,strong,small=font(22),font(22,True),font(19,True)
    peak=max(r["rate"] for r in rows)
    largest=max(r["cost"] for r in rows)
    scale=max(24,scale or 0,6*math.ceil(peak/6))
    width=1480 if words else 1300
    img=Image.new("RGB",(width,190+len(rows)*54),paper)
    draw=ImageDraw.Draw(img)
    def text(x,y,s,f=normal,color=ink,right=False,limit=None):
        s=str(s)
        if limit and draw.textlength(s,font=f)>limit:
            while s and draw.textlength(s+"…",font=f)>limit:
                s=s[:-1]
            s+="…"
        draw.text((x,y),s,font=f,fill=color,anchor="rm" if right else "lm")
    text(32,42,title,font(31,True),limit=width-400)
    text(width-32,42,f"Bar scale  0–{scale} cal/min",small,green,True)
    draw.rounded_rectangle((20,80,width-20,126),7,"#e3eee8")
    text(33,103,"Section",small,green)
    for x,label in [(width-510,"Approx. time"),(width-196,"Cal/min"),(width-34,"Calories")]:
        text(x,103,label,small,green,True)
    if words:
        text(728,103,"Words",small,green,True)
    for i,r in enumerate(rows):
        y=153+54*i
        fast,large=r["rate"]==peak,r["cost"]==largest
        hot=fast or large
        color=rust if hot else green
        if hot:
            draw.rounded_rectangle((20,y-26,width-20,y+26),5,"#fbe8d7")
        text(33,y,r["title"],normal,limit=563)
        if words:
            text(728,y,f'{r["words"]:,}' if r["words"] is not None else "—",right=True)
        text(width-510,y,r["minutes"],right=True)
        x=width-475
        draw.rounded_rectangle((x,y-6,x+178,y+6),6,"#ced8d2")
        draw.rounded_rectangle((x,y-6,x+178*r["rate"]/scale,y+6),6,color)
        text(width-196,y,f'{r["rate"]:.1f}',strong if fast else normal,color,True)
        text(width-34,y,f'{r["calories"]:,}',strong if large else normal,ink,True)
        draw.line((25,y+27,width-25,y+27),"#d8dfda",1)
    y+=59
    text(32,y,"Bold numbers mark peak intensity and largest total.",font(18),green)
    if total:
        text(width-32,y,f'{time_for(total)}   ·   {total["label"]["headline"]:,} cal',strong,ink,True)
    with path.open("xb") as stream:
        img.save(stream,format="PNG")
