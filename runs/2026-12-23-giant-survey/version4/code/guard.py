"""Keeps the test search away from everything but its own files (coordinator's rule; amendment A3 of design.md). Once on(), any attempt of this process or its children to open a file, or list a folder, outside the allowed places
stops it, and so does starting another program or a network connection. Every file opened is remembered, by its real path, so a link that leads elsewhere is refused too. Python's own library files are allowed and listed as such."""
import os, site, sys, sysconfig
SEEN, REFUSED = {}, []; _read, _write, _lib, _on = (), (), (), False
class Refused(RuntimeError): pass
def _under(p, places): return any(p == a or p.startswith(a + '/') for a in places)
def _check(p, writing, listing=False):
    p = os.path.realpath(os.fsdecode(p)); lib = _under(p, _lib) or p in ('/dev/null', '/dev/urandom', '/etc/localtime') or p.startswith('/usr/share/zoneinfo')
    if not (_under(p, _write) or (not writing and _under(p, _read)) or (lib and (not writing or p == '/dev/null'))) and not (listing and lib): REFUSED.append(p); raise Refused('STOP: refused to open ' + p)
    if not listing: SEEN[p] = 'library' if lib else 'written' if writing or SEEN.get(p) == 'written' else 'read'
def _hook(event, args):
    if not _on: return
    if event == 'open' and not isinstance(args[0], int): m, f = args[1], args[2] or 0; _check(args[0], any(c in m for c in 'wax+') if isinstance(m, str) else bool(f & (os.O_WRONLY | os.O_RDWR | os.O_CREAT)))
    elif event in ('os.listdir', 'os.scandir') and not isinstance(args[0], int): _check(args[0] or '.', False, True)
    elif event in ('os.rename', 'os.remove', 'os.symlink', 'os.link'): [_check(x, True) for x in args[:2] if isinstance(x, (str, bytes))]
    elif event in ('subprocess.Popen', 'os.system', 'os.exec', 'os.posix_spawn', 'socket.connect', 'socket.getaddrinfo'): REFUSED.append(event); raise Refused('STOP: refused ' + event)
sys.addaudithook(_hook)
def on(read, write):
    global _read, _write, _lib, _on
    real = lambda x: tuple(sorted({os.path.realpath(p) for p in x if p})); v = sysconfig.get_paths(); _lib = tuple(p for p in real([v['stdlib'], v['platstdlib'], v['purelib'], v['platlib'], *site.getsitepackages(), *[p for p in sys.path if p.rstrip('/').endswith(('site-packages', 'dist-packages', 'lib-dynload')) or p.endswith('.zip')]]) if p != '/'); _read, _write = real(read), real(write); _on = True
