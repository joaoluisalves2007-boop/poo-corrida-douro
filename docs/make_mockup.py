# import cairosvg
adv={3:("Eléctrico 22",8),9:("Barco Rabelo",14),10:("Funicular",15),19:("Metro D. Luís",24),22:("Vento a favor",27)}
ret={14:("Nevoeiro",10),17:("Escadas",11),25:("Maré cheia",20),28:("Greve",21)}
P1,P2=12,16
W,H=1600,1000
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, sans-serif">']
o.append('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6c58b"/><stop offset="1" stop-color="#fbe9c9"/></linearGradient>'
 '<linearGradient id="river" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f6f8f"/><stop offset="1" stop-color="#1d4a66"/></linearGradient>'
 '<filter id="sh"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-opacity=".3"/></filter></defs>')
o.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
o.append(f'<rect y="700" width="{W}" height="300" fill="url(#river)"/>')
# Dom Luis bridge arch
o.append('<path d="M60 330 Q800 40 1540 330" fill="none" stroke="#6b3e26" stroke-width="14"/>')
o.append('<path d="M60 330 Q800 80 1540 330" fill="none" stroke="#6b3e26" stroke-width="4" opacity=".6"/>')
for x in range(160,1500,110):
    t=(x-60)/1480; y=330-4*t*(1-t)*145-6
    o.append(f'<line x1="{x}" y1="{y:.0f}" x2="{x}" y2="330" stroke="#6b3e26" stroke-width="3" opacity=".7"/>')
o.append('<rect x="40" y="330" width="1520" height="16" fill="#6b3e26"/>')
# title
o.append('<text x="800" y="95" text-anchor="middle" font-size="64" font-weight="bold" fill="#5a2d14">CORRIDA DO DOURO</text>')
o.append('<text x="800" y="135" text-anchor="middle" font-size="22" fill="#5a2d14">Jogo de tabuleiro para dois jogadores · 30 casas · Porto</text>')
# board panel
o.append('<rect x="60" y="380" width="1480" height="470" rx="24" fill="#fff8ea" stroke="#6b3e26" stroke-width="5" filter="url(#sh)"/>')
cw,ch=134,118; x0,y0=130,410
def pawn(cx,cy,c,n):
    return f'<circle cx="{cx}" cy="{cy}" r="19" fill="{c}" stroke="#fff" stroke-width="3" filter="url(#sh)"/><text x="{cx}" y="{cy+7}" text-anchor="middle" font-size="20" font-weight="bold" fill="#fff">{n}</text>'
for n in range(1,31):
    r=(n-1)//10; c=(n-1)%10
    x=x0+c*cw; y=y0+r*(ch+10)
    if n in adv: f="#9ad6a2"; tag=f"▲ {adv[n][0]}"; sub=f"avança → {adv[n][1]}"
    elif n in ret: f="#eea593"; tag=f"▼ {ret[n][0]}"; sub=f"recua → {ret[n][1]}"
    elif n==30: f="#f2cf5b"; tag="META"; sub=""
    else: f="#f3e6c8"; tag=""; sub=""
    o.append(f'<rect x="{x+4}" y="{y}" width="{cw-8}" height="{ch}" rx="12" fill="{f}" stroke="#6b3e26" stroke-width="2.5"/>')
    o.append(f'<text x="{x+14}" y="{y+28}" font-size="22" font-weight="bold" fill="#5a2d14">{n}</text>')
    if tag: o.append(f'<text x="{x+cw/2}" y="{y+58}" text-anchor="middle" font-size="13" font-weight="bold" fill="#3a2a1a">{tag}</text>')
    if sub: o.append(f'<text x="{x+cw/2}" y="{y+75}" text-anchor="middle" font-size="12" fill="#3a2a1a">{sub}</text>')
    if n==P1: o.append(pawn(x+cw/2-24,y+ch-26,"#2b6cb0",1))
    if n==P2: o.append(pawn(x+cw/2+24,y+ch-26,"#d9822b",2))
# start flag
o.append('<text x="130" y="878" font-size="18" fill="#5a2d14">Início = casa 0 (fora do tabuleiro) · Chegar à casa 30 ou ultrapassá-la = vitória</text>')
# HUD
o.append('<rect x="60" y="890" width="1480" height="90" rx="16" fill="#1d4a66"/>')
o.append('<text x="90" y="930" font-size="26" font-weight="bold" fill="#fff">Vez: Jogador 2   ·   Dado: 4   ·   Ronda 5/30</text>')
o.append('<text x="90" y="962" font-size="20" fill="#cfe8f5">Jogador 2 tirou 4: 12 → 16   |   Posições (12, 16)</text>')
o.append('<rect x="1150" y="905" width="170" height="60" rx="10" fill="#fff8ea"/><text x="1235" y="943" text-anchor="middle" font-size="22" font-weight="bold" fill="#5a2d14">Dado manual</text>')
o.append('<rect x="1340" y="905" width="170" height="60" rx="10" fill="#f2cf5b"/><text x="1425" y="943" text-anchor="middle" font-size="22" font-weight="bold" fill="#5a2d14">Lançar dado</text>')
o.append('</svg>')
open('mockup.svg', 'w', encoding='utf-8').write("\n".join(o))
# cairosvg.svg2png(url='mockup.svg',write_to='mockup.png')