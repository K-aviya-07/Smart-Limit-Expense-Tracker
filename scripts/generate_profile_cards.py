from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math
OUT=Path("profile-cards"); OUT.mkdir(exist_ok=True)
W,H=1200,430
REG="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def ft(n,b=False): return ImageFont.truetype(BOLD if b else REG,n)
projects=[
("smart-limit-expense-tracker","SMART LIMIT EXPENSE TRACKER",["Set monthly limit","Add an expense","Review spending","Find or remove records","Create monthly reports"],["Set your budget and minimum balance.","Choose a category, amount and description.","See your spending summary update.","Search or delete by expense ID.","Generate reports and revisit saved archives."],(16,185,129),(6,78,59),(14,116,144)),
("student-database-management-system","STUDENT DATABASE MANAGEMENT",["Connect database","Enter student details","Add student record","Search and update","Delete records"],["Connect the app to Oracle.","Enter student information.","Save a new student record.","Find a student and edit details.","Remove records when no longer needed."],(234,88,12),(124,45,18),(180,83,9)),
("studyflow-app","STUDYFLOW",["Add your syllabus","Build a timetable","Log your learning","Track your progress","Manage exams & revisions"],["Organize subjects, units and topics.","Create a plan around your schedule.","Mark completed topics in your learning log.","Review pending work and progress analytics.","Plan exams and schedule revision sessions."],(37,99,235),(30,58,138),(67,56,202)),
("virtual-ai-concert-room","VIRTUAL AI CONCERT ROOM",["Create your avatar","Join or create a room","Choose or upload music","Play together","Chat and react"],["Customize your avatar.","Enter an existing room or start one.","Search tracks or upload your music.","Share synchronized playback.","Chat and react during the concert."],(162,28,175),(88,28,135),(157,23,77))]
def wrap(d,s,f,m):
 out=[];line=""
 for word in s.split():
  test=(line+" "+word).strip()
  if d.textlength(test,font=f)>m and line:out.append(line);line=word
  else:line=test
 if line:out.append(line)
 return out
def icon(d,cx,cy,k,a):
 white=(230,243,255);dark=(17,42,72)
 if k==0:
  d.rounded_rectangle((cx-38,cy-22,cx+38,cy+26),10,fill=dark,outline=a,width=4);d.rectangle((cx-23,cy-34,cx+8,cy-20),fill=a);d.line((cx-20,cy-2,cx+20,cy-2),fill=white,width=4)
 elif k==1:
  d.rounded_rectangle((cx-28,cy-34,cx+28,cy+34),8,fill=dark,outline=a,width=4);d.line((cx,cy-18,cx,cy+18),fill=a,width=6);d.line((cx-18,cy,cx+18,cy),fill=a,width=6)
 elif k==2:
  d.line((cx-38,cy+28,cx-38,cy-28),fill=white,width=4);d.line((cx-38,cy+28,cx+40,cy+28),fill=white,width=4);p=[(cx-27,cy+12),(cx-8,cy-4),(cx+13,cy+5),(cx+32,cy-24)];d.line(p,fill=a,width=5)
  for x,y in p:d.ellipse((x-5,y-5,x+5,y+5),fill=a)
 elif k==3:
  d.ellipse((cx-29,cy-30,cx+15,cy+14),outline=a,width=6);d.line((cx+12,cy+10,cx+39,cy+37),fill=white,width=7)
 else:
  d.rounded_rectangle((cx-28,cy-34,cx+28,cy+34),8,fill=dark,outline=a,width=4)
  for y in [-14,0,14]:d.line((cx-14,cy+y,cx+14,cy+y),fill=white,width=4)
  d.line((cx-12,cy+8,cx-2,cy+17,cx+17,cy-8),fill=a,width=5)
for slug,title,steps,descs,accent,bg1,bg2 in projects:
 frames=[]
 for active in range(5):
  im=Image.new("RGB",(W,H));px=im.load()
  for y in range(H):
   for x in range(W):
    t=x/W;px[x,y]=tuple(max(0,min(255,int(bg1[c]*(1-t)+bg2[c]*t))) for c in range(3))
  d=ImageDraw.Draw(im);d.rounded_rectangle((8,8,W-8,H-8),24,outline=accent,width=7);d.rounded_rectangle((17,17,W-17,H-17),19,outline=tuple(min(255,int(v*0.72+70)) for v in accent),width=2)
  d.text((38,27),title,font=ft(25,True),fill=(238,247,255));d.text((W-210,32),f"STEP {active+1} / 5",font=ft(19,True),fill=accent);d.line((38,75,W-38,75),fill=(43,65,95),width=2)
  gap=14;left=34;cw=(W-68-4*gap)//5
  for i,(step,desc) in enumerate(zip(steps,descs)):
   x=left+i*(cw+gap);y=94;x2=x+cw;y2=H-26;on=i==active
   d.rounded_rectangle((x,y,x2,y2),17,fill=tuple(int(v*0.42) for v in (bg1 if on else bg2)),outline=tuple(min(255,int(v*0.82+45)) for v in accent) if on else tuple(min(255,int(v*0.62+65)) for v in accent),width=5 if on else 3)
   if on:
    pulse=int(4+3*(1+math.sin(active*1.4))/2);d.rounded_rectangle((x-pulse,y-pulse,x2+pulse,y2+pulse),20,outline=tuple(min(255,int(v*0.72+70)) for v in accent),width=3)
   d.ellipse((x+12,y+12,x+52,y+52),fill=accent if on else (32,55,82));d.text((x+22,y+22),str(i+1),font=ft(18,True),fill=(5,18,35))
   icon(d,(x+x2)//2,y+108,i,accent);yy=y+160
   for line in wrap(d,step,ft(15,True),cw-20)[:3]:d.text((x+10,yy),line,font=ft(15,True),fill=(248,250,255) if on else (190,210,235));yy+=21
   yy=max(yy+8,y+228)
   for line in wrap(d,desc,ft(12),cw-20)[:4]:d.text((x+10,yy),line,font=ft(12),fill=(185,207,230));yy+=18
  d.rounded_rectangle((38,H-17,W-38,H-11),3,fill=tuple(int(v*0.45) for v in bg1));d.rounded_rectangle((38,H-17,38+int((W-76)*(active+1)/5),H-11),3,fill=accent)
  frames.append(im.convert("P",palette=Image.Palette.ADAPTIVE))
 frames[0].save(OUT/(slug+".gif"),save_all=True,append_images=frames[1:],duration=1000,loop=0,disposal=2,optimize=True)
print("Generated 4 animated GIF cards successfully..")
