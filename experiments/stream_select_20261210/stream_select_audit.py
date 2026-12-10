"""Streaming Select vs archived batch; run inside extracted AA_prime_certificates.zip."""
import json,math,time,random
from pathlib import Path
from collections import Counter
import certificate_bench as c
from sympy import factorint,nextprime
from sympy.ntheory.factor_ import factor_cache
old=c.probe
counts=Counter()

def stream(n):
    root=math.isqrt(n)
    if root*root==n:return {(root,root)},0
    shift,den,digit=0,1,root
    prev,num=0,1
    early=[];checked=0
    for step in range(4096):
        counts['transitions']+=1
        prev,num=num,(digit*num+prev)%n
        shift=den*digit-shift
        den=(n-shift*shift)//den
        digit=(root+shift)//den
        signed=den if step%2 else -den
        passes=signed>0 and signed%1680 in c.b.QR
        if step<256:
            early.append((not passes,step,num,signed))
            if step==255:
                chosen=[(i,x,y) for rank,(fail,i,x,y) in enumerate(sorted(early)) if rank<32 or not fail]
                hits,_=c.b.observe(n,chosen);checked+=len(chosen)
                if hits:
                    counts['early_stop']+=1;return hits,checked
        elif passes:
            hits,_=c.b.observe(n,[(step,num,signed)]);checked+=1
            if hits:
                counts['early_stop']+=1;return hits,checked
    return set(),checked

def batch(n):
    counts['transitions']+=0 if math.isqrt(n)**2==n else 4096
    return old(n)

def main():
    cohorts={d:list(c.inputs(d)) for d in (10,12)}
    cohorts[15]=[r['N'] for r in c.baseline()[0]]
    out={}
    for d,ns in cohorts.items():
        data={k:Counter() for k in ('batch','stream','sympy')};rows=[]
        for i,n in enumerate(ns):
            outputs={};ts={}
            for key in (('batch','stream') if i%2==0 else ('stream','batch')):
                c.probe=batch if key=='batch' else stream
                counts.clear();t=time.perf_counter_ns();v=c.raw(n);elapsed=time.perf_counter_ns()-t
                outputs[key]=v;ts[key]=elapsed;data[key].update(counts);data[key]['ns']+=elapsed
            factor_cache.cache_clear();t=time.perf_counter_ns();f=factorint(n);ref=sorted(c.b.all_pairs(n,[int(p) for p,e in f.items() for _ in range(e)]));data['sympy']['ns']+=time.perf_counter_ns()-t
            for key in outputs:
                v=outputs[key];data[key]['complete']+=v is not None;data[key]['wrong']+=v is not None and v!=ref
            rows.append({'N':n,'batch':outputs['batch'] is not None,'stream':outputs['stream'] is not None,'ns':ts})
        out[str(d)]={'summary':{k:dict(v) for k,v in data.items()},'lost':sum(x['batch'] and not x['stream'] for x in rows),'gained':sum(x['stream'] and not x['batch'] for x in rows),'rows':rows}
        print(d,{k:v for k,v in out[str(d)].items() if k!='rows'},flush=True)
    (c.b.ROOT/'aa_stream_select_results.json').write_text(json.dumps(out,indent=2))
    r=random.Random(20261210);rows=[]
    for d in (20,30,40,50,70):
        a=[]
        while len(a)<10:
            p=int(nextprime(r.randrange(10**(d//2-1),10**(d//2))))
            q=int(nextprime(r.randrange(10**(d//2-1),10**(d//2))))
            n=p*q
            if p==q or len(str(n))!=d:continue
            counts.clear();t=time.perf_counter_ns();hits,_=stream(n);ns=time.perf_counter_ns()-t
            assert all(x*y==n and 1<x<n and 1<y<n for x,y in hits)
            a.append(dict(N=n,hit=bool(hits),transitions=counts['transitions'],ns=ns))
        rows.append(dict(digits=d,inputs=len(a),hits=sum(x['hit'] for x in a),transitions=sum(x['transitions'] for x in a),rows=a))
        print(d,len(a),rows[-1]['hits'],rows[-1]['transitions'])
    (c.b.ROOT/'aa_stream_scaling_results.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main()
