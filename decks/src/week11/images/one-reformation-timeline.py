"""Draws one-reformation-timeline.png's SVG: python3 one-reformation-timeline.py out.svg
1500-1800 axis; three lanes (Micah, 2026-12-12). Dates as in research vault note 38."""
import sys
X0,X1,Y0,Y1=290,1560,1500,1800
def X(y): return X0+(y-Y0)*(X1-X0)/(Y1-Y0)
AX=500; FS=23
lanes=[('Reformation','#d9b25c','#c89b3c',205),('Science','#8fbcab','#6f9c8c',370),
       ('Freedom','#d07a5c','#b5553a',690)]
# (lane, leader year, dot years, row y, anchor, label x offset from leader, year text, label)
ev=[(0,1517,[1517],160,'start',-12,'1517','Luther starts the Protestant Reformation'),
    (1,1543,[1543],320,'middle',0,'1543','Copernicus'),
    (1,1620,[1620],320,'middle',0,'1620','Bacon, Novum Organum'),
    (1,1687,[1687],320,'start',12,'1687','Newton, Principia'),
    (1,1609.5,[1609,1610],405,'middle',0,'1609–10',"Kepler; Galileo's telescope"),
    (1,1660,[1660],405,'start',12,'1660','Royal Society'),
    (2,1555,[1555],605,'end',12,'1555','Augsburg: the ruler sets the religion'),
    (2,1581,[1581],605,'start',12,'1581','Dutch Republic'),
    (2,1776,[1776],605,'end',-12,'1776','Declaration of Independence'),
    (2,1689,[1689],690,'start',12,'1689','Glorious Revolution'),
    (2,1648,[1648],770,'start',12,'1648','Westphalia: sovereign states'),
]
o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900" font-family="Spectral, Georgia, serif">',
   '<rect width="1600" height="900" fill="#100d0a"/>',
   '<text x="40" y="66" font-size="46" font-family="IM Fell English SC, Georgia, serif" fill="#ede4d3">One Reformation</text>']
for yr in range(Y0,Y1+1,50):
    x=X(yr)
    o.append(f'<line x1="{x:.1f}" y1="100" x2="{x:.1f}" y2="850" stroke="#2a231b" stroke-width="1.5"/>')
    o.append(f'<text x="{x:.1f}" y="{AX+32}" font-size="23" fill="#7a6e5c" text-anchor="middle" stroke="#100d0a" stroke-width="6" paint-order="stroke">{yr}</text>')
o.append(f'<line x1="{X0}" y1="{AX}" x2="{X1}" y2="{AX}" stroke="#7a6e5c" stroke-width="3"/>')
for name,lc,_,y in lanes:
    o.append(f'<text x="40" y="{y}" font-size="29" font-family="IM Fell English SC, Georgia, serif" fill="{lc}">{name}</text>')
for l,yr,_,y,*_ in ev:
    x=X(yr); y1,y2=(y+8,AX) if y<AX else (AX,y-24)
    o.append(f'<line x1="{x:.1f}" y1="{y1}" x2="{x:.1f}" y2="{y2}" stroke="{lanes[l][2]}" stroke-width="1.5" opacity="0.6"/>')
for l,yr,_,y,a,dx,ys,t in ev:
    o.append(f'<text x="{X(yr)+dx:.1f}" y="{y}" font-size="{FS}" fill="#b3a68e" text-anchor="{a}" stroke="#100d0a" stroke-width="7" paint-order="stroke" stroke-linejoin="round"><tspan font-weight="700" fill="{lanes[l][1]}">{ys}</tspan> {t}</text>')
for l,_,ds,*_ in ev:
    for d in ds:
        o.append(f'<circle cx="{X(d):.1f}" cy="{AX}" r="10" fill="{lanes[l][2]}" stroke="#100d0a" stroke-width="2"/>')
o.append('</svg>')
open(sys.argv[1],'w').write('\n'.join(o))
