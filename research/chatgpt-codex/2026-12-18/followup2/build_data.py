import csv, re, statistics
from pathlib import Path
from datetime import date
from collections import Counter, defaultdict
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'data'; DATA.mkdir(exist_ok=True)
PREV=ROOT.parent/'followup'/'data'
def read(f): return list(csv.DictReader(open(f,encoding='utf-8-sig')))
def write(name,cols,rows):
    with open(DATA/name,'w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(cols);w.writerows(rows)
active=read(PREV/'certified_headquarters_921.csv')
cancel=read(PREV/'cancelled_367.csv')
roster={r['cert_id']:(r,'유효명부') for r in active}|{r['cert_id']:(r,'취소명부') for r in cancel}
if not (ROOT/"jobs100_extracted.txt").exists():
    import subprocess
    subprocess.run(["pdftotext","-layout",str(ROOT/"originals"/"장애인 직무개발 사례 100선.pdf"),str(ROOT/"jobs100_extracted.txt")],check=True)
pages=(ROOT/'jobs100_extracted.txt').read_text().replace('\x07','').split('\f')
meta={}
for n,raw in enumerate(pages,1):
    q=re.sub(r'(?m)^\s*(개|채|참|주|직|추)\s*\n\s*',r'\1',raw)
    year=re.search(r'개\s*발연도\s*:\s*(\d{4})',q)
    if not year:continue
    t=[x.strip() for x in pages[n-2].splitlines() if x.strip()]
    m=re.search(r'(채용기업|채용기관|참여기업|참여기관|연계기관)\s*:\s*(.*)',q)
    assert m,(n,t)
    meta[int(t[1])]=(t[2],t[0],year.group(1),m.group(1),m.group(2).strip(),n)
assert list(meta)==list(range(1,101))
# Evidence classification of text, not proof of current employment or payment.
# n, certification id without prefix, grade, employer-specific actual hire count, programme count, summary.
items=[
(4,'2024-092','채용확인',5,'','원예·재배 및 온라인 광고; 맞춤훈련 4명과 추가 1명. 개발 당시 인증 전, 공단 약정 및 훈련 연계.'),
(5,'2021-019','현장성과·인원미상','','','재택 콘텐츠 검증: 브라우저·영상·문구 오류 확인과 피드백.'),
(6,'2020-089','검토·모델','','','식품 이력추적 바코드 입력; MES 예산 문제로 외포장 단계에 한정 검토.'),
(7,'2023-049','검토·모델','','','농산물 품질·표시·포장 검사; AI 버전은 장래 적용 예정.'),
(10,'2023-028','채용확인',5,'','점자 교정·편집; 훈련 후 정규직 채용.'),
(19,'2013-049','채용확인',9,'','소방시설의 상태 확인 및 유지 지원; 교보문고 채용은 별도.'),
(23,'2021-110','채용확인',5,'','훈련교구 사용 교육; 초기 채용 실적과 향후 목표를 구분.'),
(30,'2013-014','검토·모델','','','멸균포 및 의료소모품 분류, 포장, 재고 지원.'),
(32,'2020-035','훈련·시범','','','거동이 어려운 환자의 비의료적 위생보조; 현장실습 및 병원 안내.'),
(37,'2014-037','채용확인',6,'','병원 영상 제작, 키오스크 안내, 사진 굿즈; 9명 훈련 수료.'),
(38,'2021-047','복수기업 총실적','',6,'디자인 직무; 3개 기업 합계 6명, 키뮤 단독 인원 미확인.'),
(43,'2023-050','프로그램 총실적','',6,'생성형 AI 이미지 제작; 교육 프로그램 취업 6명, 고용주별 인원 미기재.'),
(48,'2018-014','현장성과·인원미상','','','의류 관리·사내카페·사무환경 등 직원 편의서비스.'),
(53,'2021-025','현장성과·인원미상','','','접근성 여행 기획·안내; 공단 지원제도 활용 서술, 실제 지급액 미공개. 2025-11-21 인증취소 이력.'),
(64,'2013-089','복수기업 총실적','',11,'흡연구역 청결 및 캠페인; 3개 기업 합계 11명, 단독 실적 미확인.'),
(64,'2013-049','복수기업 총실적','',11,'같은 11명 모수의 공동 사례, 행간 합산 금지.'),
(65,'2019-020','현장성과·인원미상','','','차량 세부 청소·관리, 기존 직무 개선과 추가 고용 가능성.'),
(68,'2019-033','훈련·시범','','','폐자재 재활용, 새집 등 친환경 상품 제작.'),
(73,'2013-049','훈련·시범','','','대형시설 의자 세척 및 관리.'),
(76,'2019-022','검토·모델','','','다회용 컵 회수·세척·살균·배송 모델; 기존 카페·네일 서비스 운영과 구별.'),
(78,'2022-044','검토·모델','','','예술품 창작, 홍보 및 기업 대상 대여·납품.'),
(81,'2024-006','현장성과·인원미상','','','사내 카페 주문 배달; 바리스타 보조 분업과 혼잡 완화. 개발 당시 인증 전.'),
(82,'2013-036','검토·모델','','','목재 연마·도장·조립·포장 보조.'),
(84,'2023-083','채용확인',6,'','폐자전거 선별, 분해 및 재생조립; 발달장애인 4명 포함.'),
(85,'2022-049','훈련·시범','','','냉난방기 분해·세척·재조립 및 안전교육; 지원고용 훈련.'),
(88,'2021-097','검토·모델','','','전통식품 디자인·성형·제조 및 포장.'),
(88,'2024-133','검토·모델','','','동일 공동사례, 사업장별 채용인원 미기재.'),
(90,'2023-014','검토·모델','','','수제청 원재료 선별·세척·손질·계량.'),
(92,'2025-014','검토·모델','','','원두 품질검사 및 결과 기록.'),
(93,'2014-037','현장성과·인원미상','','','신생아 공예품 제작·병원 선물 제공.'),
(94,'2023-009','채용확인',40,'','팝업북 조립·부착. 지원고용 참여 60명, 채용 40명, 추가 200명은 일자리 기반 마련.'),
(97,'2023-060','훈련·시범','','','발달장애인용 농업로봇 인터페이스 및 파종 작업 검증.'),
(98,'2013-049','현장성과·인원미상','','','실내 식물과 화분 상태 확인, 물주기·조경 관리.'),
]
bycase=defaultdict(list); out=[]
for n,ident,grade,own,total,description in items:
    ident='제'+ident+'호';r,status=roster[ident]; title,cat,year,role,org,page=meta[n]
    out.append([n,ident,r['name'],status,r['certified_date'],r.get('cancelled_date',''),year,title,grade,own,total,description,page,role])
    bycase[n].append(ident)
# Name resemblance only; casebook '요양엔갑부' lacks branch information. No confirmed match.
write('kead_jobs100_index.csv',['case_no','title','classification','development_year','source_org_role','source_org','pdf_page','matched_cert_ids','match_note'],[[n,*t,';'.join(bycase[n]),'인증명부 대조·본문 검토' if bycase[n] else ('제2023-085호 상호 유사(전 요양엔갑부 울산점), 지점 동일성 미확인' if n==79 else '확정 매칭 없음; 미인증 단정 금지')] for n,t in meta.items()])
write('certified_workplace_jobs.csv',['case_no','cert_id','workplace','roster_status','certified_date','cancelled_date','development_year','job_title','evidence_class','employer_confirmed_hires','programme_hires_nonadditive','job_and_evidence_note','pdf_page','source_org_role'],out)
med=[
(11,'의료법인 혜인의료재단 한국병원','채용기업 표기·인원미상','','기록물 스캔·디지털 문서 변환'),
(13,'학교법인 연세대학교(세브란스병원)','채용기업 표기·인원미상','','토너·소모품 및 재고 관리'),
(26,'예미담요양병원·충북 청주의료원·첼로병원','복수기업 총 채용',13,'치료사 지도하에 재활치료의 보조 업무; 세 병원 합계'),
(27,'연세대학교 의료원','직무개발·인원미상','','자동혈압계 사용 안내 및 정보 입력; 의료행위 아님'),
(28,'한국보훈복지의료공단(중앙보훈병원과 추진)','채용확인',34,'휠체어 환자 이동과 동행 지원'),
(29,'한림대성심병원','채용확인',22,'출입안내 및 감염 예방 안내'),
(31,'학교법인 인제학원(인제대학교)','현장투입·인원미상','','보건실 기록·베드 정리·AED 상태점검'),
(33,'한마음의료재단 하나병원','채용확인',2,'회복실 이동·관찰지원; 환자안전 전문인력 대체 아님')]
write('medical_jobs_additional.csv',['case_no','organization','evidence_status','hires','job_scope','pdf_page','cert_status'],[[n,name,grade,count,note,meta[n][-1],'인증번호 확정 매칭 없음; 병원 일반고용 사례로 분리'] for n,name,grade,count,note in med])
def anniversary(d,y):
    try:return d.replace(year=d.year+y)
    except ValueError:return d.replace(year=d.year+y,day=28)
days=[]; rows=[]; cutoff=Counter()
for r in cancel:
    s=date.fromisoformat(r['certified_date']);e=date.fromisoformat(r['cancelled_date']);d=(e-s).days;days.append(d)
    for y in [1,2,3,5,7,10]:
        if e<anniversary(s,y):cutoff[y]+=1
    bucket=next((f'<{y}년' for y in [1,2,3,5,7,10] if e<anniversary(s,y)), '10년 이상')
    rows.append([r['cert_id'],r['name'],r['province'],r['type'],s,e,d,bucket,'공식 개별 취소사유 미공개/미확인','지원금 수령·환수 여부 미확인'])
write('cancellation_367_duration.csv',['cert_id','name','province','type','certified_date','cancelled_date','elapsed_days','duration_bucket','reason_status','grant_status'],rows)
write('cancellation_duration_summary.csv',['threshold_calendar_years','count_less_than_threshold','share_pct','population'],[[y,cutoff[y],round(cutoff[y]/len(cancel)*100,2),len(cancel)] for y in sorted(cutoff)])
ac=Counter(r['certified_date'][:4] for r in active);cc=Counter(r['certified_date'][:4] for r in cancel)
write('cancellation_by_cert_cohort.csv',['cert_year','active_snapshot','cancelled_snapshot','observed_total','cancelled_share_pct'],[[y,ac[y],cc[y],ac[y]+cc[y],round(100*cc[y]/(ac[y]+cc[y]),2)] for y in sorted(ac.keys()|cc.keys())])
yc=Counter(r['cancelled_date'][:4] for r in cancel)
NABO='https://www.nabo.go.kr/board/file/down.do?fid=33318227#page=251'
NEWS='https://www.yna.co.kr/view/AKR20260911043200054'
write('cancellation_year_and_reason.csv',['period','scope','total','voluntary','standards_failure','fraud','other_or_not_split','source'],[[y,'이전 공단 취소명부 스냅샷 (2026년은 8/25까지)',num,'','','','','../followup/data/cancelled_367.csv'] for y,num in sorted(yc.items())]+[[y,'NABO 예산안 분석',v+s+f,v,s,f,'',NABO] for y,v,s,f in [('2020',12,3,0),('2021',22,4,0),('2022',32,5,1),('2023',28,8,1),('2024-08까지',11,6,0)]]+[[y,'2026 국감자료 보도',t,v,'','',t-v,NEWS] for y,t,v in [('2024',40,24),('2025',65,50),('2026 상반기',27,17)]])
print('index',len(meta),'matched rows',len(out),'matched cases',sum(bool(v) for v in bycase.values()),'workplaces',len(set(x[1] for x in out)),'hires rows',sum(x[8]=='채용확인' for x in out),'duration',cutoff,'median',statistics.median(days),'years',yc,'types active',Counter(r['certification_type'] for r in active),'cancel',Counter(r['type'] for r in cancel))
