"""Invia al server dei percorsi le regole per i 50cc (cinquantino.brf) e scrive regole.json.
Cosi' chi apre l'app per la prima volta le trova gia' pronte, senza aspettare l'invio.
h = impronta del file: se le regole cambiano, l'app non usa piu' quelle vecchie.

Uso: python3 tools/regole.py
"""
import hashlib
import json
import time
import urllib.request

brf = open('cinquantino.brf', 'rb').read()
req = urllib.request.Request('https://brouter.de/brouter/profile', data=brf, method='POST', headers={'User-Agent': 'cinquantino'})
for k in range(3):
    try:
        j = json.load(urllib.request.urlopen(req, timeout=90))
        break
    except (OSError, ValueError) as e:
        print('tentativo', k + 1, e)
        time.sleep(30)
else:
    raise SystemExit('server non disponibile: restano le regole di prima')
if j.get('error') or not j.get('profileid'):
    raise SystemExit(f'regole rifiutate: {j}')
json.dump({'id': j['profileid'], 'h': hashlib.sha256(brf).hexdigest(), 't': int(time.time() * 1000)}, open('regole.json', 'w'))
print('pronte:', j['profileid'])
