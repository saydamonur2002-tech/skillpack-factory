"""Test-only bridge. Trusted fixture data, exact original package CLIs. Not the production Runner."""
import base64, hashlib, json, os, pathlib, resource, subprocess, sys, tempfile, zipfile
ROOT=pathlib.Path(__file__).resolve().parent.parent
CAT=ROOT.parent.parent/'chain'/'catalog'
PLANS=pathlib.Path(os.environ['SKILLPACK_TEST_PLANS'])
ROUTES=json.loads((ROOT/'data/factory-routes.json').read_bytes())['routes']
sha=lambda b:hashlib.sha256(b).hexdigest()
def cpu():return sum(sum(resource.getrusage(x)[:2]) for x in (resource.RUSAGE_SELF,resource.RUSAGE_CHILDREN))
def main():
    q=json.load(sys.stdin);job=q['job'];tid=job.removeprefix('sp03-').replace('-','.');route=ROUTES[tid]
    assert route['job']==job
    raw=(PLANS/(job+'.plan.json')).read_bytes();assert sha(raw)==route['plan_sha256']
    p=json.loads(raw);inputs=q['inputs'];assert set(inputs)==set(route['inputs']);steps={}
    def resolve(ref):
        x={'inputs':inputs,'steps':steps}
        for k in ref.split('.'):x=x[k]
        return x
    env=dict(os.environ);env['PYTHONPATH']=str(ROOT/'test/python-deps')+(os.pathsep+env['PYTHONPATH'] if env.get('PYTHONPATH') else '');env['PYTHONDONTWRITEBYTECODE']='1'
    with tempfile.TemporaryDirectory() as td:
        tmp=pathlib.Path(td)
        for s in p['steps']:
            spec=s['skill'];name=spec['name'];archive=CAT/f'{name}-{spec["version"]}.zip';assert sha(archive.read_bytes())==spec['archive_sha256']
            with zipfile.ZipFile(archive) as z:
                assert all((tmp/n).resolve().is_relative_to(tmp.resolve()) for n in z.namelist());z.extractall(tmp)
            args={**{k:resolve(v) for k,v in s.get('bind',{}).items()},**s.get('params',{})}
            r=subprocess.run([sys.executable,str(tmp/name/'tool/main.py')],input=json.dumps(args,ensure_ascii=False).encode(),capture_output=True,env=env,timeout=30)
            if r.returncode!=0:raise RuntimeError(f'{name} exit {r.returncode}: {r.stdout.decode()[:200]} {r.stderr.decode()[:200]}')
            body=json.loads(r.stdout);assert body['ok'] is True;steps[s['id']]=body
        out={}
        for k,s in p['outputs'].items():
            val=resolve(s['from'])
            if s['encoding']=='base64':
                b=base64.b64decode(val,validate=True);out[k]={'encoding':'base64','file_name':s['file_name'],'content_base64':val,'sha256':sha(b),'bytes':len(b)}
            else:out[k]=val
    return out,len(p['steps'])
if __name__=='__main__':
    start=cpu()
    try:
        result,count=main();print(json.dumps({'ok':True,'result':result,'calls':count,'cpu_seconds':cpu()-start,'peak_child_rss_kib':resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss},ensure_ascii=False))
    except Exception as e:print(json.dumps({'ok':False,'error':f'{type(e).__name__}: {e}','cpu_seconds':cpu()-start},ensure_ascii=False));sys.exit(2)
