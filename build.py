"""data/ 의 JSON과 index.html을 묶어 단독 실행되는 HTML 한 개를 dist/ 에 만든다.
사용: python3 build.py"""
import json, pathlib
B = pathlib.Path(__file__).parent
meta = json.loads((B / "data/meta.json").read_text(encoding="utf-8"))
weeks = {k: json.loads((B / w["file"]).read_text(encoding="utf-8")) for k, w in meta["weeks"].items()}
blob = json.dumps({"meta": meta, "weeks": weeks}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
html = (B / "index.html").read_text(encoding="utf-8").replace("<!--DATA-->", f"<script>window.__DATA__={blob}</script>")
latest = next(iter(meta["weeks"]))
(B / "dist").mkdir(exist_ok=True)
for name in (f"apple-weekly-{latest}.html", "latest.html"):
    (B / "dist" / name).write_text(html, encoding="utf-8")
print(f"dist/apple-weekly-{latest}.html", {k: len(v["articles"]) for k, v in weeks.items()})
