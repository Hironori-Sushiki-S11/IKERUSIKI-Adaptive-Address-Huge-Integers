"""python AA_geometric_cut.py > AA_geometric_results.json ; Python 3 + NumPy."""
import json
from itertools import permutations
from math import isqrt
from statistics import median
from time import perf_counter
from AA_stride_scaling import AXES, master, masks, run, trial

M = 1680
SMALL = (3,5,7,*AXES)

def cut(ns,rows,patterns,early):
    answers = []
    reads = exact = 0
    for n in ns:
        r = n
        small_divisors = [1]
        for p in SMALL:
            if r%p:
                continue
            if early:
                break
            old = small_divisors[:]
            power = 1
            while r%p==0:
                r //= p
                power *= p
                small_divisors.extend(d*power for d in old)
        else:
            pairs = []
            if r >= 41**2:
                lo,hi = isqrt(r-1)+1,(r+41**2)//82
                filters = [(p,patterns[p][r%p]) for p in AXES]
                for residue in rows[r%M]:
                    start = lo+(residue-lo)%M
                    live = (1<<max(0,(hi-start)//M+1))-1
                    for p,mask in filters:
                        if not live:
                            break
                        live &= mask[start%p]
                        reads += 1
                    while live:
                        bit = live & -live
                        live ^= bit
                        x = start+M*(bit.bit_length()-1)
                        d = x*x-r
                        y = isqrt(d)
                        exact += 1
                        if y*y==d:
                            pairs.append((x-y,x+y))
                            if early:
                                break
                    if early and pairs:
                        break
            if r!=n:
                divisors = {1,r}
                for a,b in pairs:
                    divisors.update((a,b))
                pairs = []
                for s in small_divisors:
                    for t in divisors:
                        f = s*t
                        if 1<f and f*f<=n:
                            pairs.append((f,n//f))
            answers.append(pairs)
            continue
        answers.append([(p,n//p)])
    return answers,reads,exact

def main():
    rows = master(M)
    result = {}
    for start in (1000001,10000001):
        ns = range(start,start+1000,2)
        width = ((ns[-1]+9)//6-isqrt(ns[0]-1)-1)//M+1
        tables = masks(M,AXES,width)
        short_width = (ns[-1]+41**2)//82//M+1
        short_patterns = masks(M,AXES,short_width)[0]
        truth = trial(ns,False)[0]
        for early in (False,True):
            jobs = {'trial':lambda:trial(ns,early),
                    'previous':lambda:run(ns,M,rows,AXES,tables,True,early),
                    'cut':lambda:cut(ns,rows,short_patterns,early)}
            samples = {k:[] for k in jobs}
            metrics = {}
            order = tuple(jobs)
            rounds = [order]+list(permutations(order))+[order,order[::-1]]
            for i,schedule in enumerate(rounds):
                for k in schedule:
                    begin = perf_counter()
                    answers,reads,exact = jobs[k]()
                    ms = (perf_counter()-begin)*1000
                    assert len(answers)==len(truth)
                    for got,ref in zip(answers,truth):
                        if early:
                            assert len(got)==int(bool(ref)) and all(v in ref for v in got)
                        else:
                            assert sorted(got)==ref
                    if i:
                        samples[k].append(ms)
                    metrics[k] = [reads,exact]
            result[f'{start}/{early}'] = {k:dict(mask=metrics[k][0],exact=metrics[k][1],
                ms=median(v),speed=median(samples['trial'])/median(v),samples=v) for k,v in samples.items()}
    print(json.dumps(result,indent=2))
if __name__=='__main__':
    main()
