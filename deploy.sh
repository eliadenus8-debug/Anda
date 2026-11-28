#!/usr/bin/env bash
# 안다 비서실 — GitHub Pages 배포/업데이트 한 번에
# 사용법: bash anda-office/deploy.sh ["커밋 메시지"]
set -euo pipefail

REPO="eliadenus8-debug/anda-office"
SITE="https://eliadenus8-debug.github.io/anda-office/"
ROOT="$(cd "$(dirname "$0")" && pwd)"
MSG="${1:-안다 비서실 업데이트 $(date '+%Y-%m-%d %H:%M')}"

cd "$ROOT"

echo "▶ 1/5 빌드 (app.html + office_map → index.html)"
python3 build.py

echo "▶ 2/5 커밋"
git add -A
if git diff --cached --quiet; then
  echo "  변경 없음 — 커밋 건너뜀"
else
  git commit -m "$MSG"
fi

echo "▶ 3/5 푸시"
if ! git push -u origin main; then
  echo "  원격에 이미 커밋이 있음 — rebase 후 다시 시도"
  git pull --rebase origin main
  git push -u origin main
fi

echo "▶ 4/5 GitHub Pages 상태"
if gh api "repos/$REPO/pages" >/dev/null 2>&1; then
  echo "  이미 활성화됨"
else
  echo "  활성화 시도..."
  gh api -X POST "repos/$REPO/pages" -f build_type=legacy \
    -F 'source[branch]=main' -F 'source[path]=/' >/dev/null \
    && echo "  활성화 요청 완료" \
    || echo "  ⚠ 자동 활성화 실패 → 저장소 Settings → Pages → Branch: main / root → Save 필요"
fi

echo "▶ 5/5 배포 확인 (최대 3분 대기)"
for i in $(seq 1 36); do
  code=$(curl -s -o /dev/null -w '%{http_code}' "$SITE")
  if [ "$code" = "200" ]; then
    echo "  ✅ 200 OK — $SITE"
    exit 0
  fi
  echo "  ... HTTP $code (${i}0초) — 빌드 대기 중"
  sleep 10
done
echo "  ⚠ 아직 200이 아닙니다. Pages 빌드 로그를 확인하세요."
exit 1
