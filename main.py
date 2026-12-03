import json, os, re, sys
M = {'happy': 'yay', 'sad': 'sorry', 'tired': 'rest', 'anxious': 'breathe', 'angry': 'vent', 'excited': 'woohoo', 'lonely': 'company', 'bored': 'game'}
W = re.compile(r'[^\W_]+').findall
N = lambda s: [w for w in W(s) if w != 'I' and w[0].isupper()]
I = os.environ.get('MF_IN', '/input')
O = os.environ.get('MF_OUT', '/output')
try:
    f = sorted(x for x in os.listdir(I) if x.endswith('.in'))[0]
except Exception:
    f = ''
if f:
    d = json.load(open(os.path.join(I, f), encoding='utf-8'))
else:
    d = json.load(sys.stdin)
n, m, h, s = d['name'], d['mood'], d['history'], d['message']
u = [x[6:] for x in h if x.startswith('user: ')]
c = [x[11:] for x in h if x.startswith('companion: ')]
g = {w.lower() for w in W(s) if len(w) > 2}
r = []
for x in u:
    if any(len(w) > 2 and w.lower() in g for w in W(x)):
        r += [y for y in N(x) if y not in r]
t = 'oh %s, %s!' % (n, M[m]) + (' i remember ' + ' and '.join(r) + '.' if r else ' tell me more.')
if c and [w.lower() for w in W(t)] == [w.lower() for w in W(c[-1])]:
    t += ' again'
o = json.dumps({'reply': t, 'remember': ['met ' + y for y in N(s)]}) + '\n'
if f:
    os.makedirs(O, exist_ok=True)
    open(os.path.join(O, f[:-3] + '.out'), 'w', encoding='utf-8').write(o)
else:
    sys.stdout.write(o)
