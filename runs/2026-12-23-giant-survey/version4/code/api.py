"""Public, keyless DASCH DR7 API client: giants/scripts/api.py with its own log, nb/requests.jsonl, and a budget that fetch4.py must set from the project's ledger (design item 13). Every attempt is counted.
At most 5 requests at once."""
import json, os, subprocess, threading, time
from conf import NB
LOG = NB + '/requests.jsonl'; BUDGET = 0; URL = 'https://api.starglass.cfa.harvard.edu/public/dasch/dr7/'; _l = threading.Lock(); GATE = threading.Semaphore(5); _n = 0
class CapReached(Exception): pass
def count(): return _n
def post(ep, body, tries=5):
    """Return parsed JSON, or None if every try failed."""
    global _n
    for k in range(tries):
        with _l:
            if _n >= BUDGET: raise CapReached(_n)
            _n += 1
        with GATE:
            t0 = time.time()
            r = subprocess.run(['curl', '-sS', '-m', '90', '-w', '\n%{http_code}', '-H', 'content-type: application/json', '-d', json.dumps(body), URL + ep], capture_output=True).stdout
        out, _, code = r.rpartition(b'\n'); code = code.decode()
        with _l: open(LOG, 'a').write(json.dumps(dict(t=time.strftime('%FT%TZ', time.gmtime()), ep=ep, code=code, s=round(time.time() - t0, 2), bytes=len(out))) + '\n')
        if code == '200': return json.loads(out)
        if code == '422': return None      # answer too large; asking again gives the same
        time.sleep(30 if code == '429' else 4 * (k + 1))
    return None
