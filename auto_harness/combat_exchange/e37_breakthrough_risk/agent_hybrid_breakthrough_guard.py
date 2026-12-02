#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""agent_hybrid_breakthrough_guard.py — C32: BREAKTHROUGH_RISK_REARGUARD.

Parent: C31 (agent_hybrid_c31.py). Candidate: white-combat-0032-v1.

E37 P1 (VERIFIED): under the fair mixed composition, White presses east to the boundary (x≈365 km) while some
Black flank west through outer y-lanes to the breakthrough line (x≈50 km); White ends up on the wrong side.
Mechanism (ONE, general, legal-observation only): if a tracked Black ship has a positioned track that is WEST of
the White fleet's own forward-most USV (i.e., it has gotten behind the fleet, toward the line), redirect the
NEAREST no-target USV to intercept it (move to its predicted position) instead of pressing further east. Otherwise
keep C31 behaviour. No scenario/route/ID, no truth, no fixed positions; uses only own USV positions + legal tracks.
"""
import sys

from agent_hybrid_c31 import C31AgentMain
from agent_hybrid_split_screen import SplitScreenController
from agent_hybrid_v5 import USV_SPEED, bearing_to

POLICY_ID = "white-combat-0032-v1"
PARENT = "C31(white-combat-0031-v1)"
MECHANISM = "BREAKTHROUGH_RISK_REARGUARD"


class BreakthroughGuardController(SplitScreenController):
    def step(self, obs, tracks, legal, alloc_result, events, intent=None, mission=None):
        actions = super().step(obs, tracks, legal, alloc_result, events, intent, mission)
        us = [u for u in obs.usvs if u.get("is_alive") and u.get("position")]
        if not us:
            return actions
        fleet_front_x = max(u["position"][0] for u in us)
        # high-risk leak-on-track Black: positioned, west of the fleet front (got behind us), still east of the line
        leaks = []
        for t in tracks.values():
            if getattr(t, "is_ship", False) and getattr(t, "has_position", False) and t.is_visible(obs.now):
                tp = t.predicted_position(obs.now)
                if tp is not None and 50_000.0 < tp[0] < fleet_front_x - 20_000.0:
                    leaks.append((tp[0], t.name, tp))
        if not leaks:
            return actions
        leaks.sort()  # westernmost (closest to line) first
        # nearest no-target USV to the highest-risk leak
        pos = {u["name"]: (u["position"][0], u["position"][1]) for u in us}
        free = [n for n in pos if not self.targets.get(n) and self.state.get(n) != self.LOCKING]
        if not free:
            return actions
        _, tname, tpos = leaks[0]
        best = min(free, key=lambda n: (pos[n][0] - tpos[0]) ** 2 + (pos[n][1] - tpos[1]) ** 2)
        actions = [a for a in actions if a[0].split(" ", 1)[0] != best]
        actions.append((f"{best} 移动 target_speed={USV_SPEED:.1f} target_course={bearing_to(pos[best], tpos):.1f}", "move"))
        events.append(("BGUARD", f"{best}->{tname}(x={tpos[0]/1000:.0f}km)"))
        return actions


class BreakthroughGuardAgentMain(C31AgentMain):
    def __init__(self, use_uavs=True, max_steps=40000):
        super().__init__(use_uavs=use_uavs, max_steps=max_steps)
        from agent_hybrid_split_screen import SplitScreenController as _S
        self.usv_ctrl = BreakthroughGuardController()


if __name__ == "__main__":
    use_uavs = True
    for a in sys.argv[1:]:
        if a == "--no-uav":
            use_uavs = False
    BreakthroughGuardAgentMain(use_uavs=use_uavs).run()
