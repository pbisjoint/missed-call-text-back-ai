#!/usr/bin/env bash
# The owner's real Minecraft filming setup, in one go. Linux or WSL (Ubuntu). Tested 24 Dec 2026.
# usage: bash setup_minecraft.sh <folder "mailbox" of the repo> <empty target folder>
# needs: Java 21, python3 with numpy, ffmpeg, Xvfb, unzip, mesa (llvmpipe). Ubuntu: apt install openjdk-21-jdk xvfb ffmpeg unzip libgl1-mesa-dri libglx-mesa0
set -euo pipefail
M=$(realpath "$1"); mkdir -p "$2"; T=$(realpath "$2"); unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS || true
for c in java python3 ffmpeg Xvfb unzip; do command -v $c >/dev/null || { echo "MISSING PROGRAM: $c"; exit 1; }; done
echo "1/6 copy"; mkdir -p "$T"/{rig,mc,myth/vo,myth/src}; cp -r "$M/myth/11_film_rig/." "$T/rig/"; cp "$M/myth/09_client_rig/"{get.py,getsnd.py,alsoft.conf} "$T/mc/"
cp "$M/myth/02_myth_voices/lines.json" "$T/myth/vo/"; cp -r "$M/myth/02_myth_voices/ogg" "$T/myth/vo/"; cp -rn "$M/myth/01_myth_source/vo/." "$T/myth/vo/"; cp -rn "$M/myth/01_myth_source/src/." "$T/myth/src/"
grep -rlE "/home/claude/(film|mc|myth)" "$T/rig" "$T/mc" --include=*.py --include=*.sh | xargs -r sed -i -E "s#/home/claude/film#$T/rig#g; s#/home/claude/mc#$T/mc#g; s#/home/claude/myth#$T/myth#g"
echo "2/6 game files"; cd "$T/mc"; python3 get.py; python3 getsnd.py
echo "3/6 mods, mappings"; RIG="$T/rig" MC="$T/mc" MYTHSRC="$T/myth/src" python3 "$M/tools/minecraft_mods.py"; cd "$T/rig/dev"; mkdir -p inter; unzip -qo inter.jar -d inter; python3 mk.py; java -jar tr.jar "$T/myth/src/client.jar" named.jar map.tiny official named >/dev/null
echo "4/6 filming mod"; cd "$T/rig/mod"; cp film.jar film_ready.jar; if command -v javac >/dev/null && bash build.sh && test -s film.jar; then echo "built here"; else cp film_ready.jar film.jar; echo "using the ready film.jar from the repo"; fi; cp film.jar ../game/mods/
echo "5/6 map, skins, options"; cd "$T/rig"; mkdir -p game/saves game/resourcepacks raw snap; rm -rf z; mkdir z; unzip -qo "$M/myth/03_map_pack/MYTH Map Pack v3.zip" -d z
cp -r "$(find z -type d -name 'Kingsfall SMP' | head -1)" game/saves/; for d in vexbot_skins vexbot_teamskins; do s=$(find z -type d -name $d | head -1); [ -z "$s" ] || cp -r "$s" game/; done; rm -rf z; cp keep/options.txt game/; cp ashen_skin_pack.zip game/resourcepacks/
echo "6/6 DONE. Start:   cd $T/rig && QP='Kingsfall SMP' W=1920 H=1080 nohup bash run.sh > client.log 2>&1 &    then: python3 enter.py    then film chapter 1: python3 -u ep1.py    clips land in $T/rig/raw"
