"""작업 폴더에 data/meta.json 이 없을 때 기본 설정으로 시작한다.
사용: python3 init.py [작업 폴더]"""
import shutil
from common import ROOT, SKILL
dst = ROOT / "data/meta.json"
if dst.exists():
    print("이미 있음:", dst)
else:
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(SKILL / "assets/meta.seed.json", dst)
    print("만듦:", dst, "- weeks 가 비어 있고 forecasts·upcoming 은 2026-12-17 기준이니 최신 보도로 갱신하세요.")
