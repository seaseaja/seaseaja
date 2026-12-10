"""Generate an animated pixel black-cat banner (SVG) for the GitHub profile README.
Sprite is traced from the profile picture."""
import sys

SPRITE = """\
......###....................
......###....................
......####...................
......####....###............
......####...#####.....###...
......####...#####....####...
......#####.##############...
......#####.##############...
......#####.##############...
......#####.##############...
......####################...
.....#############.####.###..
....##############.####.###..
....##############.####.###..
...########################..
...########################..
..#########################..
..#########################..
..########################...
..#######################....
.#########################...
.#########################...
.##########################..
######.####################..
#####....###################.
#####.....#########...######.
####......######.......######
####......######........#####
.##.......#####...........##.
..........#####..............
..........#####..............
...........###...............""".splitlines()

P = 4                      # size of one sprite pixel
W, H = 860, 236            # banner size
GROUND = 204               # y of the ground line
CW, CH = len(SPRITE[0]) * P, len(SPRITE) * P
LEFT, RIGHT = 60, W - 60 - CW


def sprite_path():
    d = []
    for y, row in enumerate(SPRITE):
        x = 0
        while x < len(row):
            if row[x] == "#":
                s = x
                while x < len(row) and row[x] == "#":
                    x += 1
                d.append(f"M{s*P} {y*P}h{(x-s)*P}v{P}h{-(x-s)*P}z")
            else:
                x += 1
    return "".join(d)


def sparkle(x, y, delay, c="#f4b942"):
    # little 4-point pixel star
    return (f'<g class="tw" style="animation-delay:{delay}s" fill="{c}">'
            f'<rect x="{x}" y="{y-4}" width="4" height="12"/>'
            f'<rect x="{x-4}" y="{y}" width="12" height="4"/></g>')


paw = lambda x, y: (f'<g fill="#d9cfc0"><rect x="{x}" y="{y}" width="6" height="6"/>'
                    f'<rect x="{x-5}" y="{y-6}" width="3" height="3"/><rect x="{x}" y="{y-8}" width="3" height="3"/>'
                    f'<rect x="{x+5}" y="{y-8}" width="3" height="3"/><rect x="{x+10}" y="{y-6}" width="3" height="3"/></g>')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="A pixel black cat hopping back and forth">
<style>
  .run  {{ animation: run 12s linear infinite; }}
  .face {{ transform-box: fill-box; transform-origin: 50% 50%; animation: face 12s steps(1) infinite; }}
  .hop  {{ transform-box: fill-box; transform-origin: 50% 100%; animation: hop .8s cubic-bezier(.3,0,.4,1) infinite; }}
  .shadow {{ transform-box: fill-box; transform-origin: 50% 50%; animation: shadow .8s cubic-bezier(.3,0,.4,1) infinite; }}
  .blink {{ animation: blink 4s steps(1) infinite; }}
  .tw   {{ animation: tw 2.4s steps(1) infinite; opacity: 0; }}
  @keyframes run {{
    0%   {{ transform: translateX({LEFT}px); }}
    45%  {{ transform: translateX({RIGHT}px); }}
    50%  {{ transform: translateX({RIGHT}px); }}
    95%  {{ transform: translateX({LEFT}px); }}
    100% {{ transform: translateX({LEFT}px); }}
  }}
  @keyframes face {{ 0% {{ transform: scaleX(1); }} 47.5% {{ transform: scaleX(-1); }} 97.5% {{ transform: scaleX(1); }} }}
  @keyframes hop {{
    0%   {{ transform: translateY(0) scale(1.12, .84); }}
    15%  {{ transform: translateY(-6px) scale(.94, 1.08); }}
    50%  {{ transform: translateY(-44px) scale(1, 1); }}
    82%  {{ transform: translateY(-4px) scale(.96, 1.05); }}
    100% {{ transform: translateY(0) scale(1.12, .84); }}
  }}
  @keyframes shadow {{
    0%, 100% {{ transform: scale(1); opacity: .35; }}
    50%      {{ transform: scale(.55); opacity: .15; }}
  }}
  @keyframes blink {{ 0% {{ opacity: 0; }} 92% {{ opacity: 1; }} 96% {{ opacity: 0; }} }}
  @keyframes tw {{ 0% {{ opacity: 0; }} 50% {{ opacity: 1; }} }}
  @media (prefers-reduced-motion: reduce) {{
    .run, .face, .hop, .shadow, .blink, .tw {{ animation: none; }}
    .run {{ transform: translateX({(LEFT+RIGHT)//2}px); }}
    .tw {{ opacity: 1; }}
  }}
</style>
<rect width="{W}" height="{H}" rx="18" fill="#f7f1e6"/>
<g fill="#e6dccb">
  <rect x="24" y="{GROUND}" width="{W-48}" height="4"/>
  {"".join(f'<rect x="{x}" y="{GROUND+12}" width="{w}" height="4"/>' for x, w in [(70,24),(190,12),(330,32),(520,16),(640,28),(780,12)])}
</g>
{paw(150, 224)}{paw(420, 228)}{paw(700, 224)}
{sparkle(110, 46, 0)}{sparkle(300, 30, .6, "#e88aa0")}{sparkle(560, 52, 1.2)}{sparkle(760, 34, 1.8, "#8ab6e8")}{sparkle(430, 70, .9, "#8ab6e8")}
<g class="run">
  <ellipse class="shadow" cx="{CW//2}" cy="{GROUND-2}" rx="{CW//2 - 10}" ry="6" fill="#2b2420"/>
  <g transform="translate(0 {GROUND - CH})">
    <g class="face">
      <g class="hop">
        <path d="{sprite_path()}" fill="#141414"/>
        <g class="blink" fill="#141414">
          <rect x="{18*P}" y="{11*P}" width="{P}" height="{3*P}"/>
          <rect x="{23*P}" y="{11*P}" width="{P}" height="{3*P}"/>
        </g>
      </g>
    </g>
  </g>
</g>
</svg>
'''

out = sys.argv[1] if len(sys.argv) > 1 else "cat.svg"
open(out, "w", encoding="utf-8").write(svg)
print("wrote", out)
