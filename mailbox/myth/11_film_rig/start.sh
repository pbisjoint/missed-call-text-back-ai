# (re)start the game and wait until it is in the world. Stops only the game that this script started (game.pid)
cd /home/claude/film; if [ -f game.pid ] && kill -0 "$(cat game.pid)" 2>/dev/null; then kill "$(cat game.pid)"; for i in $(seq 1 40); do kill -0 "$(cat game.pid)" 2>/dev/null || break; sleep 0.5; done; fi
QP="Kingsfall SMP" nohup bash run.sh > client.log 2>&1 & echo $! > /home/claude/film/game.pid
cd /home/claude/film; timeout 300 python3 enter.py
