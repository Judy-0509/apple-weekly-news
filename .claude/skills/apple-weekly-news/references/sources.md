# 고정 매체와 목록 주소

기간의 **모든 날짜**에 대해 아래 목록을 가져옵니다. 한 번에 하나씩 요청합니다(여러 개를 동시에 요청하면 일부가 거절될 수 있음).

| 매체 (`src` 값) | 목록 주소 | 날짜 확인 | 비고 |
|---|---|---|---|
| `9to5Mac` | `https://9to5mac.com/YYYY/MM/DD/` | 주소의 날짜 | 9to5toys·electrek·9to5google 기사는 제외. 당일 목록은 실패할 수 있음 → 다음 날 다시 |
| `MacRumors` | `https://www.macrumors.com/archive/YYYY/MM/` | 목록의 날짜 | 한 달 치가 한 페이지 |
| `AppleInsider` | `https://appleinsider.com/` , `https://appleinsider.com/articles/page/N` | 기사 주소의 `/YY/MM/DD/` | 기간 시작일이 나올 때까지 N을 늘림 |
| `MacDailyNews` | `https://macdailynews.com/YYYY/MM/DD/` | 주소의 날짜 | 주말은 글이 없을 수 있음 |
| `Macworld` | `https://www.macworld.com/news` | 상대 시간만 표시 | 날짜가 불확실하면 기사를 열어 확인하고, 확인 못 하면 넣지 않음 |

## 시험했지만 뺀 곳 (2026-12-24)

- The Verge: 접근 차단
- Engadget: 애플 태그 목록에 무관한 기사가 대부분, 상대 시간만 표시
- TechCrunch: 애플 기사가 주 0~1건
- 전자신문(ETNews)·디지털투데이·ZDNet Korea: 날짜별 목록을 안정적으로 가져올 수 없음
- Bloomberg·DigiTimes: 유료

매체를 넣거나 뺄 때는 이 파일과 `data/meta.json` 의 `sources` 를 함께 고칩니다.
