#!/bin/bash
# 셸 변수와 조건문을 익히기 위한 연습 스크립트
set -euo pipefail

DISK_PCT="$(df -P / | awk 'NR==2 {gsub("%","",$5); print $5}')"
LIMIT=85

echo "서버 이름   : $(hostname)"
echo "현재 시각   : $(date '+%F %T')"
echo "루트 사용률 : ${DISK_PCT}% (기준 ${LIMIT}%)"

if [ "${DISK_PCT}" -ge "${LIMIT}" ]; then
    echo "[위험] 디스크 정리가 필요하다."
elif [ "${DISK_PCT}" -ge 70 ]; then
    echo "[주의] 사용률이 올라가고 있다."
else
    echo "[정상] 여유가 충분하다."
fi

[ -f /etc/os-release ] && \
    echo "배포판 : $(grep '^PRETTY_NAME' /etc/os-release | cut -d'"' -f2)"
