#!/bin/bash
# 서버의 기본 정보를 한 번에 출력하는 첫 스크립트
echo "=============================="
echo "호스트 이름 : $(hostname)"
echo "현재 사용자 : $(whoami)"
echo "현재 위치   : $(pwd)"
echo "현재 시각   : $(date '+%Y-%m-%d %H:%M:%S')"
echo "가동 시간   : $(uptime -p)"
echo "=============================="
