# 애플 주간 뉴스

매주 월요일, 지난주 월요일부터 이번 주 월요일까지 나온 애플 관련 기사를 모아
분야별(iPhone · iPad · Mac · AI) 핵심 주제 순위와 출시 전망을 담은 **HTML 파일 한 개**로 만드는 저장소입니다.

작업은 Claude 스킬 `apple-weekly-news` 가 합니다. 스킬 안에 페이지 틀과 스크립트가 들어 있어서 누가 실행해도 같은 서식으로 나옵니다.

## 매주 월요일에 할 일

1. Claude에 이 저장소를 연결합니다.
2. 이렇게 말합니다: **"apple-weekly-news 스킬로 이번 주 작업을 해 줘. 오늘은 YYYY-MM-DD(월)이야."**
3. 끝나면 보고 내용을 읽고, 받은 `dist/apple-weekly-<연도>-<주차>.html` 을 열어 본 뒤 전달합니다.

담당자 확인 목록과 예외 상황은 [`RUNBOOK.md`](RUNBOOK.md)에 있습니다.

## 다른 사람이 쓰려면

- **이 저장소 권한이 있는 사람**: 저장소를 Claude에 연결하면 `.claude/skills/apple-weekly-news` 스킬이 함께 잡힙니다. 위 2번처럼 말하면 됩니다.
- **권한이 없거나 자기 자료로 따로 쌓고 싶은 사람**: `dist/apple-weekly-news.skill` 파일을 받아 자기 Claude에 스킬로 추가합니다(조직 설정에 따라 추가가 막혀 있을 수 있습니다). 빈 폴더나 자기 저장소에서 같은 말로 시키면 스킬이 기본 설정을 만들고 시작합니다. 이 경우 지난주 자료가 없어 첫 주에는 순위 변동 화살표가 나오지 않습니다.

스킬 꾸러미는 스킬 폴더를 고친 뒤 이렇게 다시 만듭니다.

```
cd .claude/skills && zip -r ../../dist/apple-weekly-news.skill apple-weekly-news -x "*/__pycache__/*"
```

## 직접 실행

Python 3만 있으면 되고 추가 설치는 없습니다. 저장소 맨 위 폴더에서 실행합니다.

```
python3 .claude/skills/apple-weekly-news/scripts/validate.py   # 데이터 규칙 검사
python3 .claude/skills/apple-weekly-news/scripts/build.py      # dist/ 에 HTML 생성
```

## 구성

| 경로 | 내용 |
|---|---|
| `.claude/skills/apple-weekly-news/SKILL.md` | 스킬 지침 (절차, 지켜야 할 것, 결과 서식) |
| `…/references/criteria.md` | 기사 선정·분류·순위 기준과 알려진 한계 |
| `…/references/data-format.md` | 데이터 파일 형식 |
| `…/assets/index.html` | 페이지 틀. 서식은 여기서 정해집니다 |
| `…/assets/meta.seed.json` | 새 폴더에서 시작할 때 쓰는 기본 설정 |
| `…/scripts/` | `init.py`, `validate.py`, `build.py` |
| `data/meta.json` | 주차 목록, 분야, 순위 설정, 출시 전망, 다가오는 일정 |
| `data/<연도>-W<주>.json` | 그 주의 기사, 주제, 주제 요약 |
| `dist/` | 전달용 HTML (`latest.html` 은 가장 최근 것), 소스·기준 설명 페이지(`about.html`), 스킬 꾸러미 |

## 알아 둘 점

- 기사 수는 실제 보도량이 아니라 **그 주에 검색한 범위**에 좌우됩니다. `references/criteria.md` 의 "알려진 한계"를 보세요.
- 논조, 시장 영향 등급, 주제 요약, 출시 전망의 추정 가격은 판단과 가정이 섞여 있습니다. 가정은 차트 주석에 적습니다.
- 글꼴(Pretendard)은 인터넷에서 불러옵니다. 오프라인에서는 기기 기본 글꼴로 보입니다.
- 2026-12-24(목)에 한 번 갱신했습니다. `2026-W51` 은 12.14–12.20으로 마감했고 `2026-W52` 는 12.21–12.24까지만 모은 진행 중 자료입니다. 다음 월요일 실행 때 W52를 12.28까지 채웁니다.
