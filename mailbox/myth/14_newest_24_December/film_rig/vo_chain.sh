cd /home/claude/film/vo && /home/claude/tts/bin/python -u tts_narr.py > tts.log 2>&1
cd /home/claude/film/cut && HF_HUB_OFFLINE=1 TH=2 /home/claude/tts/bin/python align.py d > align.log 2>&1 && HF_HUB_OFFLINE=1 TH=2 /home/claude/tts/bin/python align.py >> align.log 2>&1
echo VOICE-CHAIN-DONE >> align.log
