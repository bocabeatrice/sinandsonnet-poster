"""Week 2 TikTok versions: every slide of week2.py re-rendered at 1080x1920.

Instagram/Facebook post the 4:5 feed images automatically; TikTok is posted
by hand, so these tall versions are what go on Sharon's weekly page.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import week2
from render import build, STORY

OUT = 'out/week2_tiktok'
P = {k: (p, STORY, inner, o) for k, (p, size, inner, o) in week2.P.items()}

if __name__ == '__main__':
    build(P, outdir=OUT)
    print('done ->', OUT)
