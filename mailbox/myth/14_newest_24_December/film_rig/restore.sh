# restore.sh DIR : stop the game, put back a saved world with the current datapack, start again
cd /home/claude/film; pkill -9 -f "gameDir /home/claude/film/game"; while pgrep -f "gameDir /home/claude/film/game" >/dev/null; do sleep 0.5; done
S="game/saves/Kingsfall SMP"; rm -rf "$S"; cp -r $1 "$S"; rm -rf "$S/datapacks/myth"; cp -r keep/myth_v5 "$S/datapacks/myth"
bash start.sh
