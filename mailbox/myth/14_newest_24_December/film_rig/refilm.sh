cd /home/claude/film
echo "== A"; timeout 500 bash restore.sh 05 && WANT="05e 06b 06c 07a 07b 07c" timeout 5000 python3 -u refight.py 5 7 5
echo "== B"; timeout 500 bash restore.sh 04 && WANT="04d" timeout 2000 python3 -u refight.py 4 4 4
echo "== C"; timeout 500 bash restore.sh 08 && WANT="11d" timeout 3000 python3 -u refight.py 11 11 8
echo "== C2"; timeout 500 bash restore.sh 08 && WANT="12b" timeout 3000 python3 -u refight.py 12 12 12
echo "== D"; timeout 500 bash restore.sh 08 && WANT="tc2 tc3 tc4" timeout 2000 python3 -u tc_re.py
echo "== E"; timeout 500 bash restore.sh 08 && timeout 1200 python3 -u mt.py z
echo "REFILM DONE"
