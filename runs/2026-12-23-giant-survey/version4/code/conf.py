"""The one place that knows where data lies (config.json beside this file), how the C code is compiled, and how files are hashed.
Everything version 4 writes goes under config 'v4'. No other file in this folder names a path outside it."""
import ctypes, functools, glob, hashlib, json, os, subprocess, time
H = os.path.dirname(os.path.abspath(__file__)); C = json.load(open(H + '/config.json')); V = C['v4']
STAND, MODEL, DEV, TRIALS, LOCK, BUILD, NB, RUNS = (V + x for x in ('/stand', '/model/missmodel.json', '/dev_run', '/trials', '/lock.json', '/build', '/nb', '/runs'))
CC, FLAGS = 'gcc', ['-O3', '-mpopcnt', '-ffp-contract=off', '-shared', '-fPIC']       # no -march=native: the same answer on every machine
C_FILES = ('fade.c', 'fade3.c', 'fade4.c')
def now(): return time.strftime('%FT%TZ', time.gmtime())
def stop(m): raise SystemExit('STOP: ' + m)
def fsha(f):
    h = hashlib.sha256()
    with open(f, 'rb') as g:
        for b in iter(lambda: g.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
def many(files):
    """one hash for a list of files: names and contents"""
    h = hashlib.sha256()
    for f in sorted(files): h.update(f'{os.path.basename(f)} {fsha(f)}\n'.encode())
    return h.hexdigest()
@functools.lru_cache
def compiler(): return subprocess.run([CC, '--version'], capture_output=True, text=True).stdout.splitlines()[0]
@functools.lru_cache
def so(src):
    """compiled copy, named by the hash of the source, the flags and the compiler"""
    k = hashlib.sha256((fsha(f'{H}/{src}') + ' '.join(FLAGS) + compiler()).encode()).hexdigest()[:16]; return f'{BUILD}/{src[:-2]}_{k}.so'
def build(src):
    f = so(src)
    if not os.path.exists(f):
        os.makedirs(BUILD, exist_ok=True); t = f'{f}.{os.getpid()}'; subprocess.check_call([CC, *FLAGS, '-o', t, f'{H}/{src}', '-lm']); os.replace(t, f)
    return f
def lib(src): return ctypes.CDLL(build(src))
def code_hashes():
    """every file in this folder, so that nothing can be added unseen either"""
    return {f: fsha(f'{H}/{f}') for f in sorted(os.listdir(H)) if os.path.isfile(f'{H}/{f}')}
def so_hashes(): return {f: fsha(build(f)) for f in C_FILES}
def rule_data_hashes():
    """the data that the row rules depend on: plate colors, wrong dates, blind plates, and the field lists that say where a blind plate applies"""
    return dict(colors=fsha(C['colors']), wrong_dates=fsha(C['wrong_dates']), blind_plates=fsha(C['blind_plates']), census=hashlib.sha256('\n'.join(f'{f} {fsha(f)}' for f in sorted(glob.glob(C['census_glob']))).encode()).hexdigest())
def digest(j): return hashlib.sha256(json.dumps({k: v for k, v in j.items() if k != 'sha256'}, sort_keys=True).encode()).hexdigest()
def write(f, text, readonly=False):
    os.makedirs(os.path.dirname(f), exist_ok=True); open(f + '.tmp', 'w').write(text); os.replace(f + '.tmp', f)
    if readonly: os.chmod(f, 0o444)
