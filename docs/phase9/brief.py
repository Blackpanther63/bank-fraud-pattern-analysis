"""Render the one-page decision brief with embedded Windows fonts."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
for f,n in [('Body','segoeui'),('Bold','segoeuib')]:
    fm.registerFont(TTFont(f,'C:/Windows/Fonts/'+n+'.ttf'))
w,h=A4
c=Canvas(str(Path(__file__).with_name('Executive_summary.pdf')),pagesize=A4)
c.setTitle('Bank fraud | Priorities for a small review team')
navy='#112F46'
teal='#006C65'
def box(x,y,width,height,color):
    c.setFillColor(color)
    c.rect(x,h-y-height,width,height,stroke=0,fill=1)
def line(x,y,s,size=11,font='Body',color=navy):
    assert x+fm.stringWidth(s,font,size)<w-18,s
    c.setFillColor(color)
    c.setFont(font,size)
    c.drawString(x,h-y,s)
def para(x,y,s,width,size=11,leading=15,color=navy):
    for t in simpleSplit(s,'Body',size,width):
        line(x,y,t,size,'Body',color)
        y+=leading
    return y
box(0,0,w,135,navy)
line(34,30,'BANK FRAUD     /     EXECUTIVE SUMMARY                                      PERSONAL PROJECT',10,'Bold','#95DFD1')
line(34,68,'Where to focus the next review',27,'Bold','#FFFFFF')
para(34,94,'Start with large lending cases in India. Before expanding the alert queue, measure how many false alerts the team can investigate each day.',521,12,17,'#FFFFFF')
line(34,161,'INDIA     /     FY 2025–26     •     REPORTED AMOUNTS',10,'Bold',teal)
def finding(y,num,title,body):
    box(34,y-13,3,63,'#48A799')
    line(46,y,num,11,'Bold',teal)
    line(78,y,title,13,'Bold')
    end=para(78,y+19,body,479,10.8,14.5)
    assert end<=y+78
finding(188,'01','Reported cases fell 57.36% while the amount rose 46.39%','RBI recorded 10,114 cases involving ₹48,021 crore. Mean size rose from ₹138.28 lakh to ₹474.80 lakh. Separate 314 cases classified afresh, worth ₹30,199 crore, before judging changes in new incidents.')
finding(271,'02','Advances account for 84.33% of the recovery gap','Q2460 reports ₹40,739.74 crore involved in advances and ₹2,787.90 crore recovered. Review collateral and case age on the largest outstanding amounts first. The ₹37,951.84 crore difference can change as recoveries continue.')
finding(354,'03','Maharashtra has the largest amount involved','Of ₹24,164.49 crore involved, ₹793.67 crore was recovered (3.28%). West Bengal recorded 13.20%. Compare similar cases before setting targets. The separate state and type tables cannot identify Maharashtra’s lending share.')
finding(437,'04','Closing half the peer gap implies ₹1,707.23 crore gross','The combined recovery rate was 6.07%. West Bengal led the five largest states by amount involved. Closing 25% or 100% of the gap implies ₹853.61 or ₹3,414.45 crore. Test feasibility and costs before budgeting any incremental recovery.')
box(0,511,w,145,'#EAF5F2')
line(34,536,'EUROPE     /     SEPTEMBER 2013     •     LATER TEST PERIOD',10,'Bold',teal)
finding(564,'05','The highest-precision variant still raised 1,124 false alerts','S5 caught 22 of 211 frauds in 1,146 alerts (1.92% precision). S4 caught 69 but raised 11,525 false alerts. Both are exploratory variants. Test on fresh local data under a daily review limit before considering automated action.')
line(34,687,'How to read the figures',13,'Bold')
para(34,707,'RBI counts cases by reporting year. Revised payment reporting rules limit trend comparisons. Q2460 type totals exceed state totals by ₹36.84 crore. Keep the two breakdowns separate. The European test covers 140,021 transactions and cannot establish performance in India.',525,10.4,14)
box(34,762,w-68,1,'#BAD0D0')
line(34,783,'Sources    RBI Annual Report 2025–26, VI.2–3   /   Lok Sabha Q2460 and Q2432, 3 August 2026',9,'Body')
line(34,799,'ULB and Worldline via OpenML 42397   /   Public data   /   Illustrative recovery estimates before costs',9,'Body')
c.save()
