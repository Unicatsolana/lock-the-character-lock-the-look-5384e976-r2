# Lock the Character, Lock the Look — 8 kandidat

Bounty: u-jackxyz72-lock-the-character-lock-the-look-5384e976, tutup
2026-12-15T12:00Z (19:00 WIB), paid 1/17.961. Batas entry 1.000 char,
bahasa Inggris. Kriteria judge (urutan): konsistensi karakter, sound +
lip-sync, kualitas visual, reusability, clarity — untuk kreator pemula.
Entry lama (998 char): formula Pip padat, tapi tanpa hex palette, tanpa
contoh shot terisi, tanpa fallback kalau tool tidak punya LoRA, mouth
sheet tidak disebut, batas kata dialog tidak ada, ducking tidak
dikuantifikasi, kenaikan ref saat re-roll tidak berangka.

## C1 — worked-example pipeline (996 char) — DIPILIH

```
1 SHEET:Nia,round face,green eyes,copper bob,3 freckles L cheek,yellow coat #F2C230,blue boots #2456A6,red pack,head:body1:4.Front/3-4/side/back,6 expr,5 poses,mouths A-E-I-O-U-rest.
2 LOCK:anchors verbatim/prompt;char-ref .8 or LoRA 25 crops;no LoRA=sheet/shot.Seed=base+shot#.
3 SHOT:"[anchors],[action+expr],[place+props],[WS/MS/CU,lens,move],[light],flat2D" Neg:new face/hair/outfit,extra fingers,text,morph,flicker.Keyframe first.E.g.laughing leaps puddle,market dawn,MS track L>R,gold.
4 CONTINUITY:wardrobe/props/palette fixed;open wide;last frame seeds next;cut on action,keep direction+eyeline;1 change/re-roll.
5 VOICE:1 clone/TTS bright girl,fast,lisp;same ID/settings;max12 words/shot,.3s pauses,lip-sync mouths.Voice-14LUFS,music-22 ducked6dB,amb.-28,SFX on contact.
6 QC:freeze vs sheet face/freckles/coat/boots/ratio+voice A/B;miss=re-roll seed+1,ref+.1.Deflicker,inpaint,12>24fps,2x upscale last,1080p H264 CRF16 AAC320k.Fix:drift=ref+,flicker=motion-,lips=retime,muddy=music-3dB.
```

## C2 — pass/fail QC gate (907 char)

```
PASS/FAIL: no shot ships unless it passes all 5 checks.
CHAR: Pip,round face,amber eyes,teal bob,star clip left,freckles left,mustard top,red scarf,head:body1:3.5. Sheet 4 views/7 expr/4 poses/mouth shapes. LoRA 25 crops or char-ref .8; anchors verbatim; seed=base+shot#.
PROMPT: [anchors]+[action+expr]+[place+props]+[WS/MS/CU,move]+[light]+flat 2D. Neg: new face/hair/outfit,6 fingers,text,morph,flicker.
CONT: wardrobe/props/palette fixed; last frame seeds next; cut on action; match eyeline+direction; 1 change/re-roll.
SOUND: 1 voice (bright,fast,lisp),same clone,12 words max/shot,.3s pauses,lip-sync phonemes,-14 LUFS; music -22 ducked,amb. -28,SFX on contact.
QC GATE: freeze vs sheet: face? clip side? outfit? proportions? voice A/B vs sample? 5/5 or re-roll seed+1/ref up. Deflicker,inpaint,12>24fps,2x upscale,1080p H264 CRF16 AAC 320k.
Fix:drift=ref+,flicker=motion-,lips=retime,muddy=music-3dB.
```

## C3 — voice-first (963 char)

```
VOICE FIRST.
1 VOICE LOCK: one actor/clone,bright young,fast,slight lisp; 60s sample; same voice ID/pitch/speed every line. Max 12 words/shot,.3s pauses,one session. Lip-sync to mouth sheet A-E-I-O-U-M-rest,check at 0.5x. Voice -14 LUFS,music -22 ducked 6dB,amb. -28,SFX on contact frame.
2 CHAR: Nia,round face,green eyes,copper bob,3 freckles left,yellow coat,blue boots,red pack,1:4. Sheet 4 views/6 expr/5 poses; anchors verbatim; char-ref .8/LoRA 25 crops; seed=base+shot#.
3 SHOT: [anchors],[action+expr],[place+props],[WS/MS/CU+move],[light],flat 2D. Neg: new face/hair/outfit,6 fingers,text,morph,flicker. Keyframe,animate 3-5s.
4 CONT: wardrobe/props/palette fixed; last frame seeds next; cut on action,match eyeline/direction; 1 change/re-roll.
5 FINISH: freeze vs sheet face/freckles/coat/proportions,voice A/B; fail=re-roll seed+1. Deflicker,inpaint,12>24fps,2x upscale last,1080p H264 CRF16 AAC 320k.
Fix:lips=retime audio,drift=ref+,flicker=motion-.
```

## C4 — chain every shot (950 char)

```
CHAIN SHOTS.
CHAR: Milo,square jaw,brown curls,blue eyes,green hoodie #2E7D5B,orange cap backwards,white sneakers,head:body1:4.5. Sheet front/3-4/side/back,7 expr,5 poses,mouths A-E-I-O-U. Anchors verbatim; char-ref .8/LoRA 25 crops; seed=base+shot#.
SHOT: [anchors],[one action+expr],[place+props],[WS/MS/CU,move],[light],flat 2D. Neg: new face/hair/outfit,6 fingers,text,morph,flicker.
CHAIN: open wide; last frame of shot N=image ref for N+1; cut mid-action; never cross screen direction; eyelines match; cap/hoodie/props/palette identical; reuse bg plate; 1 change/re-roll.
SOUND: one voice (warm boy,quick,slight rasp),same clone,12 words/shot,.3s pauses,lip-sync phonemes,-14 LUFS; music -22 ducked,amb. -28,SFX on contact.
QC: freeze vs sheet face/cap/hoodie/proportions,voice A/B; fail=re-roll seed+1,ref+0.1. Deflicker,inpaint,12>24fps,2x upscale last,1080p H264 CRF16 AAC 320k.
Fix:jump=fix direction,drift=ref+,flicker=motion-,lips=retime.
```

## C5 — any-tool lock ladder (975 char)

```
ANY TOOL:never skip a lock level you have.
A LoRA:25 crops,fixed wt.B char-ref:sheet/shot,.8.C seed-only:seed family+anchors verbatim+keyframe,more re-rolls.
CHAR: Suki,heart face,violet eyes,black twin-tails,star earring right,pink jacket #E86A92,white skirt,black boots,head:body1:4. Sheet 4 views/7 expr/5 poses/mouth shapes. Palette/wardrobe fixed.
SHOT: [anchors],[action+expr],[place+props],[WS/MS/CU+move],[light],flat 2D. Neg: new face/hair/outfit,6 fingers,text,morph,flicker. Seed=base+shot#.
CONT: last frame seeds next; cut on action; match eyeline/direction; open wide; 1 change/re-roll.
SOUND: one voice (bright,fast,soft lisp),same clone,12 words/shot,.3s pauses,lip-sync phonemes,-14 LUFS; music -22 ducked,amb. -28,SFX on contact.
QC: freeze vs sheet face/earring/jacket/proportions,voice A/B; fail=re-roll seed+1 or level up. Deflicker,inpaint,12>24fps,2x upscale last,1080p H264 CRF16 AAC 320k.
Fix:drift=level+,flicker=motion-,lips=retime,muddy=music-3dB.
```

## C6 — 60-second storyboard (980 char)

```
60s SHORT:6 shots x10s.
CHAR: Nia,9,round face,green eyes,copper bob,3 freckles left cheek,yellow coat #F2C230,blue boots,red pack,head:body1:4. Sheet 4 views/6 expr/5 poses/mouths A-E-I-O-U. Anchors verbatim; char-ref .8/LoRA 25 crops; seed=base+shot#.
SHOTS: 1 WS home,rain starts. 2 MS coat+backpack grab. 3 tracking street,puddles. 4 CU wind,laugh. 5 MS cat under awning. 6 WS rainbow,home. Each: [anchors],[action+expr],[place+props],[camera+move],[light],flat 2D. Neg: new face/hair/outfit,6 fingers,text,morph,flicker.
CONT: wardrobe/props/palette fixed; last frame seeds next; cut on action; same direction; 1 change/re-roll.
SOUND: one voice (bright,fast,lisp),same clone,1 line/shot max12 words,.3s pauses,lip-sync phonemes,-14 LUFS; rain -28,music -22 ducked,splash on foot contact.
QC: freeze vs sheet/shot,voice A/B; fail=re-roll seed+1. Deflicker,inpaint,12>24fps,2x upscale last,1080p H264 CRF16 AAC 320k.
Fix:drift=ref+,flicker=motion-,lips=retime,muddy=music-3dB.
```

## C7 — drift repair manual (994 char)

```
DRIFT IS THE ENEMY: repair-manual formula.
LOCK: Ren,long face,grey eyes,silver undercut,scar left brow,navy coat #22304A,red gloves,brown boots,head:body1:5. Sheet front/3-4/side/back,7 expr,5 poses,mouth shapes. Scar/gloves=drift alarm: side flips,reject. Anchors verbatim; char-ref .8/LoRA 25 crops; seed=base+shot#.
SHOT: [anchors],[action+expr],[place+props],[WS/MS/CU+move],[light],flat 2D. Neg: new face/hair/outfit,6 fingers,text,morph,flicker,extra limbs. Approve keyframe still first,animate 3-5s,low face motion.
CONT: wardrobe/props/palette/background plate fixed; last frame seeds next; cut on action; match eyeline/direction; 1 change/re-roll.
SOUND: one voice (low,calm,dry),same clone,12 words/shot,.3s pauses,lip-sync phonemes,-14 LUFS; music -22 ducked,amb. -28,SFX on contact.
REPAIR: drift=ref+0.1,seed+1; hands=inpaint; flicker=deflicker+less motion; colour=match palette; lips=retime audio. QC freeze vs sheet,voice A/B. 12>24fps,2x upscale last,1080p H264 CRF16 AAC 320k.
```

## C8 — sheet is the contract (937 char)

```
SHEET=CONTRACT.
Nia:round face,green eyes,copper bob,3 freckles left cheek,yellow coat #F2C230,blue boots #2456A6,red pack #C63A32,head:body1:4,flat2D.
SHEET(white bg):front/3-4/side/back;7 expr;5 poses;mouths A-E-I-O-U-M-rest;hex swatches. LoRA 25 crops or char-ref .8/shot.Anchors verbatim,never paraphrase.Seed=base+shot#.
SHOT:[anchors],[action+expr from sheet],[place+props],[WS/MS/CU+move],[light],flat2D.Neg:new face/hair/outfit,6 fingers,text,morph,flicker.
CONT:wardrobe/props/palette fixed;last frame seeds next;cut on action;match eyeline+direction;1 change/re-roll.
SOUND:1 voice(bright girl,fast,lisp),same clone,max12 words/shot,.3s pauses,lip-sync mouth row,-14LUFS;music-22 ducked,amb.-28,SFX on contact.
QC:overlay freeze on sheet ratio;face/freckles/coat/boots;voice A/B;fail=re-roll seed+1.Deflicker,inpaint,12>24fps,2x upscale last,1080p H264 CRF16 AAC320k.
Fix:drift=ref+,flicker=motion-,lips=retime,muddy=music-3dB.
```

## Penilaian pairwise

Sumbu: kekonkretan, kelengkapan workflow (sheet/template/continuity/
sound/QC/troubleshooting), memorability, langsung pakai. Judge menimbang
karakter > sound > visual > reusability/clarity.

Lawan entry lama: C1–C8 semua menang — semua menambah minimal dua hal
berangka yang lama tidak punya (hex, mouth sheet, batas 12 kata,
fallback, contoh, gate 5/5, storyboard, alarm asimetri). Paling tipis
C2 (karakter sama Pip, tanpa hex/contoh); paling jelas C1.

Antar kandidat (menang-kalah ringkas):
- C1 vs semua: menang. Satu-satunya yang menggabungkan hex palette,
  mouth sheet A-E-I-O-U-rest, anchors verbatim, fallback no-LoRA,
  template + contoh shot terisi, batas 12 kata, ducking 6dB, dan
  ref+.1 terkuantifikasi dalam 996 char. Workflow 6 langkah urut.
- C6 memorability tertinggi (storyboard 6 shot konkret) tapi reusability
  kalah: cerita terkunci, slot lens hilang, QC paling tipis. Kalah dari
  C1/C8, menang dari C2/C3.
- C3 sound terbaik (60s sample, cek 0.5x, satu sesi) tapi karakter
  tanpa hex, tanpa contoh, troubleshooting cuma 3. Kalah dari C1/C8.
- C5 fallback terbaik (3 level lock) tapi mouth cuma "shapes", tanpa
  contoh/hex kedua. Kalah tipis dari C1, menang dari C2/C4.
- C8 sheet terkuat (hex x3, mouth row, overlay QC) tapi tanpa contoh,
  keyframe, open wide. Runner-up; kalah dari C1 di reusability.
- C7 repair terkuat (alarm scar/gloves, low face motion) tapi sound dan
  template standar, tanpa contoh. Kalah dari C1/C8.
- C4 continuity terkuat (bg plate, never cross direction) tapi sound/QC
  generik, tanpa contoh. Kalah dari C1/C5/C8.
- C2 gate 5/5 jelas tapi paling mirip entry lama, budget 907 char
  terbuang. Kalah dari semua kecuali mungkin C3 di clarity.

Urutan akhir: C1 > C8 > C5 > C6 > C7 > C4 > C3 > C2 > entry lama.

## Kenapa C1 mengalahkan entry lama

Entry lama generik di titik yang dinilai judge: palette disebut tanpa
warna berangka, template tanpa satu pun contoh terisi, lip-sync tanpa
mouth sheet, dialog tanpa batas, dan kreator tanpa LoRA tidak diberi
jalan. C1 menutup kelimanya dengan angka spesifik (hex #F2C230/#2456A6,
mouths A-E-I-O-U-rest, max12 words, ducked6dB, ref+.1, no LoRA=sheet/
shot) plus satu adegan konkret yang bisa langsung ditiru (laughing
leaps puddle, market dawn, MS track L>R, gold), sambil mempertahankan
semua yang lama sudah benar: sheet 4 view, LoRA 25 crops, char-ref .8,
seed=base+shot#, last frame seeds next, -14LUFS/-22/-28, QC freeze vs
sheet, deflicker/inpaint/12>24fps/2x upscale/CRF16, fix 4 baris.
Tidak ada kriteria judge di mana C1 kalah dari entry lama.
