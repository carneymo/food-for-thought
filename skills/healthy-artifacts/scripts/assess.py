"""Evidence-bound workflow estimates. Read a local JSON assessment on stdin."""
import json
import sys
from calculate import evaluate
from sections import breakdown
from presentation import table, time_for, duration, chart
from pathlib import Path

PHASES = ('orient','engage','reorient','resume')
FACTORS = ('language','density','structure','ambiguity','visual','interaction')
# Seconds per unit. Experimental starting assumptions, never measured behavior.
ANCHORS = {'prose':(25,33), 'technical':(33,55), 'close':(55,100),
           'term':(10,30), 'diagram':(30,90), 'legend':(10,25),
           'compare':(15,30), 'reconcile':(30,90), 'decide':(20,45),
           'record':(3,5), 'revisit':(10,30)}


def required(test,message):
    if not test:
        raise ValueError(message)


def present(s):
    return isinstance(s,str) and bool(s.strip())


def price(unit):
    # A unit describes one repeatable encounter with one or more exclusive steps.
    for item in unit['activities']:
        phase,activity,levels,anchor,quantity = item[:5]
        required(phase in PHASES and type(activity) is int and 1<=activity<=4,
                 'Use a phase and an intellectual operation 1 through 4.')
        required(isinstance(levels,list) and len(levels)==4,'Rate the four factors.')
        required(type(quantity) in (float,int) and 0<quantity<=1e6,'Invalid quantity.')
        if isinstance(anchor,list):
            required(len(anchor)==2 and present(unit.get('timing_basis')), 'Explain custom seconds.')
            seconds=anchor
        else:
            required(anchor in ANCHORS,'Unknown anchor.')
            seconds=ANCHORS[anchor]
        required(len(item) in (5,6) and (len(item)==5 or present(item[5])), 'Describe extra discernment work.')
        yield [*(v*quantity*unit['count']/60 for v in seconds),activity,levels],phase,item[5:]


def phase_view(result, phases, repairs):
    rows=result['composition'][1:]
    required(len(rows)==len(phases)==len(repairs),'One engagement phase per activity.')
    for row,phase,reason in zip(rows,phases,repairs):
        required(phase in PHASES, 'Unknown engagement phase.')
        row['phase']=phase
        row['discernment']=reason
    def subtotal(items):
        return {field:round(sum(sum(row[field])/2 for row in items),4)
                for field in ('minutes','calories')}
    result['phases']={p:subtotal([r for r in rows if r['phase']==p]) for p in PHASES}
    result['discernment_included']=subtotal([r for r in rows if r['discernment']])
    # The legacy calculator creates a zero-minute setup slot. Never present it as a fifth activity.
    result['composition']=rows
    result['label']['strip']['marks']=result['label']['strip']['marks'][1:]
    result['label']['breakdown']=result['label']['breakdown'][1:]
    for k in ('shorter','longer'):
        result[k]['orientation_minutes']=sum(r['minutes'][int(k=='longer')] for r in rows if r['phase']=='orient')
        result[k].pop('substantive_progress_at_30_pct',None)
    return result


def workflow(w,style=0):
    required(isinstance(w['gaps'],list) and present(w['task']), 'Name task and list gaps.')
    missing=list(w['gaps'])
    sampled=False
    groups=[]
    phases=[]
    repairs=[]
    inventory={}
    priced_counts={}
    counts={}
    for section in w['sections']:
        steps=[]
        for unit in section['units']:
            key=unit['name']
            required(present(key) and key not in inventory,'Use unique work-unit names.')
            count,seen,source=unit['count'],unit['inspected'],unit['source']
            required(source in ('observed','derived','estimated','unknown') and present(unit['evidence']),
                     'Supply count provenance and evidence.')
            required(type(seen) is int and seen>=0,'Invalid inspected count.')
            required((count is None and source=='unknown') or
                     (type(count) is int and 0<count<=1000000 and seen<=count and source!='unknown'),
                     'Invalid count or evidence mismatch.')
            if "kind" in unit and source in ("observed","derived"):
                kind=unit["kind"]
                counts[kind]=counts.get(kind,0)+count
            inventory[key]=[count,seen,source]
            if not seen:
                missing.append(key)
                continue
            if source in ('unknown','estimated') or (seen<count and not present(unit.get('sample_basis'))):
                missing.append(key+' (sample only)')
                unit=dict(unit,count=seen)
            elif seen<count:
                sampled=True
            priced_counts[key]=unit['count']
            required(unit['activities'],'No activities for inspected unit.')
            for step,phase,repair in price(unit):
                steps.append(step)
                phases.append(phase)
                repairs.append(repair)
        if steps:
            groups.append(dict(title=section['title'],steps=steps))
    for kind,n in w.get("expected_counts",{}).items():
        required(type(n) is int and n>0,"Expected counts must be positive integers.")
        if counts.get(kind)!=n:
            missing.append(f"{kind}: expected {n}, accounted for {counts.get(kind,0)}")
    status='Insufficient' if not groups else 'Partial' if missing else 'Estimated' if sampled else 'Complete'
    out=dict(priced_counts=priced_counts,task=w['task'],coverage=status,inventory=inventory,gaps=missing)
    if not groups:
        return out
    required(present(w['assessed_path']), 'Name the exact priced path.')
    total,rows=breakdown({'sections':groups}, return_rows=True)
    section_text=table(rows,'Effort by section',total=total)
    steps=[step for g in groups for step in g['steps']]
    if style:
        total=evaluate(dict(steps=steps,style=style))
    phase_view(total,phases,repairs)
    if status=='Partial':
        section_text=section_text.replace('**Total**','**Assessed portion**')
    out.update(assessed_path=w['assessed_path'],priced=total,calculator_steps=steps,
               sections=section_text if len(groups)>1 else None, section_rows=rows, time=time_for(total),
               phase_times={k:duration(v["minutes"]) for k,v in total["phases"].items() if v["minutes"]},
               discernment_time=duration(total["discernment_included"]["minutes"]))
    if status in ('Complete','Estimated'):
        out['workflow_calories']=total['label']['headline']
    return out


def assess(data):
    for k in ('reader','format','purpose'):
        required(present(data[k]),'Specify reader, format and purpose.')
    for factor in FACTORS:
        required(present(data['representation'][factor]),'Supply evidence or unknown for '+factor)
    tasks=data['workflows']
    required(tasks and len({w['task'] for w in tasks})==len(tasks),'Inventory every distinct workflow.')
    required(isinstance(data['inventory'],dict),'Supply the inventory.')
    for name,number in data['inventory'].get('observed',{}).items():
        if name in ('cards','questions','scenarios','items') and type(number) is int and number>0:
            required(any(w.get('expected_counts',{}).get(name)==number for w in tasks),
                     'Account for observed '+name+' in expected_counts, including inaccessible work.')
    results=[workflow(w,data.get('style',0)) for w in tasks]
    return dict(engine='1.5.0-discernment',inputs=data,results=results)


def charts(report, directory):
    directory.mkdir(parents=True, exist_ok=True)
    for i, result in enumerate(report["results"], 1):
        if not result.get("sections"):
            continue
        title = "Effort by section" + (" · partial" if result["coverage"] == "Partial" else "")
        dest = directory / f"effort-{i}.png"
        try:
            chart(result["section_rows"], dest, title, total=result["priced"])
            result["chart"] = str(dest)
        except (ImportError, OSError, ValueError) as error:
            result["chart_error"] = str(error)


if __name__=='__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--charts", type=Path)
    args = parser.parse_args()
    try:
        report = assess(json.load(sys.stdin))
        if args.charts:
            charts(report, args.charts)
        print(json.dumps(report,ensure_ascii=False,allow_nan=False,indent=2))
    except (ValueError,KeyError,IndexError,TypeError,OverflowError) as exc:
        sys.exit('Check assessment inputs: '+str(exc))
