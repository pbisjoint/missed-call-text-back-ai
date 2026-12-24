# restore.sh NN: put the world snapshot taken at the start of chapter NN back and restart the game
cd /home/claude/film; pkill -9 -f "gameDir /home/claude/film/game"; while pgrep -f "gameDir /home/claude/film/game" >/dev/null; do sleep 0.5; done
rm -rf "game/saves/Kingsfall SMP"; cp -r "snap/$1" "game/saves/Kingsfall SMP"; bash start.sh
