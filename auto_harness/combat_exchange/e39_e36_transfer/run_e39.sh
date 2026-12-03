#!/usr/bin/env bash
cd /root/autodl-tmp/hsystem || exit 1
PY=/root/miniconda3/envs/hsystem_env/bin/python
# Batch1: W2-main(20km) + S/EXT + L, home-assign
HSYSTEM_UAV_HOME_ASSIGN=1 $PY -u auto_harness/evaluation/parallel_runner/parallel_runner.py --strategies G1,G2,G3,G4,G5,G6,S10,S15,S20,S30,S10RW,EXTD,EXTT,L1,L2,L3,L4,L5 --seeds 43001 --policies C31 --workers 2 --epoch E39 --run-id e39_b1 --max-attempts 2
# Batch2: W2 radar30 sensitivity
HSYSTEM_UAV_HOME_ASSIGN=1 HSYSTEM_WHITE_USV_RADAR=30000 $PY -u auto_harness/evaluation/parallel_runner/parallel_runner.py --strategies G1,G2,G3,G4,G5,G6 --seeds 43001 --policies C31 --workers 2 --epoch E39 --run-id e39_b2 --max-attempts 2
