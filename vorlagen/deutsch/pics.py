# Eigene, einfache Zeichnungen (viewBox 0 0 200 200)
O = 'stroke="#2b2b2b" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'

ANANAS = f'''
<g {O}>
  <path d="M100 70 C90 40 70 30 60 22 C80 30 92 40 98 58 C96 34 100 18 108 8 C108 30 106 44 104 60 C112 42 126 32 146 28 C130 40 116 54 108 72 Z" fill="#5DAA4B"/>
  <ellipse cx="102" cy="128" rx="46" ry="62" fill="#F2B632"/>
</g>
<g stroke="#B9791A" stroke-width="3" fill="none" stroke-linecap="round">
  <path d="M66 96 L130 176"/><path d="M78 76 L146 160"/><path d="M60 128 L110 190"/>
  <path d="M138 96 L74 176"/><path d="M126 76 L58 160"/><path d="M144 128 L94 190"/>
</g>
<ellipse cx="102" cy="128" rx="46" ry="62" fill="none" {O}/>
'''

ESEL = f'''
<g {O}>
  <path d="M150 112 C170 120 176 140 168 150" fill="none"/>
  <path d="M166 148 l8 10 l-12 -2 z" fill="#555"/>
  <rect x="64" y="104" width="12" height="62" rx="5" fill="#A7A9AC"/>
  <rect x="88" y="108" width="12" height="58" rx="5" fill="#A7A9AC"/>
  <rect x="124" y="108" width="12" height="58" rx="5" fill="#A7A9AC"/>
  <rect x="144" y="104" width="12" height="62" rx="5" fill="#A7A9AC"/>
  <ellipse cx="110" cy="108" rx="52" ry="30" fill="#BFC1C4"/>
  <path d="M68 96 C56 80 48 66 46 58 L66 50 C74 64 80 76 86 90 Z" fill="#BFC1C4"/>
  <path d="M40 20 C30 30 34 48 46 56 C50 44 50 30 40 20 Z" fill="#BFC1C4"/>
  <path d="M60 14 C54 28 56 44 64 52 C70 40 70 26 60 14 Z" fill="#BFC1C4"/>
  <ellipse cx="44" cy="68" rx="24" ry="18" transform="rotate(-25 44 68)" fill="#BFC1C4"/>
  <ellipse cx="30" cy="78" rx="12" ry="10" fill="#E3E1DC"/>
</g>
<circle cx="48" cy="60" r="4" fill="#2b2b2b"/>
<circle cx="27" cy="76" r="2.5" fill="#2b2b2b"/>
<path d="M62 54 C74 66 80 76 86 88" stroke="#555" stroke-width="7" fill="none" stroke-linecap="round"/>
'''

IGEL = f'''
<path d="M34 140 L40 112 L30 104 L48 92 L42 76 L62 74 L62 56 L82 62 L88 44 L104 56 L116 40 L124 58 L142 48 L144 68 L164 66 L158 86 L176 92 L164 106 L178 118 L162 126 L172 140 Z"
      fill="#7A5230" {O}/>
<path d="M30 142 C30 116 52 106 70 112 C80 116 84 130 82 142 Z" fill="#E7C49A" {O}/>
<path d="M30 140 C20 138 14 132 16 126 C22 124 28 126 34 130" fill="#E7C49A" {O}/>
<circle cx="15" cy="126" r="5" fill="#2b2b2b"/>
<circle cx="44" cy="122" r="4" fill="#2b2b2b"/>
<g {O} fill="#E7C49A"><ellipse cx="66" cy="146" rx="10" ry="6"/><ellipse cx="140" cy="146" rx="10" ry="6"/></g>
<line x1="28" y1="142" x2="176" y2="142" {O}/>
'''

OMA = f'''
<g {O}>
  <circle cx="100" cy="40" r="20" fill="#D8D8D8"/>
  <path d="M50 120 C44 70 64 46 100 46 C136 46 156 70 150 120 C140 104 132 92 100 90 C68 92 60 104 50 120 Z" fill="#D8D8D8"/>
  <ellipse cx="100" cy="112" rx="44" ry="50" fill="#F6D2B4"/>
  <path d="M56 100 C62 74 80 66 100 66 C120 66 138 74 144 100 C130 86 116 80 100 80 C84 80 70 86 56 100 Z" fill="#D8D8D8"/>
  <circle cx="82" cy="110" r="13" fill="#ffffff" fill-opacity="0.6"/>
  <circle cx="118" cy="110" r="13" fill="#ffffff" fill-opacity="0.6"/>
  <line x1="95" y1="110" x2="105" y2="110"/>
  <path d="M84 138 C94 148 106 148 116 138" fill="none"/>
  <path d="M58 166 C66 158 82 156 100 160 C118 156 134 158 142 166 L150 196 L50 196 Z" fill="#B565A7"/>
</g>
<circle cx="82" cy="110" r="3.5" fill="#2b2b2b"/><circle cx="118" cy="110" r="3.5" fill="#2b2b2b"/>
<circle cx="70" cy="128" r="6" fill="#F0A8A0"/><circle cx="130" cy="128" r="6" fill="#F0A8A0"/>
'''

UHU = f'''
<g {O}>
  <path d="M58 44 L66 18 L82 38 Z" fill="#8A5A34"/>
  <path d="M142 44 L134 18 L118 38 Z" fill="#8A5A34"/>
  <ellipse cx="100" cy="112" rx="56" ry="74" fill="#A86F42"/>
  <ellipse cx="100" cy="132" rx="34" ry="46" fill="#E9CFA6"/>
  <path d="M48 100 C30 130 40 166 66 176 C60 150 60 124 64 104 Z" fill="#8A5A34"/>
  <path d="M152 100 C170 130 160 166 134 176 C140 150 140 124 136 104 Z" fill="#8A5A34"/>
  <circle cx="78" cy="72" r="22" fill="#F7E3B5"/>
  <circle cx="122" cy="72" r="22" fill="#F7E3B5"/>
  <circle cx="78" cy="72" r="13" fill="#F28C1E"/>
  <circle cx="122" cy="72" r="13" fill="#F28C1E"/>
  <path d="M92 90 L100 106 L108 90 Z" fill="#3a3a3a"/>
  <path d="M80 184 l-6 10 M88 184 l0 12 M96 184 l6 10" fill="none"/>
  <path d="M104 184 l-6 10 M112 184 l0 12 M120 184 l6 10" fill="none"/>
</g>
<circle cx="78" cy="72" r="6" fill="#2b2b2b"/><circle cx="122" cy="72" r="6" fill="#2b2b2b"/>
<g stroke="#B88A55" stroke-width="3" fill="none" stroke-linecap="round">
  <path d="M86 126 q6 6 12 0 q6 6 12 0"/><path d="M80 144 q6 6 12 0 q6 6 12 0 q6 6 12 0"/><path d="M86 162 q6 6 12 0 q6 6 12 0"/>
</g>
'''

# Leuchter-Symbol (eigene Gestaltung): leuchtender Kreis mit Strahlen
def leuchter(cx=100, cy=100, r=60, glow=True):
    rays = ''.join(
        f'<rect x="{cx-5}" y="{cy-r-26}" width="10" height="20" rx="5" fill="#F5B800" transform="rotate({a} {cx} {cy})"/>'
        for a in range(0, 360, 30))
    g = (f'<circle cx="{cx}" cy="{cy}" r="{r+34}" fill="url(#glow)"/>' if glow else '')
    return g + rays + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFD43B" stroke="#F5B800" stroke-width="5"/>'

GLOW_DEF = '''<defs><radialGradient id="glow"><stop offset="0" stop-color="#FFE680" stop-opacity="0.9"/>
<stop offset="0.6" stop-color="#FFE680" stop-opacity="0.35"/><stop offset="1" stop-color="#FFE680" stop-opacity="0"/></radialGradient></defs>'''

# Glühwürmchen Lumi (Leitfigur der Tafelseite)
LUMI = f'''
<circle cx="66" cy="132" r="56" fill="url(#glow)"/>
<g {O}>
  <path d="M100 60 C96 40 84 28 72 24" fill="none"/>
  <path d="M120 60 C126 40 140 30 152 28" fill="none"/>
  <ellipse cx="96" cy="82" rx="34" ry="22" transform="rotate(-30 96 82)" fill="#E6F2FF" fill-opacity="0.85"/>
  <ellipse cx="128" cy="78" rx="34" ry="20" transform="rotate(25 128 78)" fill="#E6F2FF" fill-opacity="0.85"/>
  <ellipse cx="70" cy="128" rx="34" ry="30" fill="#FFD43B"/>
  <ellipse cx="104" cy="112" rx="34" ry="30" fill="#6BBF59"/>
  <circle cx="138" cy="84" r="28" fill="#7FCC6B"/>
</g>
<circle cx="72" cy="24" r="6" fill="#2b2b2b"/><circle cx="152" cy="28" r="6" fill="#2b2b2b"/>
<circle cx="130" cy="80" r="6" fill="#2b2b2b"/><circle cx="150" cy="80" r="6" fill="#2b2b2b"/>
<circle cx="132" cy="78" r="2" fill="#fff"/><circle cx="152" cy="78" r="2" fill="#fff"/>
<path d="M130 94 C136 102 146 102 152 94" stroke="#2b2b2b" stroke-width="4" fill="none" stroke-linecap="round"/>
'''

PICS = dict(A=ANANAS, E=ESEL, I=IGEL, O=OMA, U=UHU)


def svg(inner, vb='0 0 200 200', extra=''):
    return f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" {extra}>{GLOW_DEF}{inner}</svg>'
