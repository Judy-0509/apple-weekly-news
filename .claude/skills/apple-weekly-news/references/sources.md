# 고정 매체와 목록 주소

기간의 **모든 날짜**에 대해 아래 목록을 가져옵니다. 한 번에 하나씩 요청합니다(여러 개를 동시에 요청하면 일부가 거절될 수 있음).

| 매체 (`src` 값) | 목록 주소 | 날짜 확인 | 비고 |
|---|---|---|---|
| `9to5Mac` | `https://9to5mac.com/YYYY/MM/DD/` | 주소의 날짜 | 9to5toys·electrek·9to5google 기사는 제외. 당일 목록은 실패할 수 있음 → 다음 날 다시 |
| `MacRumors` | `https://www.macrumors.com/archive/YYYY/MM/` | 목록의 날짜 | 한 달 치가 한 페이지 |
| `AppleInsider` | `https://appleinsider.com/` , `https://appleinsider.com/articles/page/N` | 기사 주소의 `/YY/MM/DD/` | 기간 시작일이 나올 때까지 N을 늘림 |
| `MacDailyNews` | `https://macdailynews.com/YYYY/MM/DD/` | 주소의 날짜 | 주말은 글이 없을 수 있음 |
| `Macworld` | `https://www.macworld.com/news` | 상대 시간만 표시 | 날짜가 불확실하면 기사를 열어 확인하고, 확인 못 하면 넣지 않음 |

## 고정 검색어 (보충)

고정 매체 목록을 다 가져온 뒤, 아래 다섯 개를 **매주 똑같이 한 번씩만** 검색합니다. 날짜 자리에는 기간의 가운데 날을 넣고, 고정 매체 다섯 곳의 도메인은 검색에서 제외합니다. 주제를 따라가며 추가로 검색하지 않습니다.

| 분야 | 검색어 |
|---|---|
| iPhone | `iPhone news this week {Month D YYYY}` |
| iPad | `iPad news this week {Month D YYYY}` |
| Mac | `MacBook Mac news this week {Month D YYYY}` |
| AI | `Apple Intelligence Siri news this week {Month D YYYY}` |
| 시장 | `Apple supply chain shipments sales {Month YYYY}` |

검색 결과에서 넣는 조건 (모두 충족)

- 게시일이 기간 안으로 **본문이나 결과에 명시**되어 있음
- 고정 매체 기사를 옮겨 쓴 것이 아닌 자체 보도 (본문이 "MacRumors에 따르면…" 식이면 제외)
- 주가·투자의견이 중심이 아님 (공급·판매 자료가 내용이면 포함)
- 헤드라인 모음, 할인, 뉴스 집계 페이지가 아님

넣을 때는 기사에 `"via":"search"` 를 붙입니다. 화면에 "검색"으로 표시되고, **핵심 주제 조건(고정 매체 3곳 이상)에는 세지 않습니다.**

한국어 검색어는 시험 결과 몇 년 전 기사만 나와서 넣지 않았습니다.

## 시험했지만 뺀 곳 (2026-12-24)

- The Verge: 접근 차단
- Engadget: 애플 태그 목록에 무관한 기사가 대부분, 상대 시간만 표시
- TechCrunch: 애플 기사가 주 0~1건
- 전자신문(ETNews)·디지털투데이·ZDNet Korea: 날짜별 목록을 안정적으로 가져올 수 없음
- Bloomberg·DigiTimes: 유료

매체를 넣거나 뺄 때는 이 파일과 `data/meta.json` 의 `sources` 를 함께 고칩니다.
