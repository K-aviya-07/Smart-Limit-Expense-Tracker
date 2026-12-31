from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math

OUT = Path("profile-cards")
OUT.mkdir(exist_ok=True)
W, H = 1200, 430

PROJECTS = [
 ("smart-limit-expense-tracker", "SMART LIMIT EXPENSE TRACKER", ["Set monthly limit", "Add an expense", "Review spending", "Find or remove records", "Create monthly reports"], ["Set your budget and minimum balance.", "Choose a category, enter amount and description.", "See your spending summary update.", "Search or delete a record by expense ID.", "Generate reports and revisit saved archives."], (5,180,120), "finance"),
 ("student-database-management-system", "STUDENT DATABASE MANAGEMENT", ["Connect database", "Enter student details", "Add student record", "Search and update", "Delete records"], ["Connect the app to your Oracle database.", "Enter student information in the form.", "Save a new student record.", "Find a student and edit their details.", "Remove records when they are no longer needed."], (14,165,205), "student"),
 ("studyflow-app", "STUDYFLOW", ["Add your syllabus", "Build a timetable", "Log your learning", "Track your progress", "Manage exams & revisions"], ["Organize subjects, units and topics.", "Create a study plan around your schedule.", "Mark completed topics in your learning log.", "Review pending work and completion analytics.", "Plan exams and schedule revision sessions."], (99,102,241), "study"),
 ("virtual-ai-concert-room", "VIRTUAL AI CONCERT ROOM", ["Create your avatar", "Join or create a room", "Choose or upload music", "Play together", "Chat and react"], ["Customize your avatar and appearance.", "Enter an existing room or start a new one.", "Search for a track or upload your own music.", "Share synchronized playback with everyone.", "Chat and react while the concert is live."], (34,145,225), "music"),
]

def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size)

def draw_icon(d, box, kind, accent, phase):
    x0,y0,x1,y1=box; cx=(x0+x1)//2; cy=(y0+y1)//2
    a=accent
    white=(225,239,255)
    # simple distinct vector illustrations for each workflow step
    if kind in ("finance","student","study","music"):
        shape=phase%5
        if shape==0: # folder / setup
            d.rounded_rectangle((cx-36,cy-24,cx+36,cy+28),radius=9,fill=(20,48,83),outline=a,width=4)
            d.rectangle((cx-24,cy-36,cx+5,cy-22),fill=a)
            d.line((cx-18,cy-3,cx+18,cy-3),fill=white,width=4)
            d.line((cx-18,cy+10,cx+10,cy+10),fill=white,width=4)
        elif shape==1: # add/create
            d.rounded_rectangle((cx-30,cy-34,cx+30,cy+34),radius=8,fill=(20,48,83),outline=a,width=4)
            d.line((cx,cy-18,cx,cy+18),fill=a,width=6); d.line((cx-18,cy,cx+18,cy),fill=a,width=6)
        elif shape==2: # chart
            d.line((cx-34,cy+28,cx-34,cy-24),fill=white,width=4); d.line((cx-34,cy+28,cx+38,cy+28),fill=white,width=4)
            pts=[(cx-25,cy+12),(cx-5,cy-2),(cx+12,cy+5),(cx+32,cy-22)]
            d.line(pts,fill=a,width=5)
            for x,y in pts:d.ellipse((x-5,y-5,x+5,y+5),fill=a)
        elif shape==3: # search/update
            d.ellipse((cx-27,cy-30,cx+17,cy+14),outline=a,width=6)
            d.line((cx+12,cy+10,cx+38,cy+36),fill=white,width=7)
        else: # report / completion
            d.rounded_rectangle((cx-28,cy-34,cx+28,cy+34),radius=7,fill=(20,48,83),outline=a,width=4)
            for yy in [-15,0,15]:
                d.line((cx-14,cy+yy,cx+14,cy+yy),fill=white,width=4)
            d.line((cx-12,cy+8,cx-2,cy+17,cx+17,cy-8),fill=a,width=5)

def make_gradient():
    im=Image.new("RGB",(W,H)); px=im.load()
    for y in range(H):
        for x in range(W):
            t=(x/W)*0.55+(y/H)*0.15
            px[x,y]=(int(5+8*t),int(15+12*t),int(38+35*t))
    return im

for slug,title,steps,descs,accent,kind in PROJECTS:
    frames=[]
    for active in range(5):
        im=make_gradient(); d=ImageDraw.Draw(im)
        d.rounded_rectangle((8,8,W-8,H-8),radius=26,outline=accent,width=3)
        d.text((42,28),title,font=font(25,True),fill=(235,246,255))
        d.text((W-210,34),f"STEP {active+1} / 5",font=font(19,True),fill=accent)
        d.line((42,76,W-42,76),fill=(40,65,100),width=2)
        gap=15; left=38; cardw=(W-2*left-4*gap)//5
        for i,(step,desc) in enumerate(zip(steps,descs)):
            x=left+i*(cardw+gap); y=98; x2=x+cardw; y2=H-28
            is_on=i==active
            fill=(15,42,72) if is_on else (9,27,52)
            outline=accent if is_on else (35,59,88)
            d.rounded_rectangle((x,y,x2,y2),radius=18,fill=fill,outline=outline,width=4 if is_on else 2)
            # animated active pulse
            if is_on:
                pulse=int(5+4*(1+math.sin(active*1.3))/2)
                d.rounded_rectangle((x-pulse,y-pulse,x2+pulse,y2+pulse),radius=22,outline=accent,width=2)
            d.ellipse((x+14,y+14,x+54,y+54),fill=accent if is_on else (30,55,85))
            num=str(i+1).zfill(2); bb=d.textbbox((0,0),num,font=font(16,True))
            d.text((x+34-(bb[2]-bb[0])/2,y+25),num,font=font(16,True),fill=(5,18,38) if is_on else (210,228,245))
            draw_icon(d,(x+20,y+65,x2-20,y+155),kind,accent,i)
            # step title
            words=step.split(); lines=[]; line=""
            for word in words:
                trial=(line+" "+word).strip()
                if d.textlength(trial,font=font(16,True))>cardw-24 and line:
                    lines.append(line); line=word
                else: line=trial
            if line:lines.append(line)
            yy=y+164
            for ln in lines[:3]:
                d.text((x+12,yy),ln,font=font(16,True),fill=(245,249,255) if is_on else (190,211,235)); yy+=22
            # concise explanatory text
            words=desc.split(); lines=[]; line=""
            for word in words:
                trial=(line+" "+word).strip()
                if d.textlength(trial,font=font(12))>cardw-24 and line:
                    lines.append(line); line=word
                else: line=trial
            if line:lines.append(line)
            yy=max(yy+9,y+244)
            for ln in lines[:4]:
                d.text((x+12,yy),ln,font=font(12),fill=(190,210,232)); yy+=18
        # progress indicator
        d.rounded_rectangle((42,H-18, W-42,H-12),radius=3,fill=(24,45,72))
        d.rounded_rectangle((42,H-18,42+int((W-84)*(active+1)/5),H-12),radius=3,fill=accent)
        frames.append(im.convert("P",palette=Image.Palette.ADAPTIVE))
    frames[0].save(OUT/(slug+".gif"),save_all=True,append_images=frames[1:],duration=950,loop=0,disposal=2,optimize=True)
print("Generated:", ", ".join(p.name for p in OUT.glob("*.gif")))
