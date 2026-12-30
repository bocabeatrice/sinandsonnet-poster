"""Week 6 TikTok versions: every slide of week6.py re-rendered at 1080x1920."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import week6
from render import build, STORY

OUT = 'out/week6_tiktok'
P = {k: (p, STORY, inner, o) for k, (p, size, inner, o) in week6.P.items()}

if __name__ == '__main__':
    build(P, outdir=OUT)
    print('done ->', OUT)
