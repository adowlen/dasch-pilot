"""Public, keyless DASCH DR7 API client. Counts every request in requests.jsonl, hard stop at CAP.
At most 5 requests at once (thread pool of 5 in one process). Self-contained."""
import json, os, subprocess, threading, time
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); LOG = os.path.join(W, 'requests.jsonl'); CAP = 16000
URL = 'https://api.starglass.cfa.harvard.edu/public/dasch/dr7/'; _l = threading.Lock(); GATE = threading.Semaphore(5)
_n = sum(1 for _ in open(LOG)) if os.path.exists(LOG) else 0
class CapReached(Exception): pass
def count(): return _n
def post(ep, body, tries=5):
    """Return parsed JSON, or None if every try failed. Every attempt is counted."""
    global _n
    for k in range(tries):
        with _l:
            if _n >= CAP: raise CapReached(_n)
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
