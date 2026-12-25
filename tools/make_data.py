"""연습용 자료 docs/data/store.csv 를 만든다. 실제 기록이 아니라 수업용으로 지어낸 매점의 60일이다.

규칙을 정해 놓고 만들었으므로, 분석한 결과가 이 규칙과 맞는지 견주어 볼 수 있다.
    아이스크림 = 기온이 1도 오를 때 약 4개 증가, 비 오는 날 약 15개 감소
    따뜻한 음료 = 기온이 1도 오를 때 약 3잔 감소
일부러 넣은 것: 빈칸 4개(기온 3, 손님 1), 0을 하나 더 눌러 적은 아이스크림 1개
"""

import csv
from datetime import date, timedelta
from pathlib import Path
from random import Random

r = Random(2026)
rows, day = [], date(2026, 4, 1)
while len(rows) < 60:
    if day.weekday() < 5:                       # 학교에 가는 날만
        temp = round(12 + 0.17 * (day - date(2026, 4, 1)).days + r.gauss(0, 3), 1)
        rain = r.random() < 0.25
        guests = max(60, round(r.gauss(170 if day.weekday() != 4 else 205, 18)))
        ice = max(0, round(4 * temp - 15 * rain - 20 + r.gauss(0, 7)))
        hot = max(0, round(95 - 3 * temp + r.gauss(0, 6)))
        rows.append([day.isoformat(), "월화수목금"[day.weekday()], "비" if rain else "맑음", temp, guests, ice, hot])
    day += timedelta(1)
for i in (7, 23, 41):
    rows[i][3] = ""
rows[30][4] = ""
rows[12][5] *= 10                              # 0을 하나 더 눌렀다고 생각하자
path = Path(__file__).resolve().parent.parent / "docs" / "data" / "store.csv"
with open(path, "w", encoding="utf-8", newline="") as f:
    csv.writer(f).writerows([["날짜", "요일", "날씨", "기온", "손님", "아이스크림", "따뜻한음료"], *rows])
print(path.name, len(rows), "줄")
