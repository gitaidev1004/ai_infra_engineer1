# AI 서비스 운영을 위한 시스템 인프라 구축 (VOL.1) — 실습 소스코드

이 압축 파일은 교재에 수록된 소스코드를 교재와 동일한 경로로 담고 있습니다.

## 실행 환경

- 운영체제: 윈도우 10 / 윈도우 11
- 편집기: Visual Studio Code
- 파이썬: 3.13.x

## 사용 방법

1. 압축을 풀어 원하는 폴더(예: `D:\ai_infra`)에 둡니다.
2. VS Code에서 `파일 > 폴더 열기`로 그 폴더를 엽니다.
3. 교재에 적힌 터미널 명령을 그대로 입력해 실행합니다.

## 수록 파일 목록

| 경로 | 줄 수 |
|---|---|
| `ch01/01_environment/check_env.py` | 18 |
| `ch01/04_project/init_project.py` | 34 |
| `ch01/01_environment/requirements.txt` | 8 |
| `ch02/02_commands/bashrc_safe.sh` | 6 |
| `ch02/03_service/health_agent.py` | 52 |
| `ch02/03_service/health-agent.service` | 18 |
| `ch02/03_service/aiapi.service` | 15 |
| `ch02/03_service/restart-policy.conf` | 10 |
| `ch02/04_resource/aiapi-logrotate.conf` | 13 |
| `ch02/04_resource/res_report.py` | 49 |
| `ch02/05_automation/hello_server.sh` | 9 |
| `ch02/05_automation/safe_option.sh` | 14 |
| `ch02/05_automation/disk_judge.sh` | 21 |
| `ch02/05_automation/loop_func.sh` | 27 |
| `ch02/05_automation/health_check.sh` | 63 |
| `ch02/05_automation/crontab_sample.txt` | 14 |
| `ch02/05_automation/rotate_logs.sh` | 20 |
| `ch02/05_automation/health-check.timer` | 12 |
| `ch03/01_network/api_check.py` | 23 |
| `ch03/02_server_net/01-static.yaml` | 12 |
| `ch03/03_proxy/ai-api.conf` | 18 |
| `ch03/04_db_net/postgresql.conf` | 7 |
| `ch03/04_db_net/pg_hba.conf` | 6 |
| `ch03/05_zone/ssh_config` | 10 |
| `ch03/05_zone/service_map.py` | 18 |
| `ch03/06_security/99-hardening.conf` | 10 |
| `ch03/06_security/deploy-sudo` | 5 |
| `ch03/06_security/make_fw_rules.py` | 26 |
| `ch03/07_tls/ai-api-ssl.conf` | 20 |
| `ch03/08_log/scan_auth.py` | 27 |
| `ch04/01_env/check_python.py` | 12 |
| `ch04/01_env/venv_info.py` | 11 |
| `ch04/01_env/requirements.txt` | 6 |
| `ch04/01_env/show_packages.py` | 16 |
| `ch04/01_env/opstool/config.py` | 14 |
| `ch04/01_env/opstool/__init__.py` | 4 |
| `ch04/01_env/init_ops_project.py` | 17 |
| `ch04/02_sysinfo/os_info.py` | 19 |
| `ch04/02_sysinfo/cpu_usage.py` | 15 |
| `ch04/02_sysinfo/cpu_stdlib.py` | 14 |
| `ch04/02_sysinfo/mem_usage.py` | 16 |
| `ch04/02_sysinfo/disk_net.py` | 26 |
| `ch04/02_sysinfo/monitor.py` | 29 |
| `ch04/03_automation/run_cmd.py` | 18 |
| `ch04/03_automation/path_tools.py` | 18 |
| `ch04/03_automation/disk_clean.py` | 27 |
| `ch04/03_automation/health_check.py` | 27 |
| `ch04/03_automation/safe_runner.py` | 31 |
| `ch04/04_network/socket_echo.py` | 23 |
| `ch04/04_network/port_check.py` | 16 |
| `ch04/04_network/response_time.py` | 26 |
| `ch04/04_network/http_get.py` | 25 |
| `ch04/04_network/api_watch.py` | 34 |
| `ch04/05_api/hello_api.py` | 14 |
| `ch04/05_api/models.py` | 21 |
| `ch04/05_api/check_models.py` | 13 |
| `ch04/05_api/main.py` | 38 |
| `ch04/05_api/collector.py` | 20 |
| `ch04/05_api/json_server.py` | 24 |
| `ch04/05_api/fetch_status.py` | 20 |
| `ch05/01_basics/log_line_demo.py` | 14 |
| `ch05/03_logging/basic_log.py` | 12 |
| `ch05/03_logging/logger_handler.py` | 23 |
| `ch05/03_logging/json_formatter.py` | 21 |
| `ch05/03_logging/file_log.py` | 26 |
| `ch05/03_logging/timed_rotate.py` | 25 |
| `ch05/04_storage/check_storage.py` | 24 |
| `ch05/04_storage/backup_models.py` | 28 |
| `ch05/05_analysis/make_sample_log.py` | 26 |
| `ch05/05_analysis/find_errors.py` | 17 |
| `ch05/05_analysis/parse_log.py` | 36 |
| `ch05/05_analysis/classify_errors.py` | 33 |
| `ch05/05_analysis/incident_history.py` | 39 |
| `ch06/01_design/sizing.py` | 33 |
| `ch06/02_server/requirements.txt` | 6 |
| `ch06/02_server/app/config.py` | 20 |
| `ch06/02_server/app/service.py` | 25 |
| `ch06/02_server/app/main.py` | 30 |
| `ch06/02_server/app/database.py` | 38 |
| `ch06/02_server/nginx/ai-ops.conf` | 14 |
| `ch06/02_server/systemd/ai-ops-api.service` | 14 |
| `ch06/03_collect/collector.py (1/3)` | 15 |
| `ch06/03_collect/collector.py (2/3)` | 23 |
| `ch06/03_collect/collector.py (3/3)` | 11 |
| `ch06/03_collect/storage.py` | 38 |
| `ch06/03_collect/agent.py` | 41 |
| `ch06/03_collect/systemd/ai-ops-agent.service` | 12 |
| `ch06/04_ops/server_status.py` | 31 |
| `ch06/04_ops/service_check.py` | 41 |
| `ch06/04_ops/log_collect.py` | 37 |
| `ch06/04_ops/thresholds.json` | 5 |
| `ch06/04_ops/alert.py` | 53 |
| `ch06/04_ops/report.py` | 53 |
| `ch06/04_ops/opsctl.py` | 28 |
| `ch06/05_design/docs/system_diagram.md` | 14 |
| `ch06/05_design/make_docs.py` | 34 |
