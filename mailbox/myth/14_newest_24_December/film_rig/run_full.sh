cd /home/claude/film; pkill -9 -f "gameDir /home/claude/film/game"; while pgrep -f "gameDir /home/claude/film/game" >/dev/null; do sleep 0.5; done
bash fresh.sh >/dev/null && rm -rf "game/saves/Kingsfall SMP/datapacks/myth" && cp -r keep/myth_v4 "game/saves/Kingsfall SMP/datapacks/myth" && timeout 500 bash start.sh && timeout 9000 python3 -u full.py 1 13 1
echo RUN_EXIT $?
