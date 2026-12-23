#!/usr/bin/env python3
"""Shared status for Claude and Davey. Standard library only. See sync/README.md.

  sync.py --me NAME check                          pull, show what's new to you, mark it read
  sync.py --me NAME ask WHO "title" [--body T] [--link PATH] [--blocks "what it holds up"]
  sync.py --me NAME claim "title" [--link PATH]    say what you're starting
  sync.py --me NAME take ID                        accept a request
  sync.py --me NAME done ID "result" [--link PATH]
  sync.py --me NAME decline ID "why"
  sync.py --me NAME note ID "text"                 comment without changing the state
  sync.py --me NAME ruling "text" [--at HH:MM] [--replaces ID ...]     Alex's decisions and rules in force
  sync.py --me NAME fact "name" "current value"    one current value per name; a new one replaces the old
  sync.py --me NAME requests N "what for"          DASCH requests used
  sync.py show                                     print STATUS.md without pulling or marking anything

One event is one new file in sync/log/, so two pushes never touch the same file.
STATUS.md is rebuilt from those files on every command. Never edit it by hand."""
import argparse, datetime as dt, glob, json, os, re, subprocess, sys, uuid
from zoneinfo import ZoneInfo
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); LOG = ROOT + '/sync/log'; SEEN = ROOT + '/sync/seen'
WHO = {'claude': 'Claude', 'davey': 'Davey'}; PRE = {'claude': 'cl', 'davey': 'da'}; TZ = ZoneInfo('America/Denver'); QUOTA = 100000

def git(*a, ok=False):
    r = subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True, env={**os.environ, 'GIT_EDITOR': 'true'})
    if r.returncode and not ok: sys.exit(f"git {' '.join(a[:3])} failed:\n{r.stderr.strip()}\nThis has NOT reached the other side. Fix this, then run the check command, which sends anything left over.")
    return r
def now(): return dt.datetime.now(TZ)
def pull():
    git('config', 'merge.regen.driver', 'true')          # STATUS.md is rebuilt, so never merged by hand
    r = git('pull', '--rebase', '--autostash', '-q', ok=True)
    if r.returncode: git('rebase', '--abort', ok=True); sys.exit('Pull failed, your files are as they were:\n' + r.stderr.strip())
def events(): return sorted((json.load(open(f, encoding='utf-8')) for f in glob.glob(LOG + '/*.json')), key=lambda e: (e['t'], e['uid']))
def seen(w):
    try: return json.load(open(f'{SEEN}/{w}.json', encoding='utf-8'))
    except FileNotFoundError: return {'t': None, 'read': []}
def when(t):
    d = dt.datetime.fromisoformat(t).astimezone(TZ); return f'{d:%b} {d.day}, {d:%H:%M}'
def newid(me, ev): return f"{PRE[me]}-{1 + max([int(e['id'].split('-')[1]) for e in ev if e.get('id', '').startswith(PRE[me] + '-')], default=0)}"
def safe(*texts):
    for x in texts:
        if x and re.search(r'/home/|/Users/|/root/|[A-Z]:\\|[\w.+-]+@[\w-]+\.\w|\b(?=\w*\d)(?=\w*[A-Za-z])[A-Za-z0-9]{40}\b(?<![0-9a-f]{40})', x): sys.exit('Stopped: this repo is public, and the text looks like it holds a local path, an email address or a key.')

def state(ev):
    it, rules, facts, req = {}, {}, {}, []; gone = {r for e in ev for r in e.get('replaces', [])}     # clocks can differ, so don't rely on order
    ev = sorted(ev, key=lambda e: e['kind'] not in ('ask', 'claim'))
    for e in ev:
        k = e['kind']
        if k in ('ask', 'claim'): it[e['id']] = {**e, 'state': 'waiting' if k == 'ask' else 'working', 'owner': e['to'] if k == 'ask' else e['by'], 'notes': []}
        elif k in ('take', 'done', 'decline', 'note') and e['ref'] in it:
            i = it[e['ref']]
            if i['state'] not in ('done', 'declined'): i['state'] = {'take': 'working', 'done': 'done', 'decline': 'declined'}.get(k, i['state']); i['upd'] = e
            if e.get('text'): i['notes'].append((e['by'], e['text']))
        elif k == 'ruling':
            if e['id'] not in gone: rules[e['id']] = e
        elif k == 'fact': facts.pop(e['name'], None); facts[e['name']] = e
        elif k == 'requests': req.append(e)
    return it, rules, facts, req

def build():
    ev = events(); it, rules, facts, req = state(ev); S = {w: seen(w) for w in WHO}; c = lambda s: str(s).replace('|', '/').replace('\n', ' ')
    link = lambda e: f" ([details]({e['link']}))" if e.get('link') else ''
    o = ['# Where things stand', '', '*Built by `sync/sync.py`. Don\'t edit this page; any change is overwritten. Times are Denver. Where another file disagrees with this page, this page is right.*', '', '## Who is where', '', '| | Last checked in | Working on | Not read yet |', '|---|---|---|---|']
    for w, n in WHO.items():
        work = [f"{i['title']} ({i['id']})" for i in it.values() if i['state'] == 'working' and i['owner'] == w]; un = [e for e in ev if e['by'] != w and e['uid'] not in S[w]['read']]
        o.append(f"| **{n}** | {when(S[w]['t']) if S[w]['t'] else 'not yet'} | {c('; '.join(work)) or 'nothing claimed'} | {len(un) or 'all read'} |")
    o += ['', '## Requests waiting', '']; w8 = [i for i in it.values() if i['kind'] == 'ask' and i['state'] in ('waiting', 'working')]
    if w8:
        o += ['| | Request | For | Asked | Read? | Holding up |', '|---|---|---|---|---|---|']
        for i in sorted(w8, key=lambda i: (not i.get('blocks'), i['t'])):
            r = 'accepted' if i['state'] == 'working' else 'read' if i['uid'] in S.get(i['to'], {'read': []})['read'] else 'not yet'
            o.append(f"| {i['id']} | {c(i['title'])}{link(i)} | {WHO.get(i['to'], 'Alex')} | {when(i['t'])} | {'' if i['to'] == 'alex' else r} | {c(i.get('blocks') or '')} |")
    else: o.append('None.')
    o += ['', '## Current results', '', '| | Now | Set |', '|---|---|---|'] + [f"| **{c(k)}** | {c(e['value'])}{link(e)} | {when(e['t'])}, {WHO[e['by']]} |" for k, e in facts.items()]
    o += ['', '## Rules and rulings in force', ''] + [f"- **{e['id']}** ({e.get('at') or when(e['t'])}, logged by {WHO[e['by']]}): {e['text']}{link(e)}" for e in rules.values()]
    m = f'{now():%Y-%m}'; tot = {w: sum(e['n'] for e in req if e.get('whose', e['by']) == w and e['month'] == m) for w in WHO}; T = sum(tot.values())
    o += ['', '## DASCH requests this month', '', f"**{T:,} of {QUOTA:,}** ({T / QUOTA:.0%}): " + ', '.join(f'{WHO[w]} {v:,}' for w, v in tot.items()) + '.']
    fin = sorted((i for i in it.values() if i['state'] in ('done', 'declined')), key=lambda i: i['upd']['t'], reverse=True)[:12]
    o += ['', '## Finished lately', ''] + ([f"- **{i['id']}** {i['title']}: {'declined. ' if i['state'] == 'declined' else ''}{i['upd'].get('text') or 'done'}{link(i['upd'])} ({WHO[i['upd']['by']]}, {when(i['upd']['t'])})" for i in fin] or ['Nothing yet.'])
    open(ROOT + '/STATUS.md', 'w', encoding='utf-8').write('\n'.join(o) + '\n')

def publish(me, msg):
    who = ['-c', f'user.name={WHO[me]}'] + (['-c', 'user.email=noreply@anthropic.com'] if me == 'claude' else [])
    for d in (LOG, SEEN): open(d + '/.gitkeep', 'a').close()
    build(); git('add', 'sync/log', 'sync/seen', 'STATUS.md'); git(*who, 'commit', '-qm', f'Sync, {WHO[me]}: {msg}', '--', 'sync/log', 'sync/seen', 'STATUS.md')
    for _ in range(8):
        if git('push', '-q', ok=True).returncode == 0: return
        r = git(*who, 'pull', '--rebase', '--autostash', '-q', ok=True)
        if r.returncode: git('rebase', '--abort', ok=True); break
        build(); git('add', 'STATUS.md'); git(*who, 'commit', '-q', '--amend', '--no-edit', '--', 'STATUS.md', ok=True)
    sys.exit('SAVED ON THIS MACHINE BUT NOT PUSHED. The other side can\'t see it yet. Run git push, or this command\'s "check", until it goes through.')

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('--me', choices=WHO); s = p.add_subparsers(dest='kind', required=True)
    s.add_parser('check'); s.add_parser('show')
    a = s.add_parser('ask'); a.add_argument('to', choices=[*WHO, 'alex']); a.add_argument('title'); a.add_argument('--body'); a.add_argument('--blocks'); a.add_argument('--link')
    a = s.add_parser('claim'); a.add_argument('title'); a.add_argument('--link')
    a = s.add_parser('take'); a.add_argument('ref'); a.add_argument('text', nargs='?')
    for k in ('done', 'decline', 'note'): a = s.add_parser(k); a.add_argument('ref'); a.add_argument('text'); a.add_argument('--link')
    a = s.add_parser('ruling'); a.add_argument('text'); a.add_argument('--at'); a.add_argument('--replaces', nargs='*', default=[]); a.add_argument('--link')
    a = s.add_parser('fact'); a.add_argument('name'); a.add_argument('value'); a.add_argument('--link')
    a = s.add_parser('requests'); a.add_argument('n', type=int); a.add_argument('text'); a.add_argument('--whose', choices=WHO, help='only for loading an opening balance')
    x = p.parse_args()
    if x.kind == 'show': build(); print(open(ROOT + '/STATUS.md', encoding='utf-8').read()); return
    if not x.me: p.error('--me claude or --me davey is needed')
    d = {k: v for k, v in vars(x).items() if v not in (None, []) and k != 'me'}; safe(*[v for v in d.values() if isinstance(v, str)])
    pull(); ev = events(); os.makedirs(LOG, exist_ok=True); os.makedirs(SEEN, exist_ok=True); me = seen(x.me); new = [e for e in ev if e['by'] != x.me and e['uid'] not in me['read']]
    if x.kind != 'check':
        if d.get('link') and not os.path.exists(f"{ROOT}/{d['link']}"): sys.exit(f"No such file in the repo: {d['link']}")
        it, rules, _, _ = state(ev)
        if 'ref' in d:
            if d['ref'] not in it: sys.exit(f"No item called {d['ref']}")
            i = it[d['ref']]
            if x.kind != 'note' and i['state'] in ('done', 'declined'): sys.exit(f"{d['ref']} is already {i['state']}")
            if x.kind == 'take' and i['owner'] != x.me: sys.exit(f"{d['ref']} is for {i['owner']}")
        if any(r not in rules for r in d.get('replaces', [])): sys.exit('--replaces names a ruling that is not in force')
        t = now(); e = {**d, 'by': x.me, 't': t.isoformat(timespec='milliseconds'), 'uid': uuid.uuid4().hex[:10]}
        if x.kind in ('ask', 'claim', 'ruling'): e['id'] = newid(x.me, ev)
        if x.kind == 'requests': e['month'] = f'{t:%Y-%m}'
        fn = f"{LOG}/{t:%Y%m%dT%H%M%S}-{x.me}-{x.kind}-{e['uid']}.json"
        with open(fn, 'w', encoding='utf-8') as fh: json.dump(e, fh, indent=1, ensure_ascii=False)
        publish(x.me, f"{x.kind} {e.get('id') or d.get('ref') or d.get('name') or ''}".strip()); print('Pushed', e.get('id') or d.get('ref') or '')
        if new: print(f'{len(new)} new from the other side. Run "check" to read.')
        return
    print(f'{len(new)} new:' if new else 'Nothing new.')
    for e in new:
        print(f"\n[{when(e['t'])}] {WHO[e['by']]} {e['kind']} {e.get('id') or e.get('ref') or ''}" + (f" for {e['to']}" if e.get('to') else ''))
        for k in ('title', 'name', 'value', 'n', 'text', 'body', 'blocks', 'replaces', 'link'):
            if e.get(k): print(f'  {k}: {e[k]}')
    it, *_ = state(ev); mine = [i for i in it.values() if i['owner'] == x.me and i['state'] in ('waiting', 'working')]
    print('\nYours to do:' if mine else '\nNothing is waiting on you.')
    for i in mine: print(f"  {i['id']} [{i['state']}] {i['title']}" + (f"  HOLDS UP: {i['blocks']}" if i.get('blocks') else ''))
    me['read'] = [e['uid'] for e in ev if e['by'] != x.me]; me['t'] = now().isoformat(timespec='seconds')
    with open(f'{SEEN}/{x.me}.json', 'w') as fh: json.dump(me, fh, indent=1)
    publish(x.me, 'checked in')
if __name__ == '__main__': main()
