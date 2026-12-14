#!/bin/bash
# health_check.sh - 서버 상태를 점검해 보고서를 남긴다.
#   사용법: ./health_check.sh [출력파일]
set -euo pipefail

DISK_WARN=85                   # 디스크 사용률 경고 기준(%)
MEM_WARN=85                    # 메모리 사용률 경고 기준(%)
LOAD_WARN=1.0                  # 코어당 부하 경고 기준
PATHS=("/" "/var" "/home")
SERVICES=("ssh" "cron")
REPORT="${1:-/tmp/health_$(date '+%Y%m%d_%H%M%S').log}"
WARN=0

log()  { echo "$*" | tee -a "${REPORT}"; }
warn() { WARN=$((WARN + 1)); log "  !! 경고: $*"; }

check_load() {
    local c l p
    c="$(nproc)"; l="$(awk '{print $1}' /proc/loadavg)"
    p="$(awk -v l="$l" -v c="$c" 'BEGIN {printf "%.2f", l/c}')"
    log "[CPU] 코어 ${c}개 / 1분 부하 ${l} / 코어당 ${p}"
    awk -v p="$p" -v w="${LOAD_WARN}" 'BEGIN {exit !(p >= w)}' && warn "부하 ${p}"
    return 0
}

check_memory() {
    local t a pct
    t="$(awk '/^MemTotal:/ {print $2}' /proc/meminfo)"
    a="$(awk '/^MemAvailable:/ {print $2}' /proc/meminfo)"
    pct=$(( (t - a) * 100 / t ))
    log "[MEM] 전체 $((t/1024))MB / 가용 $((a/1024))MB / 사용률 ${pct}%"
    [ "${pct}" -ge "${MEM_WARN}" ] && warn "메모리 ${pct}%"
    return 0
}

check_disk() {
    local pct
    for p in "${PATHS[@]}"; do
        [ -d "$p" ] || continue
        pct="$(df -P "$p" | awk 'NR==2 {gsub("%","",$5); print $5}')"
        log "$(printf '[DISK] %-8s %3s%%' "$p" "$pct")"
        [ "${pct}" -ge "${DISK_WARN}" ] && warn "$p ${pct}%"
    done
    return 0
}

check_services() {
    for s in "${SERVICES[@]}"; do
        systemctl is-active --quiet "$s" 2>/dev/null \
            && log "[SVC] $s : active" \
            || { log "[SVC] $s : inactive"; warn "$s 가 동작하지 않는다."; }
    done
}

main() {
    : > "${REPORT}"
    log "===== 점검 보고서  $(hostname)  $(date '+%F %T') ====="
    check_load; check_memory; check_disk; check_services
    [ "${WARN}" -eq 0 ] && log "[결과] 모두 정상" || log "[결과] 경고 ${WARN}건"
    [ "${WARN}" -eq 0 ]
}

main "$@"
