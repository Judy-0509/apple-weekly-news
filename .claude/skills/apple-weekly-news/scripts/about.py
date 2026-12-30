"""수집 소스와 기준을 설명하는 dist/about.html 을 만든다. 숫자는 data/ 에서 읽는다.
사용: python3 about.py [작업 폴더]"""
import collections
from common import ROOT, load, meta
m = meta()
weeks = {k: load(ROOT / w["file"]) for k, w in m["weeks"].items()}
AREA = dict(m["areas"]); IW = m["impactWeights"]; SRC = m["sources"]
def rows(k):
    w, d = m["weeks"][k], weeks[k]; fixed = w.get("method") == "fixed"
    c = collections.Counter(x for a in d["articles"] for x in a["a"])
    core = 0; ks = list(m["weeks"]); i = ks.index(k)
    pv = weeks[ks[i + 1]] if m.get("window", 1) > 1 and i + 1 < len(ks) else None
    pool = d["articles"] + (pv["articles"] if pv else [])
    for t in {t["key"]: t for t in (pv["topics"] if pv else []) + d["topics"]}.values():
        its = [a for a in pool if any(x in a["g"] for x in t["toks"])]
        core += (len({a["src"] for a in its if not a.get("via") and a["src"] in SRC}) >= m["minOutlets"]) if fixed else (len(its) >= m["minTopic"])
    return (f"<tr><td><b>{k}</b></td><td>{w['range']}</td><td>{'고정 매체 5곳' if fixed else '자유 검색 (예전 방식)'}</td>"
            f"<td class=n>{len(d['articles'])}</td>" + "".join(f"<td class=n>{c[a]}</td>" for a in ("iphone", "ipad", "mac", "ai")) +
            f"<td>{'매체 %d곳 이상' % m['minOutlets'] if fixed else '기사 %d건 이상' % m['minTopic']}</td><td class=n>{core}</td></tr>")
latest = next(iter(m["weeks"])); lw = weeks[latest]
bysrc = collections.Counter(a["src"] for a in lw["articles"])
nsearch = sum(1 for a in lw["articles"] if a.get("via"))
nsrc = len({a["src"] for a in lw["articles"] if a.get("via")})
srcn = lambda s: bysrc.get(s, 0)
HTML = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>애플 주간 뉴스는 어떻게 만들어지나</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>
:root{{--bg:#fff;--panel:#f4f5f7;--ink:#16181d;--mute:#6e737c;--line:#e4e6ea;--accent:#2f5bea;--neg:#d6453d;--warn:#fff3b0;--f:"Pretendard Variable",Pretendard,-apple-system,"Apple SD Gothic Neo","Malgun Gothic",sans-serif}}
*{{box-sizing:border-box;border-radius:0}}body{{margin:0;background:var(--bg);color:var(--ink);font-family:var(--f);font-size:16px;line-height:1.7;word-break:keep-all}}
main{{max-width:880px;margin:0 auto;padding:48px 24px 80px}}
header{{border-bottom:3px solid var(--ink);padding-bottom:22px;margin-bottom:8px}}
.eye{{font-size:12.5px;font-weight:700;letter-spacing:.08em;color:var(--accent);text-transform:uppercase}}
h1{{font-size:38px;font-weight:800;letter-spacing:-.035em;line-height:1.2;margin:8px 0 10px;text-wrap:balance}}
header p{{margin:0;color:var(--mute);max-width:62ch}}
h2{{font-size:24px;font-weight:800;letter-spacing:-.03em;margin:54px 0 6px;display:grid;grid-template-columns:44px 1fr;align-items:baseline}}
h2 i{{font-style:normal;color:var(--accent);font-variant-numeric:tabular-nums}}
h2+p,.lead{{margin:0 0 16px 44px;color:var(--mute);max-width:64ch}}
.b{{margin-left:44px}}
p{{max-width:66ch}}ul{{padding-left:20px;margin:8px 0}}li{{margin:3px 0}}
.tw{{overflow-x:auto;margin:10px 0 6px}}table{{border-collapse:collapse;width:100%;font-size:14.5px;line-height:1.5}}
th{{text-align:left;font-size:12.5px;font-weight:700;color:var(--mute);border-bottom:2px solid var(--ink);padding:8px 10px;white-space:nowrap}}
td{{border-bottom:1px solid var(--line);padding:9px 10px;vertical-align:top}}td.n,th.n{{text-align:right;font-variant-numeric:tabular-nums}}
code{{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:13px;background:var(--panel);padding:1px 5px;overflow-wrap:anywhere}}
.flow{{display:grid;grid-template-columns:repeat(6,1fr);margin:14px 0 4px;border:1px solid var(--ink)}}
.flow div{{padding:12px 12px 14px;border-left:1px solid var(--ink);font-size:13.5px;line-height:1.45}}.flow div:first-child{{border-left:0}}
.flow b{{display:block;font-size:15px;margin-bottom:2px}}.flow s{{text-decoration:none;font-size:11.5px;font-weight:700;color:var(--accent)}}
.formula{{border:1px solid var(--ink);padding:14px 18px;font-size:19px;font-weight:800;letter-spacing:-.02em;margin:12px 0;background:var(--panel)}}
.formula small{{display:block;font-size:13px;font-weight:500;color:var(--mute);letter-spacing:0;margin-top:2px}}
.tag{{display:inline-block;font-size:12px;font-weight:700;padding:1px 7px;border:1px solid var(--ink);margin-right:6px;white-space:nowrap}}
.tag.o{{background:var(--ink);color:#fff}}.tag.r{{background:#e9ebee;border-color:#c9ccd2}}.tag.m{{background:#ffe9b8;border-color:#e0b85a}}.tag.q{{background:#e8e2fb;border-color:#b9a9ee}}
.note{{border-left:3px solid var(--neg);background:#fdf3f2;padding:12px 16px;margin:14px 0;font-size:15px}}.note b{{color:var(--neg)}}
mark{{background:var(--warn);padding:0 2px}}
footer{{margin-top:60px;padding-top:16px;border-top:1px solid var(--line);font-size:13px;color:var(--mute)}}
@media(max-width:720px){{h1{{font-size:29px}}.flow{{grid-template-columns:repeat(2,1fr)}}.flow div{{border-left:0;border-top:1px solid var(--ink)}}.flow div:nth-child(-n+2){{border-top:0}}.flow div:nth-child(even){{border-left:1px solid var(--ink)}}h2{{grid-template-columns:34px 1fr}}h2+p,.lead,.b{{margin-left:0}}}}
</style></head><body><main>
<header><div class="eye">만드는 방법 · {m['asof']} 기준</div>
<h1>애플 주간 뉴스는 어떤 소스에서, 어떤 기준으로 만들어지나</h1>
<p>매주 월요일, 정해진 매체 다섯 곳과 정해진 검색어 다섯 개로 기사를 모아 분야별 핵심 주제 순위와 출시 전망을 HTML 한 장으로 만듭니다. 이 문서는 그 과정에서 무엇을 보고 무엇을 판단하는지 설명합니다.</p></header>

<h2><i>1.</i>전체 흐름</h2><p>수집부터 HTML까지 여섯 단계입니다. 3단계와 5단계에는 사람이 아니라 AI의 판단이 들어갑니다.</p>
<div class="b"><div class="flow">
<div><s>STEP 1</s><b>수집</b>고정 매체 5곳 목록 + 고정 검색어 5개</div><div><s>STEP 2</s><b>선별</b>기간·주제·중복 조건</div><div><s>STEP 3</s><b>분류</b>종류·분야·주제·논조</div>
<div><s>STEP 4</s><b>핵심 주제</b>매체 {m['minOutlets']}곳 이상</div><div><s>STEP 5</s><b>순위</b>2주 합산 × 시장 영향</div><div><s>STEP 6</s><b>묶기</b>검사 후 HTML 한 개</div></div></div>

<h2><i>2.</i>소스: 고정 매체 5곳 + 고정 검색어 5개</h2><p>기간의 모든 날짜에 대해 아래 목록 페이지를 가져와, 조건에 맞는 기사를 빠짐없이 넣습니다. 그다음 정해진 검색어로 다른 매체의 보도를 보충합니다.</p>
<div class="b"><div class="tw"><table><thead><tr><th>매체</th><th>목록 주소</th><th>날짜 확인</th><th class=n>{latest} 기사</th></tr></thead><tbody>
<tr><td><b>9to5Mac</b></td><td><code>9to5mac.com/YYYY/MM/DD/</code></td><td>주소의 날짜</td><td class=n>{srcn('9to5Mac')}</td></tr>
<tr><td><b>MacRumors</b></td><td><code>macrumors.com/archive/YYYY/MM/</code></td><td>목록에 표시된 날짜</td><td class=n>{srcn('MacRumors')}</td></tr>
<tr><td><b>AppleInsider</b></td><td><code>appleinsider.com/articles/page/N</code></td><td>기사 주소의 날짜</td><td class=n>{srcn('AppleInsider')}</td></tr>
<tr><td><b>MacDailyNews</b></td><td><code>macdailynews.com/YYYY/MM/DD/</code></td><td>주소의 날짜</td><td class=n>{srcn('MacDailyNews')}</td></tr>
<tr><td><b>Macworld</b></td><td><code>macworld.com/news</code></td><td>상대 시간만 표시. 날짜를 확인한 기사만 넣음</td><td class=n>{srcn('Macworld')}</td></tr>
</tbody></table></div>
<p><b>고정 검색어로 보충합니다.</b> 목록을 다 가져온 뒤 아래 다섯 개를 매주 똑같이 한 번씩만 검색합니다. 고정 매체 다섯 곳은 검색에서 제외하고, 주제를 따라가며 추가로 검색하지 않습니다. {latest}에는 이 방법으로 다른 매체 {nsrc}곳의 기사 {nsearch}건이 들어왔습니다.</p>
<div class="tw"><table><thead><tr><th>분야</th><th>검색어 (날짜는 그 주의 가운데 날)</th></tr></thead><tbody>
{''.join(f'<tr><td><b>{q[0]}</b></td><td><code>{q[1]}</code></td></tr>' for q in m['queries'])}</tbody></table></div>
<ul><li>넣는 조건: 게시일이 기간 안으로 명시돼 있고, 고정 매체 기사를 옮겨 쓴 것이 아닌 자체 보도이며, 주가·투자의견이나 할인·헤드라인 모음이 아닐 것.</li>
<li>화면에서는 매체 이름 옆에 "검색"으로 표시합니다. <mark>핵심 주제 조건에는 세지 않습니다.</mark> 검색 결과가 순위를 흔들지 않게 하기 위해서입니다.</li>
<li>한국어 검색어는 시험해 보니 몇 년 전 기사만 나와서 넣지 않았습니다.</li></ul>
<p><b>원출처는 어떻게 반영되나.</b> 블룸버그의 마크 거먼, ETNews, 공급망 유출자처럼 소식이 처음 나온 곳은 유료이거나 목록을 가져올 수 없습니다. 고정 매체가 그 소식을 인용해 쓴 기사로 반영됩니다.</p>
<p><b>시험했지만 뺀 곳.</b></p>
<div class="tw"><table><thead><tr><th>매체</th><th>뺀 이유</th></tr></thead><tbody>
<tr><td>The Verge</td><td>접근이 차단됨</td></tr><tr><td>Engadget</td><td>애플 태그 목록의 대부분이 무관한 기사이고 상대 시간만 표시</td></tr>
<tr><td>TechCrunch</td><td>애플 기사가 주 0~1건</td></tr><tr><td>전자신문(ETNews), 디지털투데이, ZDNet Korea</td><td>날짜별 목록을 안정적으로 가져올 수 없음</td></tr>
<tr><td>Bloomberg, DigiTimes</td><td>유료</td></tr></tbody></table></div></div>

<h2><i>3.</i>기간</h2><p>월요일에 실행해, 지난주 월요일부터 이번 주 월요일까지를 한 주로 봅니다.</p>
<div class="b"><ul><li>주차 이름은 시작 월요일이 속한 주 번호입니다. 예: 12.21(월)~12.28(월) → W52.</li>
<li>월요일은 두 주에 걸칩니다. 지난주에 이미 들어간 기사는 새 주에 다시 넣지 않습니다.</li>
<li>화면에는 최근 8주가 탭으로 보이고, 그 전 자료는 데이터로만 남습니다.</li></ul></div>

<h2><i>4.</i>넣는 기사, 빼는 기사</h2><p>목록에 있다고 다 넣지 않습니다.</p>
<div class="b"><div class="tw"><table><thead><tr><th>넣는 조건 (모두 충족)</th><th>빼는 것</th></tr></thead><tbody><tr>
<td><ul><li>게시일이 대상 기간 안</li><li>애플의 제품, 소프트웨어, AI, 생산·공급·판매에 관한 기사</li><li>이전 어떤 주에도 없는 주소</li></ul></td>
<td><ul><li>주가·투자의견, Apple TV·Music 콘텐츠, 매장 소식</li><li>제품과 무관한 소송·정치</li><li>단순 할인 기사, 액세서리 리뷰, 팟캐스트</li><li>날짜를 확인할 수 없는 페이지</li></ul></td></tr></tbody></table></div></div>

<h2><i>5.</i>분류</h2><p>기사마다 네 가지를 붙입니다. 제목과 요약을 보고 AI가 판단하며, 본문을 모두 읽지는 않습니다.</p>
<div class="b"><div class="tw"><table><thead><tr><th>항목</th><th>값과 기준</th></tr></thead><tbody>
<tr><td><b>종류</b></td><td><span class="tag o">공식</span>애플이 발표·배포·공지한 사실<br><span class="tag r">보도</span>매체의 취재·분석, 조사기관 통계<br><span class="tag m">루머</span>공급망·유출자 발 미확정 정보<br><span class="tag q">발언</span>임원 등 인물의 발언이 중심</td></tr>
<tr><td><b>분야</b></td><td>iPhone, iPad, Mac, AI. 여러 분야에 걸치면 모두 붙입니다. iOS 업데이트는 iPhone, Siri·Apple Intelligence가 중심이면 AI에도 넣습니다.</td></tr>
<tr><td><b>주제</b></td><td>같은 사건·소식을 다룬 기사끼리 묶는 이름표. 이름만 보고 내용을 알 수 있게 짓고, 지난주에도 있던 주제는 같은 이름표를 씁니다.</td></tr>
<tr><td><b>논조</b></td><td>긍정 · 중립 · 부정. 애플의 제품과 사업에 좋은 소식인지 나쁜 소식인지를 봅니다.</td></tr></tbody></table></div></div>

<h2><i>6.</i>핵심 주제와 순위</h2><p>주제가 화면 위쪽에 오르는 조건과 순서입니다.</p>
<div class="b"><p><b>핵심 주제가 되는 조건.</b> <mark>이번 주와 지난주, 2주를 합쳐</mark> 고정 매체 5곳 가운데 <mark>{m['minOutlets']}곳 이상</mark>이 다룬 주제입니다. 주 초반에는 기사가 며칠 치뿐이라 한 주만 보면 조건을 넘는 주제가 거의 없기 때문입니다. 한 매체가 여러 건을 써도 1곳으로 세고, 검색으로 들어온 매체는 세지 않습니다. 조건을 맞추려고 주제를 합치지 않으며, 못 미친 주제는 "그 밖의 기사"로 들어갑니다.</p>
<div class="formula">점수 = (이번 주 기사 수 × {m.get('recentWeight',1)} + 지난주 기사 수) × 시장 영향 가중치<small>고정 매체 기사만 셉니다 · 높음 {IW['3']}배 · 중간 {IW['2']}배 · 낮음 {IW['1']}배</small></div>
<div class="tw"><table><thead><tr><th>시장 영향</th><th>해당하는 소식</th></tr></thead><tbody>
<tr><td><b>높음</b></td><td>출시 일정, 가격, 단종·라인업 변경, 품질 문제, 생산·공급, 출하·판매 통계</td></tr>
<tr><td><b>중간</b></td><td>디자인·사양 루머, 지역 출시, 판매 정책</td></tr>
<tr><td><b>낮음</b></td><td>소프트웨어 업데이트, 임원 발언, 연구·홍보성 소식</td></tr></tbody></table></div>
<ul><li><b>분야 탭</b>: 그 분야의 핵심 주제를 점수순으로 보여 줍니다. 여러 분야에 걸친 주제는 각 분야에 모두 나옵니다.</li>
<li><b>전체 탭</b>: 각 분야의 1위들을 먼저, 다음에 2위들을 뽑는 식으로 모아 상위 5개만 보여 줍니다.</li>
<li><b>이번 주 기사가 없는 주제</b>: 지난주 기사만으로 순위에 든 주제는 "지난주 이슈"로 표시하고 흐리게 보여 줍니다. 주제마다 이번 주와 지난주 기사 수를 나눠 적습니다.</li>
<li><b>지난주 대비 화살표</b>: 같은 주제가 지난주에도 있었으면 순위 변동을 ▲▼로, 없었으면 NEW로 표시합니다.</li>
<li><b>주제 안의 기사 순서</b>: 제목에 생산·출하·판매·공급·가격·출시 등이 들어간 기사가 먼저, 그 안에서는 최신순입니다.</li>
<li><b>요약</b>: 핵심 주제마다 2~3문장으로 쓰고 핵심 구절을 <mark>노란색</mark>으로 표시합니다.</li></ul></div>

<h2><i>7.</i>출시 전망 차트</h2><p>오른쪽 차트는 기사 목록과 별개로 관리합니다.</p>
<div class="b"><ul><li>가로는 분기, 세로는 미국 시작가입니다. 전년 실제 출시(회색)와 올해 전망(검정)을 한 차트에 그립니다.</li>
<li>시기와 가격의 근거 기사는 최근 7일 것만 연결합니다.</li>
<li>가격 보도가 없으면 현행가 유지로 두고 "가정"이라고 적습니다. 매체의 추정치가 있고 인상 근거가 뚜렷하면 추정치를 쓰되 "추정"과 범위를 주석에 적습니다.</li>
<li>존재가 불확실한 모델, 시기를 알 수 없는 제품은 차트에 점으로 찍지 않고 주석으로만 답니다.</li></ul></div>

<h2><i>8.</i>주차별 현황</h2><p>방식이 중간에 바뀌어서, 주차마다 수집 방식과 핵심 주제 기준이 다릅니다.</p>
<div class="b"><div class="tw"><table><thead><tr><th>주차</th><th>기간</th><th>수집 방식</th><th class=n>기사</th><th class=n>iPhone</th><th class=n>iPad</th><th class=n>Mac</th><th class=n>AI</th><th>핵심 주제 기준</th><th class=n>핵심 주제</th></tr></thead><tbody>
{''.join(rows(k) for k in m['weeks'])}</tbody></table></div>
<p>분야별 숫자는 한 기사가 여러 분야에 걸칠 수 있어 합계가 전체보다 큽니다. 자유 검색으로 모은 주는 기사 수가 검색을 얼마나 했는지에 좌우되므로, 고정 매체 방식의 주와 직접 비교하기 어렵습니다.</p></div>

<h2><i>9.</i>알아 둘 한계</h2><p>숫자를 읽을 때 감안해야 할 점입니다.</p>
<div class="b"><div class="note"><b>판단이 들어간 값입니다.</b> 종류, 논조, 시장 영향 등급, 주제 요약은 AI가 제목과 요약을 보고 정했습니다. 순위는 이 등급에 따라 달라집니다.</div>
<ul><li>고정 매체가 모두 영어권 애플 전문 매체입니다. 종합지와 보안·경제 매체는 검색어로 일부 보충되지만 국내 매체는 여전히 빠집니다.</li>
<li>검색은 그 시점에 검색 엔진이 보여 준 결과에 달려 있어, 같은 검색어라도 날마다 결과가 조금씩 다를 수 있습니다.</li>
<li>다섯 매체가 같은 원출처를 받아쓰는 경우가 많습니다. "3곳 이상"은 독립적으로 확인됐다는 뜻이 아니라 여러 곳이 다룰 만큼 화제였다는 뜻입니다.</li>
<li>목록을 가져오지 못한 날이 있으면 그날 기사가 빠집니다. 빠진 매체와 날짜는 매주 보고에 적습니다.</li>
<li>출시 전망의 가격 일부는 유출 정보가 아닌 추정과 가정입니다. 차트 주석에서 구분합니다.</li>
<li>글꼴은 인터넷에서 불러오므로 오프라인에서는 기기 기본 글꼴로 보입니다.</li></ul></div>

<footer>애플 주간 뉴스 · 기준 문서 원본은 저장소의 <code>.claude/skills/apple-weekly-news/references/</code> 에 있습니다. 이 페이지의 숫자는 데이터 파일에서 자동으로 채워집니다.</footer>
</main></body></html>
"""
(ROOT / "dist").mkdir(exist_ok=True)
(ROOT / "dist/about.html").write_text(HTML, encoding="utf-8")
print("dist/about.html")
