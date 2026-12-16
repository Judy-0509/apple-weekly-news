"""데이터 규칙 검사. 오류가 있으면 종료 코드 1.
사용: python3 validate.py"""
import json, pathlib, sys, collections
B = pathlib.Path(__file__).parent
meta = json.loads((B / "data/meta.json").read_text(encoding="utf-8"))
areas = {a[0] for a in meta["areas"]} - {"all"}
err, seen = [], {}
norm = lambda u: u.rstrip("/").replace("://www.", "://")
for key, w in meta["weeks"].items():
    data = json.loads((B / w["file"]).read_text(encoding="utf-8"))
    toks = {t for tp in data["topics"] for t in tp["toks"]}
    cnt = collections.Counter()
    for i, a in enumerate(data["articles"]):
        where = f"{key}[{i}] {a.get('u', '')[:60]}"
        if not (w["from"] <= a["d"] <= w["to"]): err.append(f"기간 밖 날짜 {a['d']}: {where}")
        if a["k"] not in "ormq": err.append(f"종류 오류 {a['k']}: {where}")
        if not a["a"] or set(a["a"]) - areas: err.append(f"분야 오류 {a['a']}: {where}")
        if any(v not in (-1, 0, 1) for v in a["g"].values()): err.append(f"논조 값 오류: {where}")
        if not a["u"].startswith("http"): err.append(f"URL 오류: {where}")
        if norm(a["u"]) in seen: err.append(f"중복 URL ({seen[norm(a['u'])]}에도 있음): {where}")
        seen[norm(a["u"])] = key
        for x in a["a"]: cnt[x] += 1
        for t in a["g"]:
            if t in toks: cnt["#" + t] += 1
    for tp in data["topics"]:
        n = sum(cnt["#" + t] for t in tp["toks"])
        if tp.get("imp") not in (1, 2, 3): err.append(f"{key} 주제 {tp['key']}: imp는 1~3")
        if set(tp["areas"]) - areas: err.append(f"{key} 주제 {tp['key']}: 분야 오류")
        if n >= meta["minTopic"] and tp["key"] not in data["sum"]: err.append(f"{key} 주제 {tp['key']}: 기사 {n}건인데 요약(sum) 없음")
    print(key, w["range"], "기사", len(data["articles"]), {a: cnt[a] for a in sorted(areas)},
          "| 10건 이상 주제:", [f"{tp['key']}({sum(cnt['#' + t] for t in tp['toks'])})" for tp in data["topics"] if sum(cnt["#" + t] for t in tp["toks"]) >= meta["minTopic"]])
for e in err: print("오류:", e)
sys.exit(1 if err else 0)
