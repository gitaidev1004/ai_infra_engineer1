#!/bin/bash
# 반복문과 함수를 익히기 위한 연습 스크립트
set -euo pipefail

SERVICES=("ssh" "cron" "nginx")
PATHS=("/" "/home" "/var")

check_service() {
    local name="$1"
    if systemctl is-active --quiet "${name}" 2>/dev/null; then
        echo "  ${name} : 동작 중"; return 0
    fi
    echo "  ${name} : 멈춤 또는 미설치"; return 1
}

echo "--- 서비스 상태 ---"
ok=0; ng=0
for svc in "${SERVICES[@]}"; do
    if check_service "${svc}"; then ok=$((ok + 1)); else ng=$((ng + 1)); fi
done
echo "  정상 ${ok}개 / 비정상 ${ng}개"

echo "--- 디스크 사용률 ---"
for p in "${PATHS[@]}"; do
    printf "  %-8s %3s%%\n" "$p" \
        "$(df -P "$p" | awk 'NR==2 {gsub("%","",$5); print $5}')"
done
