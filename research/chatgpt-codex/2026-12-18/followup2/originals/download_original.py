"""Download official PDF byte-for-byte; reject changed contents."""
from pathlib import Path
from urllib.request import urlopen, Request
import hashlib
url='https://www.kead.or.kr/cmm/fms/downloadDirect.do?key=E29482E14F154F2CAB84'
target=Path(__file__).with_name('장애인 직무개발 사례 100선.pdf')
tmp=target.with_suffix('.pdf.part')
h=hashlib.sha256(); size=0
with urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0','Referer':'https://www.kead.or.kr/bbs/publication/bbsPage.do?menuId=MENU0787'}),timeout=180) as r, tmp.open('wb') as f:
    while chunk:=r.read(1024*1024):
        f.write(chunk); h.update(chunk); size+=len(chunk)
if size!=102238929 or h.hexdigest()!='65ff65476c135dee00066388c542a900dc624533a43684a1bb92b9f45d455de2':
    raise SystemExit(f'원본 해시/크기 불일치: {size}, {h.hexdigest()}. 공단 사이트에서 다시 확인.')
tmp.replace(target)
print(target, size, h.hexdigest())
