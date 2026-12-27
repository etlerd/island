bash /home/claude/mk_ocean.sh && cp /home/claude/island/*.mp3 /home/claude/test/ && python3 - <<'PY'
p='/home/claude/test/ocean.html';s=open(p).read()
a="function chestStep(";assert s.count(a)==1
s=s.replace(a,"window.__STAR=STAR;window.__enterStar=enterStar;window.__exitStar=exitStar;window.__chest=chest;window.__starCam=starCam;window.__TUN=TUN;"+a)
open(p,'w').write(s)
PY
