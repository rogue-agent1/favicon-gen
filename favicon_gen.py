#!/usr/bin/env python3
"""favicon_gen - Generate simple SVG favicons with text/emoji."""
import sys

def gen_svg(text='?', bg='#4a90d9', fg='#ffffff', size=64, shape='circle'):
    font_size = size * 0.55 if len(text) <= 2 else size * 0.35
    if shape == 'circle':
        bg_el = f'<circle cx="{size//2}" cy="{size//2}" r="{size//2}" fill="{bg}"/>'
    elif shape == 'rounded':
        r = size // 5
        bg_el = f'<rect width="{size}" height="{size}" rx="{r}" ry="{r}" fill="{bg}"/>'
    else:
        bg_el = f'<rect width="{size}" height="{size}" fill="{bg}"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">
  {bg_el}
  <text x="50%" y="50%" dominant-baseline="central" text-anchor="middle" fill="{fg}" font-family="system-ui,sans-serif" font-size="{font_size}" font-weight="bold">{text}</text>
</svg>'''

def main():
    args = sys.argv[1:]
    if '-h' in args:
        print("Usage: favicon_gen.py TEXT [--bg COLOR] [--fg COLOR] [--shape circle|rounded|square] [-o FILE]"); return
    text = args[0] if args and not args[0].startswith('-') else '?'
    bg = args[args.index('--bg')+1] if '--bg' in args else '#4a90d9'
    fg = args[args.index('--fg')+1] if '--fg' in args else '#ffffff'
    shape = args[args.index('--shape')+1] if '--shape' in args else 'circle'
    out = args[args.index('-o')+1] if '-o' in args else None
    svg = gen_svg(text, bg, fg, shape=shape)
    if out:
        with open(out, 'w') as f: f.write(svg)
        print(f"Written to {out}")
    else:
        print(svg)

if __name__ == '__main__': main()
