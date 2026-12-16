import json, pathlib, sys
SKILL = pathlib.Path(__file__).resolve().parent.parent
ROOT = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else pathlib.Path.cwd()
load = lambda p: json.loads(p.read_text(encoding="utf-8"))
def meta():
    p = ROOT / "data/meta.json"
    if not p.exists():
        sys.exit(f"{p} 가 없습니다. 먼저 python3 {SKILL}/scripts/init.py 를 실행하세요.")
    return load(p)
