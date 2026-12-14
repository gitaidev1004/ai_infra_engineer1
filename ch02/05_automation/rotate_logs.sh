#!/bin/bash
# rotate_logs.sh - 오래된 로그를 압축하고 더 오래된 것은 지운다.
set -euo pipefail

LOG_DIR="${LOG_DIR:-/var/log/aiapi}"
GZ_AFTER=1               # 하루 지난 .log 를 압축
DEL_AFTER=14             # 2주 지난 .gz 를 삭제
STAMP="$(date '+%F %T')"

[ -d "${LOG_DIR}" ] || { echo "${STAMP} [오류] 폴더 없음: ${LOG_DIR}" >&2; exit 1; }

gz=0
while IFS= read -r -d '' f; do gzip -f "$f"; gz=$((gz + 1)); done \
    < <(find "${LOG_DIR}" -type f -name '*.log' -mtime "+${GZ_AFTER}" -print0)

rm_n=0
while IFS= read -r -d '' f; do rm -f "$f"; rm_n=$((rm_n + 1)); done \
    < <(find "${LOG_DIR}" -type f -name '*.gz' -mtime "+${DEL_AFTER}" -print0)

echo "${STAMP} 압축 ${gz}건 / 삭제 ${rm_n}건 / 현재 $(du -sh "${LOG_DIR}" | awk '{print $1}')"
