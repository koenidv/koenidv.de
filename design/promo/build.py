"""Builds public/images/{pantry,spheres}.webp (2000x1300): three phones on a pixel-art background.

  python3 design/promo/build.py      needs Google Chrome and cwebp

raw/<app>-<screen>.png are 1320x2868 iOS-sized captures scaled to 880 wide, without the Dynamic Island.
  pantry   pantrylist/design/store/raw/ios (see SCREENSHOTS.md there)
  spheres  web build at 440x880 @3x with the account from design/play-store/seed_demo_account.py,
           plus 56pt status bar and 20pt home indicator area (the status bar is drawn here)
"""
import os, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'public', 'images')
CHROME = os.environ.get('CHROME', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
APPS = {  # left, centre, right screen; colour of the phones' shadow; draw a status bar?
    'pantry': (('scan', 'home', 'recipes'), '110,60,20', False),
    'spheres': (('map', 'radar', 'profile'), '70,40,140', True),
}
STATUS = '''<svg class="status" viewBox="0 0 440 56"><text x="86" y="39" text-anchor="middle" font-family="-apple-system,Inter,sans-serif" font-weight="600" font-size="17">9:41</text>
<g transform="translate(334 26)"><rect x="0" y="8" width="3.2" height="5"/><rect x="5" y="5.5" width="3.2" height="7.5"/><rect x="10" y="3" width="3.2" height="10"/><rect x="15" y="0" width="3.2" height="13"/>
<rect x="27.5" y=".5" width="24" height="12" rx="3.8" fill="none" stroke="#000" stroke-opacity=".4"/><rect x="29" y="2" width="21" height="9" rx="2.5"/><path d="M53 4.5v4a2.2 2.2 0 0 0 0-4" opacity=".45"/></g></svg>'''


def phone(app, screen, cls, status):
    return (f'<div class="phone {cls}"><div class="screen"><img src="file://{HERE}/raw/{app}-{screen}.png">'
            f'{STATUS if status else ""}<i></i></div></div>')


for app, (screens, shadow, status) in APPS.items():
    html = f'''<!doctype html><meta charset="utf-8"><style>
*{{margin:0;box-sizing:border-box}} body{{width:2000px;height:1300px;overflow:hidden;position:relative}}
.bg{{position:absolute;inset:0;width:2000px;height:1300px;image-rendering:pixelated;opacity:.82}} body{{background:#fff}}
.phone{{--w:440px;position:absolute;width:var(--w);padding:calc(var(--w)*.03);background:#111016;border-radius:calc(var(--w)*.155);
 box-shadow:inset 0 0 0 2px #3a3842,0 40px 70px rgba({shadow},.38),0 8px 20px rgba({shadow},.25)}}
.screen{{position:relative;overflow:hidden;border-radius:calc(var(--w)*.127);aspect-ratio:1320/2868;background:#fff}}
.screen img,.status{{position:absolute;left:0;top:0;width:100%;display:block}}
.screen i{{position:absolute;left:50%;top:1.45%;width:28.5%;height:3.85%;transform:translateX(-50%);background:#000;border-radius:99px}}
.l{{--w:384px;left:392px;top:262px;transform:rotate(-7deg)}} .r{{--w:384px;right:392px;top:262px;transform:rotate(7deg)}}
.c{{left:780px;top:165px}}
</style><img class="bg" src="file://{HERE}/raw/{app}-bg.png">''' + ''.join(
        phone(app, s, c, status) for s, c in ((screens[0], 'l'), (screens[2], 'r'), (screens[1], 'c')))
    with tempfile.TemporaryDirectory() as t:
        open(f'{t}/p.html', 'w').write(html)
        subprocess.run([CHROME, '--headless=new', f'--user-data-dir={t}/c', '--hide-scrollbars', '--allow-file-access-from-files',
                        '--window-size=2000,1300', f'--screenshot={t}/p.png', f'file://{t}/p.html'], check=True, capture_output=True, timeout=240)
        subprocess.run(['cwebp', '-quiet', '-q', '88', '-m', '6', '-sharp_yuv', f'{t}/p.png', '-o', f'{OUT}/{app}.webp'], check=True)
    print(app)
