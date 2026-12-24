"""data/ 의 JSON과 페이지 틀을 묶어 단독 실행되는 HTML 한 개를 dist/ 에 만든다.
사용: python3 build.py [작업 폴더]   (기본은 현재 폴더)"""
import json
from common import ROOT, SKILL, load, meta
m = meta()
if not m["weeks"]: raise SystemExit("meta.json 의 weeks 가 비어 있습니다. 주 파일을 먼저 추가하세요.")
weeks = {k: load(ROOT / w["file"]) for k, w in m["weeks"].items()}
blob = json.dumps({"meta": m, "weeks": weeks}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
tpl = (SKILL / "assets/index.html").read_text(encoding="utf-8")
assert "<!--DATA-->" in tpl
html = tpl.replace("<!--DATA-->", f"<script>window.__DATA__={blob}</script>")
first = next(iter(m["weeks"].values()))
name = f"apple-weekly-{first['from'][:4]}-{next(iter(m['weeks']))}.html"
(ROOT / "dist").mkdir(exist_ok=True)
for n in (name, "latest.html"): (ROOT / "dist" / n).write_text(html, encoding="utf-8")
print("dist/" + name, {k: len(v["articles"]) for k, v in weeks.items()})
import about  # dist/about.html (소스·기준 설명 페이지)도 함께 갱신
