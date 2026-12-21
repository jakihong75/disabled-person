# -*- coding: utf-8 -*-
"""장애인 표준사업장 직접 운영 7년 현금흐름 (2027~2033) — 02_cashflow_direct_operation.md 재현용

기준: 2027년 최저임금 월 2,236,300원(시급 10,700원, 209시간), 임금 인상 3%/년(가정).
- 사업주 4대보험 2027년 11.71% + 국민연금 인상분 0.25%p/년
- 퇴직급여 충당 1/12
- 고용장려금: 고시 제2025-32호 단가, 기준인원 = ceil(상시 12명 x 3.3%) = 1명 제외
- 세금: 법인세 9%, 조특법 제85조의6 감면(3년 100%, 2년 50%, 5년 30%, 한도 1억+10x2천만=3억)
- 투자 4억, 무상지원금 3억(1년차), 자부담 1억
"""
from math import ceil

def model(rev_per_worker_2027=4000,        # 만원/명/년
          wage_growth=0.03,
          rev_growth=0.0,
          mgr_wage=3_000_000, mgr_n=2, woong=10,
          ratio=(('중증남', 3, 700000), ('중증여', 2, 900000),
                 ('경증남', 3, 350000), ('경증여', 2, 500000)),
          opex_y1=80_000_000, opex_growth=0.03,
          grant=300_000_000, invest=400_000_000):
    mw_m = 2_236_300
    rows = []
    for i in range(7):
        mw = mw_m * (1 + wage_growth) ** i
        ins = 0.1171 + 0.0025 * i
        sev = 1 / 12
        dis = woong * mw * 12 * (1 + ins + sev)
        mgr = mgr_n * mgr_wage * (1 + wage_growth) ** i * 12 * (1 + ins + sev)
        jang = (sum(n * amt for _, n, amt in ratio) - 700000) * 12
        rev = (rev_per_worker_2027 * 10000 * (0.875 if i == 0 else 1)) * woong * (1 + rev_growth) ** i
        opex = opex_y1 * (1 + opex_growth) ** i
        op = rev + jang - dis - mgr - opex
        rows.append(dict(yr=2027 + i, rev=rev, jang=jang, dis=dis, mgr=mgr,
                         labor=dis + mgr, opex=opex, op=op))
    for i, r in enumerate(rows):
        base_tax = max(0, r['op']) * 0.09
        rate = 0.0 if i < 3 else (0.5 if i < 5 else 0.3)
        exempt = min(base_tax * (1 - rate), 300_000_000)
        r['tax'] = base_tax - exempt
        r['net'] = r['op'] - r['tax'] + (grant - invest if i == 0 else 0)
    cum = 0
    for r in rows:
        cum += r['net']
        r['cum'] = cum
    return rows


def show(label, rows):
    print('===', label)
    for r in rows:
        print(f"{r['yr']} 매출 {r['rev']/1e8:5.2f} 장려 {r['jang']/1e8:4.2f} "
              f"인건비 {r['labor']/1e8:5.2f} (장애 {r['dis']/1e8:4.2f}+관리 {r['mgr']/1e8:4.2f}) "
              f"운영 {r['opex']/1e8:4.2f} 영업 {r['op']/1e8:+6.2f} 세금 {r['tax']/1e8:5.3f} "
              f"순 {r['net']/1e8:+6.2f} 누적 {r['cum']/1e8:+6.2f}")
    print('합계: 인건비 %.2f 장려 %.2f 영업 %.2f 순 %.2f' % (
        sum(r['labor'] for r in rows) / 1e8, sum(r['jang'] for r in rows) / 1e8,
        sum(r['op'] for r in rows) / 1e8, sum(r['net'] for r in rows) / 1e8))


if __name__ == '__main__':
    show('기준: 1인당 4,000만원, 임금 3%, 매출 고정', model())
    show('보수: 1인당 3,000만원', model(rev_per_worker_2027=3000))
    show('낙관(고정): 1인당 5,000만원', model(rev_per_worker_2027=5000))
    show('낙관(성장): 1인당 5,000만원 + 매출 3%', model(rev_per_worker_2027=5000, rev_growth=0.03))
    show('기준 + 임금 5%', model(wage_growth=0.05))
    show('기준 + 임금 0%', model(wage_growth=0.0))
    show('중증 8명 구성', model(ratio=(('중증남', 4, 700000), ('중증여', 4, 900000),
                                        ('경증남', 1, 350000), ('경증여', 1, 500000))))
    # 손익분기
    for rg in (0.0, 0.03):
        lo, hi = 2000, 9000
        for _ in range(50):
            mid = (lo + hi) / 2
            if sum(r['op'] for r in model(rev_per_worker_2027=mid, rev_growth=rg)) < 0:
                lo = mid
            else:
                hi = mid
        print('손익분기 1인당 매출 %.0f만원 (매출성장 %.0f%%)' % (mid, rg * 100))
    # 기준인원 확인
    print('기준인원(상시 12명, 3.3%%) = %d명' % ceil(12 * 0.033))
