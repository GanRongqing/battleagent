#!/usr/bin/env bash
# E38 full historical regression (frozen C31). 3 env-batches.
cd /root/autodl-tmp/hsystem || exit 1
PY=/root/miniconda3/envs/hsystem_env/bin/python
$PY -u auto_harness/evaluation/parallel_runner/parallel_runner.py --strategies W2-1,W2-2,W2-3,W2-4,W2-5,W2-6,S10,S15,S20,S30,S10RW,EXTD,EXTT,L1,L2,L3,L4,L5,N01,N02,N03,N04,N05,N06,N07,N08,N09,N10,N11,N12,N13,N14,N15,N16 --seeds 43001 --policies C31 --workers 3 --epoch E38 --run-id e38_b1 --max-attempts 2
HSYSTEM_WHITE_USV_RADAR=30000 $PY -u auto_harness/evaluation/parallel_runner/parallel_runner.py --strategies F01,F02,F03,F04,F05,F06,F07,F08,F09,F10,F11,F12,F13,F14,F15,F16 --seeds 43001 --policies C31 --workers 2 --epoch E38 --run-id e38_b2 --max-attempts 2
HSYSTEM_WHITE_USV_RADAR=30000 HSYSTEM_UAV_HOME_ASSIGN=1 $PY -u auto_harness/evaluation/parallel_runner/parallel_runner.py --strategies M01,M02,M03,M04,M05,M06,M07,M08,M09,M10,M11,M12,M13,M14,M15,M16 --seeds 43001 --policies C31 --workers 2 --epoch E38 --run-id e38_b3 --max-attempts 2
