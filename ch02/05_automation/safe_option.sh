#!/bin/bash
set -euo pipefail
# -e : 명령이 실패하면(종료 코드가 0이 아니면) 즉시 스크립트를 끝낸다.
# -u : 정의하지 않은 변수를 쓰면 오류로 처리한다.
# -o pipefail : 파이프로 이은 명령 중 하나라도 실패하면 전체를 실패로 본다.

BACKUP_DIR="/tmp/backup_demo"
mkdir -p "${BACKUP_DIR}"
echo "백업 파일을 복사한다"
cp /tmp/no_such_file.txt "${BACKUP_DIR}/" || {
    echo "   복사에 실패했다. 안전하게 중단한다." >&2
    exit 1
}
echo "여기까지 왔다면 백업이 성공한 것이다"
