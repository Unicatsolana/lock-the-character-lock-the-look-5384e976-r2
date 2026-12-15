"""Lock the character, lock the look: one reusable video formula.

Deterministic, standard library only. Writes the formula to
/output/entry.txt, or to the path given as first argument.
"""

import os
import sys

ENTRY = '1 SHEET:Nia,round face,green eyes,copper bob,3 freckles L cheek,yellow coat #F2C230,blue boots #2456A6,red pack,head:body1:4.Front/3-4/side/back,6 expr,5 poses,mouths A-E-I-O-U-rest.\n2 LOCK:anchors verbatim/prompt;char-ref .8 or LoRA 25 crops;no LoRA=sheet/shot.Seed=base+shot#.\n3 SHOT:"[anchors],[action+expr],[place+props],[WS/MS/CU,lens,move],[light],flat2D" Neg:new face/hair/outfit,extra fingers,text,morph,flicker.Keyframe first.E.g.laughing leaps puddle,market dawn,MS track L>R,gold.\n4 CONTINUITY:wardrobe/props/palette fixed;open wide 2s;last frame seeds next;cut on action,keep direction+eyeline;1 change/re-roll.\n5 VOICE:1 clone/TTS bright girl,fast,lisp;same ID/settings;max12 words/shot,.30s pauses,lip-sync mouths.Voice-14LUFS,music-22 ducked6dB,amb.-28,SFX on contact.\n6 QC:freeze vs sheet face/freckles/coat/boots/ratio+voice A/B;miss=re-roll seed+1,ref+.1.Deflicker,inpaint,12>24fps,2x upscale last,1080p H264 CRF16 AAC320k.Fix:drift=ref+,flicker=motion-,lips=retime,muddy=music-3dB.'


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
