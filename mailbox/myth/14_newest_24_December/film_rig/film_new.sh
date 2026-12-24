cd /home/claude/film
echo "== travel"; timeout 500 bash restore.sh 04 && timeout 600 nice -n 0 python3 -u tr.py
echo "== montage"; timeout 500 bash restore.sh 08 && timeout 1200 python3 -u mt.py
echo "NEW SCENES DONE"
