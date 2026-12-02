# -*- coding: utf-8 -*-
import sys
sys.path.insert(0,"/root/autodl-tmp/hsystem")
from agent_hybrid_breakthrough_guard import BreakthroughGuardController, BreakthroughGuardAgentMain
from agent_hybrid_split_screen import SplitScreenController
class T:
    is_ship=True; has_position=True
    def __init__(s,x,y): s.x=x;s.y=y; s.name="b1"
    def is_visible(s,now): return True
    def predicted_position(s,now): return (s.x,s.y)
class O:
    def __init__(s,usvs): s.usvs=usvs; s.uavs=[]; s.passive=[]; s.now=0.0
class L:
    def can_move(s,*a): return True
    def can_lock(s,*a): return True
def test_subclass(): assert issubclass(BreakthroughGuardController, SplitScreenController)
def test_agent(): assert isinstance(BreakthroughGuardAgentMain(use_uavs=True).usv_ctrl, BreakthroughGuardController)
def test_rearguard_intercepts_leak():
    c=BreakthroughGuardController(); c.targets={}; c.state={}
    obs=O([{"name":"white_usv1","is_alive":True,"position":(300000.0,0.0)},
           {"name":"white_usv2","is_alive":True,"position":(300000.0,20000.0)}])
    tracks={"b1":T(150000.0,0.0)}  # west of fleet front (300km), east of line
    acts=c.step(obs,tracks,L(),{},[])
    # one USV should be redirected toward the leak (course ~270 west)
    courses=[a for a in acts if a[0].startswith("white_usv")]
    assert any("target_course=2" in a[0] for a in courses), courses
def _all():
    fns=[v for k,v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    p=0
    for f in fns:
        try: f(); p+=1
        except Exception as e: print("FAIL",f.__name__,repr(e))
    print(f"passed={p}/{len(fns)}"); return p==len(fns)
if __name__=="__main__": sys.exit(0 if _all() else 1)
