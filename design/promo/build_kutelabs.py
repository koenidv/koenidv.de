"""Builds public/images/kutelabs.webp (2000x1300): Boozle standing on a program made of blocks.

  python3 design/promo/build_kutelabs.py      needs Google Chrome and cwebp

raw/kutelabs-blocks.png is the program on kutelabs' landing page, captured without its background.
raw/kutelabs-boozle.svg is kutelabs/app/src/assets/characters/wave.svg.
The homepage crops to a square, 2:1 or even 3:1, so Boozle is in the middle and the blocks run off the bottom.
"""
import os, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'public', 'images')
CHROME = os.environ.get('CHROME', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')

html = f'''<!doctype html><meta charset="utf-8"><style>
*{{margin:0;box-sizing:border-box}} body{{width:2000px;height:1300px;overflow:hidden;position:relative;background:#d9c7ff}}
.studs{{position:absolute;inset:0}}
.blocks{{position:absolute;left:420px;top:745px;width:1160px}}
.boozle{{position:absolute;left:770px;top:270px;width:480px;height:480px}}
</style>
<svg class="studs" width="2000" height="1300"><defs><pattern id="s" width="50" height="50" patternUnits="userSpaceOnUse">
<circle cx="26.5" cy="27" r="10" fill="#a98be6"/><circle cx="25" cy="25" r="10" fill="#d9c7ff"/><circle cx="25" cy="25" r="9.5" fill="#e3d5ff"/>
</pattern></defs><rect width="2000" height="1300" fill="url(#s)"/></svg>
<img class="boozle" src="file://{HERE}/raw/kutelabs-boozle.svg"><img class="blocks" src="file://{HERE}/raw/kutelabs-blocks.png">'''
with tempfile.TemporaryDirectory() as t:
    open(f'{t}/p.html', 'w').write(html)
    subprocess.run([CHROME, '--headless=new', f'--user-data-dir={t}/c', '--hide-scrollbars', '--allow-file-access-from-files',
                    '--window-size=2000,1300', f'--screenshot={t}/p.png', f'file://{t}/p.html'], check=True, capture_output=True, timeout=240)
    subprocess.run(['cwebp', '-quiet', '-q', '88', '-m', '6', '-sharp_yuv', f'{t}/p.png', '-o', f'{OUT}/kutelabs.webp'], check=True)
