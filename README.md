# 안다 비서실 — 제작 노트

안다님 전용 모바일 비서실 웹앱(`👑 안다 비서실`)과 오피스 맵 일러스트.

## 파일

| 경로 | 내용 |
|---|---|
| `office_map.png` | 오피스 맵 원본 일러스트 (1254×1254, PNG) |
| `office_map.jpg` | `build.py`가 PNG에서 만드는 내장용 JPEG (q92) |
| `app.html` | 앱 소스(템플릿). 이미지 자리는 `{{IMG}}` |
| `build.py` | `app.html` + 이미지 → `index.html`, `../downloads/anda_office.html` (base64 내장 단일 파일) |
| `index.html` | 로컬 확인용 사이트 파일 (이미지 base64 내장, `anda-office/` 폴더에서 바로 열림) |
| `shot.py` / `final_shots.py` / `verify.py` | Playwright 검증·스크린샷 스크립트 |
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
7. **배지 좌표**: 각 `.badge`의 `style="--x:..%;--y:..%"` — 이미지 대비 백분율. 좌표를 바꾸면 360/390/430px에서 배지가 겹치지 않는지 `verify.py`로 확인.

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

`verify.py` 최종 결과: 320·360·390·430px 및 768·1280px에서 배지 겹침 0, 가로 스크롤 없음, 콘솔 에러 0. 메모 추가/체크/삭제/새로고침 유지, 움직임 토글 유지, 배지 8개 모두 시트 열림 확인.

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

`manifest.json`(standalone, 테마 #7B5035)과 `icon-192/512.png`(오피스 맵의 연분홍 캐릭터 크롭), `sw.js`(service worker)가 들어 있어 주소창 없는 앱처럼 열립니다. `sw.js`는 화면(HTML)은 네트워크 우선이라 업데이트가 바로 반영되고, 인터넷이 없을 때만 캐시를 씁니다.

> 저장소 이름을 바꾸면 주소도 바뀝니다(예: `Anda` → `anda-office`). 그때는 `deploy.sh`의 `REPO`·`SITE`와 이 문서의 주소도 같이 고치고, 홈 화면 아이콘은 지우고 다시 추가하면 됩니다.

## 만든 날

2026-11-28 (토) · 얀
