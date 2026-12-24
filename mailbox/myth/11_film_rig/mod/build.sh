set -eo pipefail; cd /home/claude/film/mod; unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS; rm -rf out; mkdir out
CP=../dev/named.jar:$(python3 -c "import json;print(':'.join(c for c in json.load(open('/home/claude/mc/run.json'))['cp'] if '/minecraft/' not in c and 'intermediary' not in c))")
javac -nowarn -proc:none -d out -cp "$CP" $(find src -name "*.java")
[ -f out/film/Cam.class ]; cp res/* out/; (cd out && jar cf ../named-mod.jar .)
rm -f film_new.jar; java -jar ../dev/tr.jar named-mod.jar film_new.jar ../dev/map.tiny named intermediary $(echo $CP | tr ':' ' ') 2>&1 | tail -1
python3 - <<'P'
import zipfile; a=zipfile.ZipFile('film_new.jar'); n=a.namelist(); print(len(n),'files', 'fabric.mod.json' in n)
if 'fabric.mod.json' not in n:
    z=zipfile.ZipFile('film_new.jar','a'); [z.write('res/'+f,f) for f in('fabric.mod.json','film.mixins.json')]; z.close()
P
mv film_new.jar film.jar   # the old one stays until the new one is complete
