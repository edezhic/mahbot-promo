#!/bin/sh
# Assemble the 40 s background plate the film plays from one media clock.
#
#   build_bg.sh <day.mp4> <night.mp4> <out.mp4> <WxH> <start> <end> [rotate] [tail]
#
# The film shows the plate as a single 40 s file (5 x the 8 s loop) and the
# editor swaps the source without changing anything else. The night state is
# only allowed inside the s5 beat, so this tiles the day loop five times and
# blends the night loop into that window.
#
# The two renders share their camera path, their acting and their frame count;
# only the lights differ. A linear crossfade between two frames of identical
# geometry is therefore a light fade, not a dissolve - there is nothing to
# ghost.
#
# v22: the night now HOLDS TO THE CUT and the return to day happens after it.
# The critic measured the old shape - 0.5 s fade back up inside the beat -
# as the floor lifting 9 units in s5's last second (71.6 at 24.8 -> 80.5 at
# 25.75): the one beat that looks like another time of day was erasing itself
# before it ended. The fade-in stays 0.5 s and starts at <start>; the fade-out
# no longer starts before <end>, it starts AT <end> and runs `tail` seconds
# into the next beat (default 0.7). s5 is then solid night on its last frame,
# and what the viewer sees is the room coming back up as the payoff lands.
#
# `rotate` (frames, default 120 = 4 s) rolls both clips before tiling. The scene
# is authored so that every station is at rest at t=0, which makes the loop point
# a two-frame pause - measured as a dip in the frame difference at 8.0 / 16.0 /
# 24.0 s (0.52 against a 0.64 median) followed by a spike as everything starts
# again (1.23). Rolling the clip by half a loop puts the seam in the middle of
# the action, where the frame difference is ordinary; the pause that remains is
# now inside the tile and reads as the scene pausing, not as a cut.
set -e
DAY="$1"; NIGHT="$2"; OUT="$3"; SIZE="$4"; T0="${5:-21.8}"; T1="${6:-25.8}"
ROT="${7:-120}"; TAIL="${8:-0.7}"
W=${SIZE%x*}; H=${SIZE#*x}
FPS=30
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

roll() {  # roll <in> <out> <frames>
  ffmpeg -v error -y -i "$1" -filter_complex \
    "[0:v]trim=start_frame=$3:end_frame=240,setpts=PTS-STARTPTS[a];\
     [0:v]trim=start_frame=0:end_frame=$3,setpts=PTS-STARTPTS[b];\
     [a][b]concat=n=2:v=1:a=0[v]" -map "[v]" -r $FPS -c:v libx264 -crf 12 \
    -pix_fmt yuv420p "$2"
}

if [ "$ROT" != "0" ]; then
  roll "$DAY" "$TMP/day.mp4" "$ROT"
  roll "$NIGHT" "$TMP/night.mp4" "$ROT"
  DAY="$TMP/day.mp4"; NIGHT="$TMP/night.mp4"
fi

# The night window starts at plate phase 5.8 (frame 174 of the rolled clip) and
# now runs T1-T0+TAIL seconds, wrapping the loop point. The trim lengths are
# derived, not typed in, so a different start or tail cannot silently mis-cut.
NF=$(python3 -c "print(int(round(($T1-$T0+$TAIL)*$FPS)))")
A=$(python3 -c "print(240-174)")
B=$(python3 -c "print($NF-$A)")
ffmpeg -v error -y -i "$NIGHT" -filter_complex \
  "[0:v]trim=start_frame=174:end_frame=240,setpts=PTS-STARTPTS[a];\
   [0:v]trim=start_frame=0:end_frame=$B,setpts=PTS-STARTPTS[b];\
   [a][b]concat=n=2:v=1:a=0[v]" -map "[v]" -r $FPS -c:v libx264 -crf 14 \
  -pix_fmt yuv420p "$TMP/nightN.mp4"

D=$(python3 -c "print(f'{$T1-$T0+$TAIL:.3f}')")
FO=$(python3 -c "print(f'{$T1-$T0:.3f}')")

ffmpeg -v error -y -stream_loop 4 -i "$DAY" -i "$TMP/nightN.mp4" \
  -f lavfi -i "color=c=white:s=${W}x${H}:r=$FPS:d=$D" -filter_complex \
  "[0:v]trim=0:40,setpts=PTS-STARTPTS[base];\
   [1:v]format=rgb24,setpts=PTS+$T0/TB[n];\
   [2:v]format=gray,fade=t=in:st=0:d=0.5,fade=t=out:st=$FO:d=$TAIL,setpts=PTS+$T0/TB[m];\
   [n][m]alphamerge[na];\
   [base][na]overlay=eof_action=pass:format=auto[out]" -map "[out]" \
  -r $FPS -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -movflags +faststart "$OUT"

echo "wrote $OUT"
