import sys
AX=480; FS=21
lanes=[('Reformation','#d9b25c','#c89b3c',165),('Science','#8fbcab','#6f9c8c',335),
       ('Republics and states','#d07a5c','#b5553a',625),('Freedom and rights','#ada0cc','#8c7bb0',790)]
# (lane, x, dotxs, row_y, anchor, labelx, year, text)
ev=[(0,351.7,[351.7],135,'middle',351.7,'1517',"Luther's 95 Theses"),
    (0,366.2,[366.2],205,'middle',366.2,'1521','Luther at Worms'),
    (1,446.0,[446.0],300,'middle',446.0,'1543','Copernicus'),
    (1,725.4,[725.4],300,'middle',725.4,'1620','Bacon, Novum Organum'),
    (1,968.5,[968.5],300,'start',980.5,'1687','Newton, Principia'),
    (1,687.3,[685.5,689.1],375,'middle',687.3,'1609–10',"Kepler; Galileo's telescope"),
    (1,870.6,[870.6],375,'start',882.6,'1660','Royal Society'),
    (2,489.6,[489.6],575,'middle',489.6,'1555','Augsburg: the ruler sets the religion'),
    (2,827.0,[827.0],665,'start',839.0,'1648','Westphalia: sovereign states'),
    (2,1291.5,[1291.5],575,'middle',1291.5,'1776','Declaration of Independence'),
    (2,583.9,[583.9],665,'middle',583.9,'1581','Dutch Republic'),
    (2,975.8,[975.8],620,'middle',975.8,'1689','Glorious Revolution'),
    (3,576.7,[576.7],755,'middle',576.7,'1579','Utrecht: freedom of conscience'),
    (3,975.8,[975.8],755,'middle',975.8,'1689','Toleration Act; Locke'),
    (3,783.5,[783.5],815,'middle',783.5,'1636','Roger Williams, Providence'),
    (3,1337.4,[1327.8,1338.7,1345.9],860,'end',1325.4,'1786–91','Virginia Statute; Rights of Man; First Amendment'),
]
o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900" font-family="Spectral, Georgia, serif">',
   '<rect width="1600" height="900" fill="#100d0a"/>',
   '<text x="40" y="66" font-size="46" font-family="IM Fell English SC, Georgia, serif" fill="#ede4d3">One Reformation</text>']
for i,yr in enumerate(range(1500,1851,50)):
    x=290+i*181.43
    o.append(f'<line x1="{x:.1f}" y1="100" x2="{x:.1f}" y2="885" stroke="#2a231b" stroke-width="1.5"/>')
    o.append(f'<text x="{x:.1f}" y="{AX+30}" font-size="22" fill="#7a6e5c" text-anchor="middle" stroke="#100d0a" stroke-width="6" paint-order="stroke">{yr}</text>')
o.append(f'<line x1="290" y1="{AX}" x2="1560" y2="{AX}" stroke="#7a6e5c" stroke-width="3"/>')
for name,lc,_,y in lanes:
    o.append(f'<text x="40" y="{y}" font-size="27" font-family="IM Fell English SC, Georgia, serif" fill="{lc}">{name}</text>')
for l,x,_,y,_,_,_,_ in ev:
    c=lanes[l][2]
    y1,y2=(y+8,AX) if y<AX else (AX+38 if abs(x-round(x/181.43)*181.43)<0 else AX,y-22)
    o.append(f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="{c}" stroke-width="1.5" opacity="0.6"/>')
for l,x,_,y,a,lx,yr,t in ev:
    o.append(f'<text x="{lx}" y="{y}" font-size="{FS}" fill="#b3a68e" text-anchor="{a}" stroke="#100d0a" stroke-width="7" paint-order="stroke" stroke-linejoin="round"><tspan font-weight="700" fill="{lanes[l][1]}">{yr}</tspan> {t}</text>')
for l,_,ds,*_ in ev:
    for d in ds:
        o.append(f'<circle cx="{d}" cy="{AX}" r="9" fill="{lanes[l][2]}" stroke="#100d0a" stroke-width="2"/>')
o.append('</svg>')
open(sys.argv[1],'w').write('\n'.join(o))
