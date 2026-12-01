#!/usr/bin/env bash
cd /root/autodl-tmp/hsystem || exit 1
HSYSTEM_WHITE_USV_RADAR=30000 HSYSTEM_UAV_HOME_ASSIGN=1 EPISODE_ID=e36_all AREA_TRACE=/tmp/opencode/e36_area.jsonl SAFETY_TRACE=/tmp/opencode/e36_safety.jsonl \
LIFECYCLE_HANDOFF_V1=0 OBS_TI_REVIVE=0 TARGET_LIFECYCLE_V2=0 \
/root/miniconda3/envs/hsystem_env/bin/python -u auto_harness/evaluation/parallel_runner/parallel_runner.py \
  --strategies M01,M02,M03,M04,M05,M06,M07,M08,M09,M10,M11,M12,M13,M14,M15,M16 \
  --seeds 43001 --policies C31 --workers 2 --epoch E36 --run-id e36_all --max-attempts 2
