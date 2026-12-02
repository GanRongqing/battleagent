#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""run_agent_wrapper.py — launch W5 or C1 against a specific API port WITHOUT modifying W5/C1.

Usage: python run_agent_wrapper.py <api_port> <w5|c1>

Behavior-neutral infra wrapper: only overrides the module-level API URL (the agent's `api()`
function reads the module-global `API` at call time). No policy logic is changed; W5/C1 sources
remain untouched.
"""
import sys

import agent_hybrid_v5 as w5

api_port = sys.argv[1]
agent = sys.argv[2]
w5.API = f"http://127.0.0.1:{api_port}"

if agent == "c1":
    from agent_hybrid_combat_c1 import CombatAgentMain
    CombatAgentMain(use_uavs=True).run()
elif agent == "prelock":
    from agent_hybrid_prelock_survival import PrelockSurvivalAgentMain
    PrelockSurvivalAgentMain(use_uavs=True).run()
elif agent == "lock":
    from agent_hybrid_lock_geometry import LockFirstAgentMain
    LockFirstAgentMain(use_uavs=True).run()
elif agent == "expand":
    from agent_hybrid_allocator_expand import ExpandAgentMain
    ExpandAgentMain(use_uavs=True).run()
elif agent == "admit":
    from agent_hybrid_prelock_admission import PrelockAdmissionAgentMain
    PrelockAdmissionAgentMain(use_uavs=True).run()
elif agent == "track":
    from agent_hybrid_track_reacquire import TrackReacquireAgentMain
    TrackReacquireAgentMain(use_uavs=True).run()
elif agent == "reach":
    from agent_hybrid_reach_commit import ReachCommitAgentMain
    ReachCommitAgentMain(use_uavs=True).run()
elif agent == "sync":
    from agent_hybrid_sync_lock import SyncLockAgentMain
    SyncLockAgentMain(use_uavs=True).run()
elif agent == "demand":
    from agent_hybrid_demand_gate import DemandGateAgentMain
    DemandGateAgentMain(use_uavs=True).run()
elif agent == "budget":
    from agent_hybrid_budget_gate import BudgetGateAgentMain
    BudgetGateAgentMain(use_uavs=True).run()
elif agent == "spare":
    from agent_hybrid_spare_support import SpareSupportAgentMain
    SpareSupportAgentMain(use_uavs=True).run()
elif agent == "bearing":
    from agent_hybrid_bearing_reacquire import BearingReacquireAgentMain
    BearingReacquireAgentMain(use_uavs=True).run()
elif agent == "safeuav":
    from agent_hybrid_safe_uav_search import SafeUAVAgentMain
    SafeUAVAgentMain(use_uavs=True).run()
elif agent == "coverage":
    from agent_hybrid_coverage_floor import CoverageFloorAgentMain
    CoverageFloorAgentMain(use_uavs=True).run()
elif agent == "passive":
    from agent_hybrid_passive_recovery import PassiveRecoveryAgentMain
    PassiveRecoveryAgentMain(use_uavs=True).run()
elif agent == "trackonly":
    from agent_hybrid_passive_isolated import TrackOnlyAgentMain
    TrackOnlyAgentMain(use_uavs=True).run()
elif agent == "passive2":
    from agent_hybrid_passive_isolated import PassiveIsolatedAgentMain
    PassiveIsolatedAgentMain(use_uavs=True).run()
elif agent == "uavbounds":
    from agent_hybrid_uav_bounds import BoundedUAVAgentMain
    BoundedUAVAgentMain(use_uavs=True).run()
elif agent == "uavcov":
    from agent_hybrid_coverage_bounds import CoverageBoundsAgentMain
    CoverageBoundsAgentMain(use_uavs=True).run()
elif agent == "press":
    from agent_hybrid_press_search import PressSearchAgentMain
    PressSearchAgentMain(use_uavs=True).run()
elif agent == "retreatloss":
    from agent_hybrid_retreat_loss import StopPressAfterLossAgentMain
    StopPressAfterLossAgentMain(use_uavs=True).run()
elif agent == "bearinghome":
    from agent_hybrid_bearing_home import PassiveHomeAgentMain
    PassiveHomeAgentMain(use_uavs=True).run()
elif agent == "standoff":
    from agent_hybrid_standoff_hold import StandoffHoldAgentMain
    StandoffHoldAgentMain(use_uavs=True).run()
elif agent == "maxrange":
    from agent_hybrid_max_range import MaxRangeAgentMain
    MaxRangeAgentMain(use_uavs=True).run()
elif agent == "unlimpkg":
    from agent_hybrid_unlimited_pkg import UnlimitedPkgAgentMain
    UnlimitedPkgAgentMain(use_uavs=True).run()
elif agent == "fleetrecon":
    from agent_hybrid_fleet_recon import FleetReconAgentMain
    FleetReconAgentMain(use_uavs=True).run()
elif agent == "boundsafe":
    from agent_hybrid_boundary_safe import BoundarySafeAgentMain
    BoundarySafeAgentMain(use_uavs=True).run()
elif agent == "saferecon":
    from agent_hybrid_safe_recon import SafeReconAgentMain
    SafeReconAgentMain(use_uavs=True).run()
elif agent == "adaptive":
    from agent_hybrid_adaptive import AdaptiveAgentMain
    AdaptiveAgentMain(use_uavs=True).run()
elif agent == "splitscreen":
    from agent_hybrid_split_screen import SplitScreenAgentMain
    SplitScreenAgentMain(use_uavs=True).run()
elif agent == "c31":
    from agent_hybrid_c31 import C31AgentMain
    C31AgentMain(use_uavs=True).run()
elif agent == "c32":
    from agent_hybrid_breakthrough_guard import BreakthroughGuardAgentMain
    BreakthroughGuardAgentMain(use_uavs=True).run()
elif agent == "dbg":
    from agent_hybrid_obs_dbg import ObsDbgAgentMain
    ObsDbgAgentMain(use_uavs=True).run()
elif agent == "lifedbg":
    from agent_hybrid_lifecycle_dbg import LifeDbgAgentMain
    LifeDbgAgentMain(use_uavs=True).run()
else:
    w5.AgentMain(use_uavs=True).run()
