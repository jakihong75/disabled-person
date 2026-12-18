# 장애인 표준사업장 전국 명부 및 고용·지원금·조세 사례 조사
기준일(조사 실행): 2026-12-18 KST | 작성: ChatGPT | 독립 브랜치: chatgpt-codex

## 1. 조사 범위와 결과

한국장애인고용공단 인증사업장 공표 명부 원본의 **본점 전체 행**을 누락 없이 정규화하였다. 단, 공식 다운로드 명부와 같이일터 웹의 갱신시점이 서로 달라 최신 현재 유효 인증의 확정 전수와 동일하다고 볼 수 없다. 인증기업별 장애인 작업·지원금 입금·세액감면 실적은 개인정보 및 과세정보 등이 포함되어 공표 명부만으로 확인되지 않는다. 따라서 명부 전체와 공개 근거가 존재하는 증거 행을 분리한다.

| 항목 | 건수 | 기준과 의미 |
|---|---:|---|
| 공단 다운로드 명부 본점 | 921 | 인증번호 921개 모두 유일; 마지막 인증일 2026-09-18 |
| 일반 / 자회사 / 컨소시엄 | 723 / 197 / 1 | 본점 기준 |
| 분사무소 | 455 | 본점 인증번호 187개에 연계; 별도 인증 건수로 더하지 않음 |
| 인증취소 | 367 | 본점과 중복되지 않는 인증번호; 과거 사례 확인용 |
| 같이일터 최신 관측 | 60 | 조회 당시 첫 6쪽 각 10건; 목록 선두 표시번호 925, 최종 인증일 2026-12-09 |
| 원본 외 추가 관측 | 31 | 2026-10-16~12-09; 921과 중복 제거 |
| 직접 의료기관 | 52 | 본점 원본의 사람 대상 의료기관 51 + 동물병원 1; 병원 세탁업체 등은 제외 |
| 추가 의료기관 | 12 | 추가 31건 중 사람 대상 11 + 동물병원 1 |
| 근거 데이터 | 28 | 서로 다른 증거 행 수이지 서로 다른 회사 수는 아님 |

공단 명부 페이지 등록일 2026-12-16이지만 실제 엑셀의 최신 인증일은 9월 18일이다. 같이일터의 925 표시번호는 본점 전수 엑셀과 데이터 정의 및 기준일 차이가 확인되므로 921+31=952를 **현재 총수**로 발표해서는 안 된다. 952는 두 자료에서 관측한 인증번호 합집합이다. 웹 전체 엑셀 다운로드는 성공하지 못해 웹 60행만 별도 보관했다. 하단의 공식 링크에서 갱신본을 받아 전체 비교를 추가 수행해야 한다. 원본 소재지 표기를 유지한 지역통계라 서울시/서울특별시 등 문자열 차이가 존재한다. 업종 및 제품은 사업체의 등록 사업내용이지, 반드시 장애인 근로자가 맡은 직무가 아니다.

- 공단 공식 명부(다운로드 페이지): https://www.kead.or.kr/dpnrbSttus/dpnrbSttusPage.do?menuId=MENU0696
- 같이일터 공개 인증현황: https://gachiilteo.or.kr/user/compAuth/compAuthList.do
- 공공데이터포털 과거 기준 비교: https://www.data.go.kr/data/3033670/fileData.do

## 2. 데이터 사용법

| 파일 | 내용 |
|---|---|
| [originals/KEAD_certified_workplaces.xlsx](originals/KEAD_certified_workplaces.xlsx) | 공단에서 다운로드한 원본 Excel(3개 시트) |
| [data/certified_headquarters_921.csv](data/certified_headquarters_921.csv) | 본점 전수; 인증번호별 공개 고용/채용/지원금/세액감면 근거 연결 |
| [data/branch_offices_455.csv](data/branch_offices_455.csv) | 분사무소 전체 및 모 인증번호 |
| [data/cancelled_367.csv](data/cancelled_367.csv) | 인증취소 전체 및 과거 근거 연결 |
| [data/medical_workplaces_52.csv](data/medical_workplaces_52.csv) | 의료기관 특화 영업 검토 |
| [data/gachiilteo_web_observed.csv](data/gachiilteo_web_observed.csv) | 웹 첫 60행에서 사업자 연락처·대표자 및 등록번호 제외한 관측 기록 |
| [data/gachiilteo_recent_60.csv](data/gachiilteo_recent_60.csv) | 웹 관측과 인증번호 대조 |
| [data/supplementary_cert_ids_31.csv](data/supplementary_cert_ids_31.csv) | XLSX와 중복 없는 추가 31 인증번호 |
| [data/evidence_cases.csv](data/evidence_cases.csv) | 고용·훈련·모집·수금·선정·세무 질의 공개 근거 및 원문 링크 |
| [data/summary.csv](data/summary.csv) | 공단 지사·지역·인증연도·유형·의료 관련 집계 |
| [build_roster.py](build_roster.py) | 동일 명부 원본으로 재현하는 코드 (Python/openpyxl) |
| [originals/SOURCES.md](originals/SOURCES.md) | 원본 6종의 출처, 파일 크기, SHA-256 |
| [case_analysis.md](case_analysis.md) | 사례 분석, 세무 해석, 컨설팅 활용·추가 검증 계획 |

CSV는 UTF-8 BOM을 사용한다(근거 CSV는 UTF-8). 증거 연결용 빈 칸은 미확인/미공개이지 미수급, 미고용 또는 감면액 0이 아니다. 같은 법인명만으로는 연결하지 않고 확인된 인증번호를 사용한다. 실제 지급 후 반환, 선정, 협약, 채용공고, 고용 실적 등의 의미가 서로 다르므로 합산하지 않는다.

## 3. 실제성 판단 라벨

- A: 공단·국세청·정부·KRX 공시 등 1차 공개근거. 공시나 사례 자료가 밝혀 주는 범위만 확정.
- B: 언론보도, 기관/민간 재인용 등 2차 근거. 지급·고용과 관련한 문구가 직접 있을 때만 사례로 사용.
- actual_job: 공개자료에서 실제 직무 운영이 확인된 경우.
- recruitment/training: 모집·훈련 공고; 입사나 고용유지의 근거 아님.
- grant_paid_and_returned / grant_paid_reported: 수령 후 반환 공시 / 지급 보도. 입금 거래명세까지 받은 것은 아님.
- grant_selection/agreement: 선정 및 협약 규모; 지급과 구별.
- tax_actual_application: 공개 해석의 질의 사실관계상 실제 감면을 이용한 사례. 확정세액 및 기업명까지 검증된 것은 아님.

## 4. 결론

고용직무가 문서로 확인되는 사례, 시설지원 실제 수령 공시 1건과 지원 보도 1건, 소득세 감면 적용 사실관계 1건을 찾아 연결했다. 특정 인증 법인의 법인세 감면 실제 신고·결정 금액은 확보하지 못했다. 법인세 혜택을 확정적으로 영업하는 대신 과세소득, 인증 시기, 감면기간, 업종별 세무자료, 실제 지원금 조건을 점검하고 합법적 업무 분장 아래 컨설팅한다.
