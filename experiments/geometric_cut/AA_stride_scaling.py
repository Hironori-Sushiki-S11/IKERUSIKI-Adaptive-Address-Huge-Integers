"""Python 3 + NumPy. Run: python AA_stride_scaling.py > results.json"""
from array import array
from fractions import Fraction
import json
from math import isqrt
import platform
from statistics import median
import sys
from time import perf_counter
import numpy as np

AXES = (11,13,17,19,23,29,31,37)

def master(m):
    squares = np.arange(m, dtype=np.int32)**2 % m
    qr = np.zeros(m, dtype=bool)
    qr[squares] = True
    # Two adjacent periods allow each residue query by nonnegative indexing.
    qr = np.tile(qr, 2)
    indices = squares + m
    rows = []
    for r in range(m):
        survivors = np.flatnonzero(qr[indices-r]).astype(np.uint16)
        row = array('H')
        row.frombytes(survivors.tobytes())
        rows.append(row)
    return rows

def masks(m, axes, width):
    patterns, scores = {}, {}
    for p in axes:
        squares = {x*x%p for x in range(p)}
        repeats = ((1 << (p*((width+p-1)//p)))-1)//((1<<p)-1)
        patterns[p], scores[p] = [], []
        for r in range(p):
            keep = [(x*x-r)%p in squares for x in range(p)]
            scores[p].append(abs(Fraction(2*sum(keep),p)-1))
            patterns[p].append([sum(int(keep[(s+m*j)%p])<<j for j in range(p))*repeats
                                for s in range(p)])
    return patterns,scores

def run(ns,m,rows,axes,tables,adaptive,early):
    patterns,scores = tables
    reads = exact = 0
    answers = []
    for n in ns:
        lo,hi = isqrt(n-1)+1,(n+9)//6
        order = sorted(axes,key=lambda p:(scores[p][n%p],p)) if adaptive else axes
        filters = [(p,patterns[p][n%p]) for p in order]
        pairs = []
        for residue in rows[n%m]:
            start = lo+(residue-lo)%m
            width = (hi-start)//m+1
            live = (1<<max(0,width))-1
            for p,table in filters:
                if not live:
                    break
                live &= table[start%p]
                reads += 1
            while live:
                bit = live & -live
                live ^= bit
                x = start+m*(bit.bit_length()-1)
                d = x*x-n
                y = isqrt(d)
                exact += 1
                if y*y==d:
                    pairs.append((x-y,x+y))
                    if early:
                        break
            if early and pairs:
                break
        answers.append(pairs)
    return answers,reads,exact

def trial(ns,early):
    out = []
    for n in ns:
        pairs = []
        for p in range(3,isqrt(n)+1,2):
            if n%p==0:
                pairs.append((p,n//p))
                if early:
                    break
        out.append(pairs)
    return out,0,0

def bench(ns,configs,early):
    truth = trial(ns,False)[0]
    jobs = {key:(lambda args=args:run(ns,*args,early)) for key,args in configs.items()}
    jobs['trial'] = lambda:trial(ns,early)
    raw = {key:[] for key in jobs}
    metrics = {}
    keys = list(jobs)
    # One warm-up, then balanced rotations and their reverses.
    orders = [keys[i:]+keys[:i] for i in range(len(keys))]
    for idx,order in enumerate([keys]+orders+[o[::-1] for o in orders]):
        for key in order:
            t = perf_counter()
            ans,reads,exact = jobs[key]()
            ms = (perf_counter()-t)*1000
            assert len(ans)==len(truth)
            for got,ref in zip(ans,truth):
                if early:
                    assert bool(got)==bool(ref) and all(g in ref for g in got)
                else:
                    assert sorted(got)==ref
            if idx:
                raw[key].append(ms)
            metrics[key] = [reads,exact]
    return {k:dict(masks=metrics[k][0],exact=metrics[k][1],median_ms=median(v),samples_ms=v) for k,v in raw.items()}

if __name__=='__main__':
    masters = {}
    result = dict(python=sys.version,numpy=np.__version__,platform=platform.platform(),maps={},runs={})
    for m in [1680,18480]:
        t = perf_counter()
        rows = master(m)
        ms = (perf_counter()-t)*1000
        masters[m] = rows
        result['maps'][m] = dict(ms=ms,rows=m,entries=sum(map(len,rows)),resident_bytes=sys.getsizeof(rows)+sum(map(sys.getsizeof,rows)))
    for start,count in [(100001,1000),(1000001,500),(10000001,500)]:
        ns = range(start,start+2*count,2)
        cfg = {}
        for label,m,axes in [('1',1680,AXES[:4]),('2',1680,AXES),('3',18480,AXES[1:])]:
            if count==1000 and label!='1':
                continue
            width = ((ns[-1]+9)//6-isqrt(ns[0]-1)-1)//m+1
            tables = masks(m,axes,width)
            base = (m,masters[m],axes,tables)
            cfg[label] = (*base,True)
            if count==1000:
                cfg['C0'] = (*base,False)
        for early in ([False,True] if count==1000 else [False]):
            result['runs'][f'{start}/{early}'] = bench(ns,cfg,early)
    print(json.dumps(result,indent=2))
