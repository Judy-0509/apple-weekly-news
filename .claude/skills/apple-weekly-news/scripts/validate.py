"""데이터 규칙 검사. 오류가 있으면 종료 코드 1.
사용: python3 validate.py [작업 폴더]"""
import sys, collections
from common import ROOT, load, meta
m = meta()
areas = {a[0] for a in m["areas"]} - {"all"}
err, seen = [], {}
norm = lambda u: u.rstrip("/").replace("://www.", "://")
files = sorted((ROOT / "data").glob("*-W*.json"))
listed = {(ROOT / w["file"]).resolve(): (k, w) for k, w in m["weeks"].items()}
for f in files:
    data = load(f); key, w = listed.get(f.resolve(), (f.stem, None))
    toks = {t for tp in data["topics"] for t in tp["toks"]}
    cnt = collections.Counter()
    for i, a in enumerate(data["articles"]):
        where = f"{f.name}[{i}] {a.get('u', '')[:60]}"
        if w and not (w["from"] <= a["d"] <= w["to"]): err.append(f"기간 밖 날짜 {a['d']}: {where}")
        if a["k"] not in "ormq": err.append(f"종류 오류 {a['k']}: {where}")
        if not a["a"] or set(a["a"]) - areas: err.append(f"분야 오류 {a['a']}: {where}")
        if any(v not in (-1, 0, 1) for v in a["g"].values()): err.append(f"논조 값 오류: {where}")
        if not a["u"].startswith("http"): err.append(f"URL 오류: {where}")
        if not a["t"].strip() or not a["src"].strip(): err.append(f"제목·매체 비어 있음: {where}")
        if norm(a["u"]) in seen: err.append(f"중복 URL ({seen[norm(a['u'])]}에도 있음): {where}")
        seen[norm(a["u"])] = f.name
        for x in a["a"]: cnt[x] += 1
        for t in a["g"]:
            if t in toks: cnt["#" + t] += 1
    n_of = lambda tp: sum(cnt["#" + t] for t in tp["toks"])
    fixed = bool(w) and w.get("method") == "fixed"
    srcs = lambda tp: {a["src"] for a in data["articles"] if not a.get("via") and any(t in a["g"] for t in tp["toks"])}
    core = lambda tp: len(srcs(tp)) >= m.get("minOutlets", 3) if fixed else n_of(tp) >= m["minTopic"]
    if fixed:
        for a in data["articles"]:
            if a["src"] not in m.get("sources", []) and a.get("via") != "search": err.append(f"{f.name}: 고정 매체가 아님 ({a['src']}) {a['u'][:60]}")
    for tp in data["topics"]:
        if tp.get("imp") not in (1, 2, 3): err.append(f"{f.name} 주제 {tp['key']}: imp는 1~3")
        if not tp["areas"] or set(tp["areas"]) - areas: err.append(f"{f.name} 주제 {tp['key']}: 분야 오류")
        if core(tp) and tp["key"] not in data["sum"]: err.append(f"{f.name} 주제 {tp['key']}: 핵심 주제인데 요약(sum) 없음")
    if w:
        print(key, w["range"], "기사", len(data["articles"]), {a: cnt[a] for a in sorted(areas)},
              "| 핵심 주제:", [f"{tp['key']}({n_of(tp)}건/{len(srcs(tp))}곳)" for tp in data["topics"] if core(tp)])
for k, w in m["weeks"].items():
    if not (ROOT / w["file"]).exists(): err.append(f"meta.weeks {k}: 파일 없음 {w['file']}")
for e in err: print("오류:", e)
sys.exit(1 if err else 0)
