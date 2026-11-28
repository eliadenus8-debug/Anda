# 안다 비서실 — 제작 노트

안다님 전용 모바일 비서실 웹앱(`👑 안다 비서실`)과 오피스 맵 일러스트.

## 오피스 맵 캐릭터 (11-29 교체)

| 자리 | 캐릭터 |
|---|---|
| 상단 중앙 지휘실 큰 책상 | **흰둥이** — 얀 자리, 노트북 보는 하얀 강아지 (앱 아이콘도 이 부분 크롭) |
| 중앙·하단 5개 책상 주변 | **짱구 + 친구들(철수·유리·훈이·맹구)** — 앉아만 있지 않고 걷고·뛰고·장난치는 모습 |
| 오른쪽 아래 라운지 | **유치원 놀이터 코너** — 미끄럼틀·알록달록 매트·블록·곰인형·드럼, 그 위에서 **짱아**가 놀고 있음 |

## 파일

| 경로 | 내용 |
|---|---|
| `office_map.png` | 오피스 맵 원본 일러스트 (1254×1254, PNG) |
| `office_map.jpg` | `build.py`가 PNG에서 만드는 내장용 JPEG (q92) |
| `app.html` | 앱 소스(템플릿). 이미지 자리는 `{{IMG}}` |
| `build.py` | `app.html` + 이미지 → `index.html`, `../downloads/anda_office.html` (base64 내장 단일 파일) |
| `index.html` | 로컬 확인용 사이트 파일 (이미지 base64 내장, `anda-office/` 폴더에서 바로 열림) |
| `shot.py` / `final_shots.py` / `verify.py` | Playwright 검증·스크린샷 스크립트 |
| `features_test.py` | 새 기능(⚡ 지시 카드·콘페티·클립보드, 📅 일정 등록·구글 캘린더 URL) 자동 검증 + 390px 폰 스크린샷 |
| `../../downloads/anda_office.html` | **최종 배포 파일** — 이 파일 하나만 있으면 오프라인에서도 동작 |
| `../../downloads/anda_office_preview.png` | 오피스 맵 탭 프리뷰 (430×932, 2배) |
| `../../downloads/anda_office_tabs.png` | 5개 탭 한눈에 보기 콜라주 |
| `../../downloads/anda_office_sheet.png` | 배지 탭 시 열리는 바텀시트 예시 |

## 고칠 곳 (오늘 수치 갱신)

`app.html` 안에서만 고치면 됩니다. `python3 anda-office/build.py`로 두 파일이 동시에 갱신됩니다.

1. **배지별 현황**: `<script>` 안 `var PARTS = {...}` — 파트마다 `emoji / name / meta / intro / rows[[아이콘, 제목, 설명]] / note`.
2. **비서현황 숫자**: `#view-status`의 `.stats` 카드 6개 + "파트 가동 상태" 목록.
3. **작업실 스케줄**: `#view-work`의 `.group` 블록(오늘 / 내일 / 이번 주 / 기다리는 중).
4. **회의실 규칙**: `#view-meet`의 `.rule` 카드.
5. **메모 프리셋**: `PRESET` 배열(사용자가 이미 저장한 메모가 있으면 덮어쓰지 않음, `localStorage` 키 `anda-office-memos-v1`).
6. **머리말 날짜**: `.date`("11-28 (토) 기준")와 `.appfoot`.
7. **배지 좌표**: 각 `.badge`의 `style="--x:..%;--y:..%"` — 이미지 대비 백분율. 좌표를 바꾸면 320/360/390/414/430px에서 배지가 겹치지 않는지 `verify.py`로 확인.

## 앱 안에서 바로 시키기 (11-29 추가)

### ⚡ 얀에게 시키기 — 작업실 탭 맨 위

- 빠른 지시 칩 4개(`블로그 3편 써줘` / `설문 응모해줘` / `리뷰 확인해줘` / `최신 상태 봐줘`) + 직접 입력창.
- **⚡ 얀에게 시키기**를 누르면 → 콘페티(캔버스 150조각, 3초) → `[안다 비서실 요청] {내용}` 문장이 클립보드로 복사 → 토스트 "복사 완료! 피클 채팅창에 붙여넣기만 하세요 ✨" → 최근 시킨 일 6건이 남고 ↺ 로 다시 복사.
- 저장 키: `localStorage.anda-office-orders-v1`.
- 클립보드가 막히는 환경이면 `execCommand('copy')`로 되돌리고, 그것도 안 되면 복사할 문장을 토스트에 그대로 띄웁니다.
- 지휘실(얀) 시트에도 `⚡ 얀에게 시키기` 버튼이 있어서 시트를 닫고 작업실 카드로 이동·포커스합니다.

### 📅 일정 등록 — 작업실 탭, 가족·일정 시트에서도 이동

- 입력: 일정 제목 / 날짜(기본 오늘) / 시작 시간(비우면 종일) / 메모.
- **📅 비서실에 등록** → ① 작업실의 `📅 내가 등록한 일정` 목록과 `localStorage.anda-office-events-v1`에 바로 추가, ② 파란 **📅 구글 캘린더에 바로 저장하기** 버튼 생성(`calendar.google.com/calendar/render?action=TEMPLATE&text=..&dates=..&ctz=Asia/Seoul`, 시간이 있으면 1시간 일정, 없으면 종일). 폰 구글 캘린더 앱에서 한 번에 저장됩니다.
- 목록의 각 항목에도 `📅 구글` 링크와 삭제(✕) 버튼이 붙습니다.

### 배지 애니메이션

`✨ 움직임 ON`일 때 파트 배지가 통통 튀고 둥실거립니다 — `bob / floaty / sway / hop` 4종을 파트별로 섞어 지휘실은 둥실, 설문·가족은 좌우 흔들, 쇼핑·대회의실은 콩콩 뛰는 식. `움직임 OFF`면 전부 멈춥니다(`prefers-reduced-motion`도 존중).

## 검증 · 스크린샷 재현

로컬에 chromium이 없어 Playwright + Debian 라이브러리를 작업 폴더에 내려받아 썼습니다.

```bash
export LD_LIBRARY_PATH=/workspace/.libs/root/usr/lib/x86_64-linux-gnu
export PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright
export TMPDIR=/workspace/.tmp/pw
python3 anda-office/build.py
python3 anda-office/verify.py       # 탭·시트·메모·움직임 토글 + 배지 겹침/가로스크롤 검사
python3 anda-office/final_shots.py  # downloads/ 프리뷰 3종 생성
```

`verify.py` 최종 결과(11-29 재확인): 320·360·390·414·430px 및 768·1280px에서 배지 겹침 0, 가로 스크롤 없음, 콘솔 에러 0. 메모 추가/체크/삭제/새로고침 유지, 움직임 토글 유지, 배지 8개 모두 시트 열림 확인.

```bash
python3 anda-office/features_test.py   # 지시 카드·콘페티·클립보드·일정 등록·구글 URL·새로고침 유지
```

## 배포 (GitHub Pages · 홈 화면 앱)

- 사이트: https://eliadenus8-debug.github.io/Anda/
- 저장소: https://github.com/eliadenus8-debug/Anda (Public)
- 나머지 파일은 `downloads/anda_office.html` 하나로도 동작합니다(오프라인용).

### 업데이트할 때

`app.html`을 고친 뒤 아래 한 줄이면 빌드 → 커밋 → 푸시 → Pages 확인까지 끝납니다.

```bash
bash anda-office/deploy.sh "무엇을 바꿨는지"
```

### 홈 화면에 추가

- **Android(Chrome)**: 사이트 접속 → 우측 상단 ⋮ → "홈 화면에 추가" (또는 "앱 설치")
- **iPhone(Safari)**: 접속 → 공유 → "홈 화면에 추가"

`manifest.json`(standalone, 테마 #7B5035)과 `icon-192/512.png`(오피스 맵 지휘실 흰둥이 크롭), `sw.js`(service worker)가 들어 있어 주소창 없는 앱처럼 열립니다. `sw.js`는 화면(HTML)은 네트워크 우선이라 업데이트가 바로 반영되고, 인터넷이 없을 때만 캐시를 씁니다.

> 저장소 이름을 바꾸면 주소도 바뀝니다(예: `Anda` → `anda-office`). 그때는 `deploy.sh`의 `REPO`·`SITE`와 이 문서의 주소도 같이 고치고, 홈 화면 아이콘은 지우고 다시 추가하면 됩니다.

## 만든 날

2026-11-28 (토) · 얀
