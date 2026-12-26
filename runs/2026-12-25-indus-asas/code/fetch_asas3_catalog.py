import urllib.request, urllib.parse
data = urllib.parse.urlencode({'coo': '220045-5423.2', 'equinox': '2000', 'nmin': '4', 'box': '15', 'source': 'asas3', 'submit': 'Search'}).encode()
req = urllib.request.Request('https://www.astrouw.edu.pl/cgi-gp/asas_cat_input', data=data)
t = urllib.request.urlopen(req, timeout=1200).read().decode('utf-8', 'replace')
open('runs/2026-12-25-indus-asas/data/asas3_query_result.html', 'w').write(t)
print('got', len(t), 'chars')
print(t[:600])
