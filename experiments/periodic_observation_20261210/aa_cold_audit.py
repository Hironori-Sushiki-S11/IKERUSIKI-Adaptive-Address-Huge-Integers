import json, math, platform, sys, time
from pathlib import Path
from certificate_bench import raw, inputs, baseline
from sympy import factorint, __version__ as sympy_version
from sympy.ntheory.factor_ import factor_cache

def reference(n):
    ds = [1]
    for p,e in factorint(n).items():
        ds = [d*int(p)**i for d in ds for i in range(e+1)]
    return sorted((d,n//d) for d in ds if 1<d<=math.isqrt(n))

def main():
    cohorts = {d:list(inputs(d)) for d in (10,12)}
    cohorts[15] = [r['N'] for r in baseline()[0]]
    expected = {10:(500,500),12:(500,500),15:(100,92)}
    report = {'python':sys.version,'sympy':sympy_version,'machine':platform.machine(),'cohorts':{}}
    failed = False
    for d, ns in cohorts.items():
        assert len(ns)==len(set(ns))==expected[d][0]
        assert all(len(str(n))==d for n in ns)
        rows=[]
        for i,n in enumerate(ns):
            durations={}; outputs={}
            for engine in (('aa','sympy') if i%2==0 else ('sympy','aa')):
                if engine=='sympy': factor_cache.cache_clear()
                start=time.perf_counter_ns()
                outputs[engine]=(raw if engine=='aa' else reference)(n)
                durations[engine]=time.perf_counter_ns()-start
            got,ref=outputs['aa'],outputs['sympy']
            status='unresolved' if got is None else ('complete' if got==ref else 'wrong')
            rows.append({'N':n,'status':status,'aa_pairs':got,'reference_pairs':ref,'ns':durations})
        counts={s:sum(r['status']==s for r in rows) for s in ('complete','unresolved','wrong')}
        result={'inputs':len(ns),**counts,'total_ns':{k:sum(r['ns'][k] for r in rows) for k in ('aa','sympy')},'rows':rows}
        report['cohorts'][str(d)]=result
        print(d,json.dumps({k:v for k,v in result.items() if k!='rows'}),flush=True)
        failed |= counts['wrong']!=0 or counts['complete']!=expected[d][1]
    Path(sys.argv[1]).resolve().write_text(json.dumps(report,indent=2)+'\n')
    if failed: raise SystemExit('Audit failed: wrong output or checkpoint mismatch; inspect JSON.')

if __name__=='__main__': main()
