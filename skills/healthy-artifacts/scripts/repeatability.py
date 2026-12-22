"""Compare independently prepared diagnostics. Never compare unlike tasks as score drift."""
from statistics import median
from collections import Counter
import json
import sys


def compare(runs):
    if len(runs)<2:
        raise ValueError('Supply two or more independent exports.')
    def signature(run):
        d=run['inputs']
        return (d['reader'],d['format'],d['purpose'],d.get('inventory',{}).get('observed'),
                [(w['task'],w.get('assessed_path'),w['coverage'],w['inventory'],w['gaps']) for w in run['results']])
    if any(signature(r)!=signature(runs[0]) for r in runs):
        return dict(comparable=False,reason='Reader, scope, inventory, path or coverage changed. Inspect inputs first.')
    checks=[]
    for group in zip(*(r['results'] for r in runs)):
        if group[0]['coverage'] not in ('Complete','Estimated'):
            checks.append(dict(task=group[0]['task'],tested=False))
            continue
        labels=[r['priced']['label'] for r in group]
        def deviation(key):
            values=[l[key] for l in labels]
            center=median(values)
            return round(max(abs(v-center)/center for v in values)*100,3)
        shares=[[r['percent'] for r in l['breakdown']] for l in labels]
        spread=max(max(series)-min(series) for series in zip(*shares))
        agreement=max(Counter(s.index(max(s)) for s in shares).values())/len(shares)
        cost,rate=deviation('headline'),deviation('mean_rate')
        checks.append(dict(task=group[0]['task'],tested=True,calorie_deviation_pct=cost,
                           rate_deviation_pct=rate,max_share_spread_points=spread,dominant_agreement=agreement,
                           within_targets=cost<=15 and rate<=10 and spread<=10 and agreement>=.8))
    return dict(comparable=True,runs=len(runs),checks=checks)


if __name__=='__main__':
    from pathlib import Path
    print(json.dumps(compare([json.loads(Path(p).read_text(encoding='utf8')) for p in sys.argv[1:]]),indent=2))
