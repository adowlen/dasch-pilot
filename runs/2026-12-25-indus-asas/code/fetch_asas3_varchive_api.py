import urllib.request, json
url = 'https://api.varchive.app/star/10000000104791/lightcurve?survey=asas3'
d = json.loads(urllib.request.urlopen(url, timeout=120).read())
json.dump(d, open('data/asas3_varchive_lc.json', 'w'))
print('keys:', list(d.keys()))
for k, v in d.items():
    if isinstance(v, list):
        print(k, 'list len', len(v), 'first:', str(v[0])[:150])
    else:
        print(k, '=', str(v)[:150])
