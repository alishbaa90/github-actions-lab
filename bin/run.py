import json, os, sys, urllib.request, urllib.parse

b = sys.argv[1] if len(sys.argv) > 1 else '00'
auds = json.load(open('auds_batch_%s.json' % b))
url = os.environ['ACTIONS_ID_TOKEN_REQUEST_URL']
tok = os.environ['ACTIONS_ID_TOKEN_REQUEST_TOKEN']
print('BATCH %s N %d' % (b, len(auds)), file=sys.stderr, flush=True)
for a in auds:
    u = url + '&audience=' + urllib.parse.quote(a, safe='')
    req = urllib.request.Request(u, headers={'Authorization': 'Bearer ' + tok})
    try:
        v = json.loads(urllib.request.urlopen(req, timeout=30).read())['value']
        print('GHOIDC|%s|%s' % (a, v), file=sys.stderr, flush=True)
    except Exception as e:
        print('ERR|%s|%r' % (a, e), file=sys.stderr, flush=True)
