A=../assets/snd; K=../assets/kr; rm -f snd/*
while read n s d; do src=$(find $A $K -name "$s" | head -1); [ -z "$src" ] && echo MISS $s && continue; ffmpeg -nostdin -v error -y -i "$src" -ac 1 -ar 32000 -af "silenceremove=start_periods=1:start_threshold=-45dB,volume=0.95" -t 0$d -b:a 48k -write_xing 0 -id3v2_version 0 snd/$n.mp3; done <<'E'
sw1 knife_slice.ogg .4
sw2 knife_slice_2.ogg .4
sw3 draw_knife_2.ogg .4
hit1 impactPunch_heavy_000.ogg .5
hit2 impactPunch_heavy_002.ogg .5
hit3 impactPunch_medium_001.ogg .5
crit1 impactMetal_heavy_000.ogg .7
crit2 impactMetal_heavy_002.ogg .7
boom impactPlate_heavy_003.ogg .8
stone impactMining_002.ogg .7
glass1 impactGlass_heavy_001.ogg .8
glass2 impactGlass_medium_002.ogg .7
bell impactBell_heavy_002.ogg .99
coin handle_coins.ogg .5
g1 footstep_grass_000.ogg .3
g2 footstep_grass_002.ogg .3
g3 footstep_grass_003.ogg .3
c1 footstep_concrete_000.ogg .3
c2 footstep_concrete_001.ogg .3
c3 footstep_concrete_003.ogg .3
s1 footstep_snow_000.ogg .3
s2 footstep_snow_002.ogg .3
ui click_002.ogg .2
uicl close_002.ogg .3
ok confirmation_002.ogg .6
book book_flip_2.ogg .5
bow cloth_belt.ogg .4
kn1 impactWood_heavy_001.ogg .4
kn2 impactWood_heavy_003.ogg .4
latch metal_latch.ogg .4
E

for k in gopen:gopen:1.9 gfan:gfan:3; do IFS=: read n f d <<<$k; ffmpeg -nostdin -v error -y -i ../aud/$f.mp3 -ac 1 -ar 32000 -af "silenceremove=start_periods=1:start_threshold=-45dB,loudnorm=I=-16:TP=-1.5,afade=t=out:st=$(echo "$d-0.4"|bc):d=0.4" -t $d -b:a 56k -write_xing 0 -id3v2_version 0 snd/$n.mp3; done

for k in wsw:sword3:0.85 wax:axe3:0.8 whm:hammer3:1.2; do IFS=: read n f d <<<$k; ffmpeg -nostdin -v error -y -i ../aud/$f.mp3 -ac 1 -ar 32000 -t $d -b:a 56k -write_xing 0 -id3v2_version 0 snd/$n.mp3; done

# v219: 닫기 소리를 작고 부드럽게
ffmpeg -nostdin -v error -y -i snd/uicl.mp3 -af "highpass=120,lowpass=f=1100:p=2,lowpass=f=1800,volume=10dB,afade=t=in:d=0.006,afade=t=out:st=0.1:d=0.1" -t 0.2 -b:a 48k -write_xing 0 -id3v2_version 0 snd/uicl2.mp3 && mv snd/uicl2.mp3 snd/uicl.mp3
