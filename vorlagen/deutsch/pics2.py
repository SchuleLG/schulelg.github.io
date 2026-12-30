from pics import O, ANANAS, ESEL, OMA, LUMI, svg, GLOW_DEF

SOFA = f'''
<g {O}>
  <rect x="30" y="70" width="140" height="56" rx="14" fill="#D9534F"/>
  <rect x="14" y="96" width="36" height="54" rx="12" fill="#C9443F"/>
  <rect x="150" y="96" width="36" height="54" rx="12" fill="#C9443F"/>
  <rect x="40" y="112" width="120" height="38" rx="8" fill="#E06A63"/>
  <line x1="100" y1="112" x2="100" y2="150"/>
  <line x1="30" y1="150" x2="30" y2="166"/><line x1="170" y1="150" x2="170" y2="166"/>
</g>
'''

LAMA = f'''
<g {O}>
  <path d="M60 30 L56 12 L68 24 Z" fill="#F1E3C6"/>
  <path d="M80 28 L84 10 L90 26 Z" fill="#F1E3C6"/>
  <rect x="70" y="120" width="13" height="56" rx="6" fill="#F1E3C6"/>
  <rect x="92" y="124" width="13" height="52" rx="6" fill="#F1E3C6"/>
  <rect x="128" y="124" width="13" height="52" rx="6" fill="#F1E3C6"/>
  <rect x="150" y="120" width="13" height="56" rx="6" fill="#F1E3C6"/>
  <ellipse cx="118" cy="118" rx="54" ry="30" fill="#F7EBD3"/>
  <path d="M60 116 L60 52 Q60 40 72 40 L80 40 Q90 40 90 52 L90 104 Z" fill="#F7EBD3"/>
  <ellipse cx="66" cy="44" rx="26" ry="16" fill="#F7EBD3"/>
  <ellipse cx="46" cy="50" rx="11" ry="9" fill="#EADBBB"/>
  <path d="M166 110 C176 104 180 112 174 120" fill="#F7EBD3"/>
</g>
<circle cx="66" cy="38" r="3.5" fill="#2b2b2b"/>
<path d="M40 52 q5 4 10 0" stroke="#2b2b2b" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<path d="M60 70 H90 M60 84 H90" stroke="#E07BAA" stroke-width="6"/>
'''

LIMO = f'''
<g {O}>
  <path d="M84 20 H116 V44 C116 56 132 62 132 82 V176 Q132 186 122 186 H78 Q68 186 68 176 V82 C68 62 84 56 84 44 Z" fill="#DDF1F8"/>
  <path d="M71 110 H129 V174 Q129 182 120 182 H80 Q71 182 71 174 Z" fill="#F7D33E" stroke="none"/>
  <rect x="80" y="12" width="40" height="14" rx="4" fill="#E5533D"/>
  <rect x="74" y="120" width="52" height="34" rx="6" fill="#ffffff"/>
</g>
<circle cx="92" cy="166" r="4" fill="#fff" opacity=".8"/><circle cx="108" cy="172" r="3" fill="#fff" opacity=".8"/><circle cx="114" cy="160" r="3.5" fill="#fff" opacity=".8"/>
<circle cx="100" cy="137" r="9" fill="#F7D33E" stroke="#2b2b2b" stroke-width="3"/>
'''

NASE = f'''
<g {O}>
  <ellipse cx="100" cy="104" rx="70" ry="80" fill="#F6D2B4"/>
  <path d="M100 66 C96 90 82 116 78 128 C76 138 86 144 100 144 C114 144 124 138 122 128 C118 116 104 90 100 66 Z" fill="#F0B793" stroke-width="5"/>
</g>
<circle cx="70" cy="76" r="7" fill="#2b2b2b"/><circle cx="130" cy="76" r="7" fill="#2b2b2b"/>
<path d="M76 162 Q100 176 124 162" stroke="#2b2b2b" stroke-width="4" fill="none" stroke-linecap="round"/>
<circle cx="91" cy="136" r="4" fill="#B8785A"/><circle cx="109" cy="136" r="4" fill="#B8785A"/>
'''

UFO = f'''
<g {O}>
  <path d="M60 150 L44 186 M140 150 L156 186" fill="none" stroke="#9AA6C6"/>
  <path d="M64 100 C64 60 136 60 136 100 Z" fill="#BFE4F5"/>
  <ellipse cx="100" cy="112" rx="88" ry="26" fill="#9AA6C6"/>
  <ellipse cx="100" cy="104" rx="60" ry="10" fill="#B9C3DD"/>
</g>
<circle cx="88" cy="82" r="5" fill="#2b2b2b"/><circle cx="108" cy="82" r="5" fill="#2b2b2b"/>
<path d="M88 92 q10 6 20 0" stroke="#2b2b2b" stroke-width="3" fill="none" stroke-linecap="round"/>
<g stroke="#2b2b2b" stroke-width="3"><circle cx="40" cy="116" r="6" fill="#FFD43B"/><circle cx="70" cy="124" r="6" fill="#E5533D"/><circle cx="100" cy="127" r="6" fill="#6BBF59"/><circle cx="130" cy="124" r="6" fill="#FFD43B"/><circle cx="160" cy="116" r="6" fill="#E5533D"/></g>
'''

MELONE = f'''
<g {O}>
  <path d="M14 70 A86 86 0 0 0 186 70 Z" fill="#3E9B4F"/>
  <path d="M26 70 A74 74 0 0 0 174 70 Z" fill="#DFF0C9" stroke="none"/>
  <path d="M34 70 A66 66 0 0 0 166 70 Z" fill="#EF5A5A" stroke="none"/>
  <line x1="14" y1="70" x2="186" y2="70"/>
</g>
<g fill="#2b2b2b">
  <ellipse cx="70" cy="92" rx="4" ry="6"/><ellipse cx="100" cy="100" rx="4" ry="6"/><ellipse cx="130" cy="92" rx="4" ry="6"/>
  <ellipse cx="84" cy="118" rx="4" ry="6"/><ellipse cx="116" cy="118" rx="4" ry="6"/><ellipse cx="100" cy="132" rx="4" ry="6"/>
</g>
'''

INSEL = f'''
<path d="M0 150 Q25 140 50 150 T100 150 T150 150 T200 150 V200 H0 Z" fill="#7FC4E8"/>
<g {O}>
  <path d="M30 152 C50 118 150 118 170 152 Z" fill="#F2D38A"/>
  <path d="M104 132 C102 100 108 74 116 56" fill="none" stroke="#8A5A2B" stroke-width="10"/>
  <path d="M116 56 C96 40 74 44 62 58 C82 54 98 56 116 56 Z" fill="#5DAA4B"/>
  <path d="M116 56 C136 38 160 42 170 58 C150 52 134 54 116 56 Z" fill="#5DAA4B"/>
  <path d="M116 56 C108 70 96 84 90 98 C104 86 112 72 116 56 Z" fill="#6BBF59"/>
  <path d="M116 56 C126 70 140 80 148 94 C134 84 122 72 116 56 Z" fill="#6BBF59"/>
</g>
<circle cx="112" cy="64" r="6" fill="#8A5A2B"/><circle cx="122" cy="66" r="6" fill="#8A5A2B"/>
'''

OFEN = f'''
<g {O}>
  <rect x="34" y="28" width="132" height="150" rx="10" fill="#E8E8E8"/>
  <rect x="34" y="28" width="132" height="30" rx="10" fill="#CFCFCF"/>
  <rect x="50" y="74" width="100" height="84" rx="8" fill="#3A3A3A"/>
  <rect x="58" y="82" width="84" height="54" rx="6" fill="#F2A541" stroke-width="3"/>
  <line x1="60" y1="66" x2="140" y2="66" stroke-width="6"/>
</g>
<g stroke="#2b2b2b" stroke-width="3" fill="#888"><circle cx="58" cy="43" r="7"/><circle cx="82" cy="43" r="7"/><circle cx="118" cy="43" r="7"/><circle cx="142" cy="43" r="7"/></g>
<path d="M88 130 C84 118 96 112 94 100 C104 108 112 116 108 130 Z" fill="#E5533D"/>
'''

SALAMI = f'''
<g {O}>
  <path d="M30 92 C30 70 50 64 70 64 H150 C170 64 186 78 186 100 C186 122 170 134 150 134 H70 C50 134 30 116 30 92 Z" fill="#B5473A"/>
  <ellipse cx="60" cy="150" rx="34" ry="26" fill="#C9564A"/>
  <ellipse cx="140" cy="164" rx="26" ry="20" fill="#C9564A"/>
</g>
<g fill="#F6E1D7">
  <circle cx="50" cy="144" r="4"/><circle cx="66" cy="156" r="5"/><circle cx="72" cy="140" r="3.5"/><circle cx="48" cy="160" r="3"/>
  <circle cx="134" cy="160" r="4"/><circle cx="148" cy="170" r="3"/><circle cx="146" cy="156" r="3"/>
  <circle cx="90" cy="84" r="3"/><circle cx="120" cy="100" r="3.5"/><circle cx="150" cy="86" r="3"/><circle cx="70" cy="108" r="3"/>
</g>
<path d="M30 92 C20 88 12 82 10 76" stroke="#2b2b2b" stroke-width="4" fill="none" stroke-linecap="round"/>
'''

PICS2 = {'Sofa': SOFA, 'Oma': OMA, 'Lama': LAMA, 'Ananas': ANANAS, 'Nase': NASE, 'Limo': LIMO,
         'Esel': ESEL, 'Ufo': UFO, 'Melone': MELONE, 'Insel': INSEL, 'Ofen': OFEN, 'Salami': SALAMI}
