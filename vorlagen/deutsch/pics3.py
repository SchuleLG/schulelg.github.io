from pics import O

SONNE = f'''
<g stroke="#2b2b2b" stroke-width="4" stroke-linecap="round">
''' + ''.join(f'<line x1="100" y1="22" x2="100" y2="42" transform="rotate({a} 100 100)"/>' for a in range(0, 360, 30)) + f'''
</g>
<circle cx="100" cy="100" r="48" fill="#FFD43B" {O}/>
<circle cx="84" cy="92" r="5" fill="#2b2b2b"/><circle cx="116" cy="92" r="5" fill="#2b2b2b"/>
<path d="M80 112 Q100 130 120 112" stroke="#2b2b2b" stroke-width="4" fill="none" stroke-linecap="round"/>
<g stroke="#F5B800" stroke-width="10" stroke-linecap="round">''' + ''.join(f'<line x1="100" y1="26" x2="100" y2="38" transform="rotate({a} 100 100)"/>' for a in range(0, 360, 30)) + '''</g>
'''

BANANE = f'''
<g {O}>
  <path d="M34 70 C40 140 120 172 172 128 C178 122 176 114 168 116 C120 140 70 120 54 66 C52 58 36 60 34 70 Z" fill="#F7D33E"/>
  <path d="M52 64 L46 44 L56 42 L60 62" fill="#8A6A2B"/>
  <path d="M60 86 C76 118 112 132 150 124" fill="none" stroke="#D9AE1F" stroke-width="3"/>
</g>
'''

TOMATE = f'''
<g {O}>
  <ellipse cx="100" cy="116" rx="66" ry="58" fill="#E5533D"/>
  <path d="M100 62 L86 50 L98 54 L100 40 L104 54 L116 48 L106 62 L122 66 L104 68 L100 80 L96 68 L78 66 Z" fill="#5DAA4B"/>
  <path d="M100 40 C100 30 104 24 110 22" fill="none" stroke="#3E9B4F" stroke-width="5"/>
</g>
<ellipse cx="74" cy="96" rx="12" ry="8" fill="#fff" opacity=".45" transform="rotate(-30 74 96)"/>
'''

KAMEL = f'''
<g {O}>
  <rect x="62" y="120" width="12" height="58" rx="5" fill="#D6A85C"/>
  <rect x="86" y="122" width="12" height="56" rx="5" fill="#D6A85C"/>
  <rect x="122" y="122" width="12" height="56" rx="5" fill="#D6A85C"/>
  <rect x="144" y="120" width="12" height="58" rx="5" fill="#D6A85C"/>
  <path d="M52 124 C52 100 70 96 80 82 C90 64 104 64 112 84 C118 96 128 66 140 66 C156 66 160 100 166 124 Z" fill="#E2B86E"/>
  <path d="M60 116 C46 100 42 70 40 54 L56 52 C58 70 64 92 72 104 Z" fill="#E2B86E"/>
  <ellipse cx="38" cy="50" rx="20" ry="12" fill="#E2B86E"/>
  <path d="M166 112 C176 118 178 132 172 140" fill="none"/>
</g>
<circle cx="36" cy="46" r="3.5" fill="#2b2b2b"/>
<path d="M18 52 q4 3 8 0" stroke="#2b2b2b" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<path d="M44 38 L50 32 L52 40" fill="#E2B86E" stroke="#2b2b2b" stroke-width="3" stroke-linejoin="round"/>
'''

# Arbeitssymbole (eigene Gestaltung), viewBox 0 0 48 48
SYM = {
 'lesen': '<g fill="none" stroke="#2b2b2b" stroke-width="3.5" stroke-linecap="round"><circle cx="14" cy="26" r="9"/><circle cx="34" cy="26" r="9"/><path d="M23 25 Q24 22 25 25"/><path d="M5 24 L2 18 M43 24 L46 18"/></g>',
 'markieren': '<g stroke="#2b2b2b" stroke-width="3" stroke-linejoin="round"><path d="M30 6 L42 18 L22 38 L10 26 Z" fill="#FFD43B"/><path d="M10 26 L6 40 L22 38" fill="#fff"/><path d="M6 40 L4 44 L10 42" fill="#2b2b2b"/></g>',
 'schreiben': '<g stroke="#2b2b2b" stroke-width="3" stroke-linejoin="round"><path d="M32 6 L42 16 L16 42 L6 42 L6 32 Z" fill="#9AC2E6"/><path d="M6 32 L16 42" /><path d="M28 10 L38 20"/></g>',
 'hoeren': '<g fill="none" stroke="#2b2b2b" stroke-width="3.5" stroke-linecap="round"><path d="M16 18 C16 8 34 6 36 18 C37 26 30 28 28 34 C26 40 20 42 16 38"/><path d="M22 20 C22 15 30 15 30 21 C30 25 25 25 25 29"/></g><g stroke="#F5B800" stroke-width="3" stroke-linecap="round"><path d="M40 12 L44 9 M42 20 L46 20 M40 28 L44 31"/></g>',
 'verbinden': '<g stroke="#2b2b2b" stroke-width="3.5" stroke-linecap="round" fill="#2b2b2b"><circle cx="8" cy="12" r="4"/><circle cx="40" cy="36" r="4"/><path d="M8 12 C24 12 24 36 40 36" fill="none"/></g>',
}
