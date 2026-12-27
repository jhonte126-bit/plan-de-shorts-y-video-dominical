import json
t=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../../videos/L03_historia_cod/timing.json')))
for i,l in enumerate(t['lines']):
    o=[];last=-9
    for x,s in zip(l['t'].split(),l['w']):
        if s-last>=4 or (x[0].isupper() and s-last>=2.5): o.append(f'<{s:.1f}>');last=s
        o.append(x+' ')
    print(f"[{i}] {l['s']:.1f}-{l['s']+l['d']:.1f} "+''.join(o))
