"""Repeats 'analyze4.py neighbors survey' and 'fetch4.py survey' until nothing is needed. Not part of the locked code; it only calls it. Stops at 98,500 of the project's 100,000 requests."""
import json, subprocess, sys, time
C='WORK/giants/v4/code'; LOG='WORK/giants/v4/nb/requests.jsonl'; BASE=60874; n0=int(sys.argv[1]); last=None
lines=lambda: sum(1 for _ in open(LOG))
for k in range(12):
    r=subprocess.run(['python3','analyze4.py','neighbors','survey'],cwd=C,capture_output=True,text=True); out=[l for l in r.stdout.splitlines() if l.startswith('{')]
    if not out: print('STOPPED', r.stdout[-800:], r.stderr[-800:], flush=True); sys.exit(1)
    j=json.loads(out[-1]); need=j['requests_now']; used=BASE+lines()-n0; print(time.strftime('%T'),'round',k+1,'settled',j['stars_settled'],'need',need,'project used',used,flush=True)
    if not sum(need.values()): print('COMPLETE',flush=True); break
    if need==last: print('NO PROGRESS',flush=True); sys.exit(2)
    last=dict(need); r=subprocess.run(['python3','fetch4.py','survey','--project-used',str(used),'--project-cap','98500'],cwd=C,capture_output=True,text=True); print(r.stdout[-600:],r.stderr[-800:],flush=True)
