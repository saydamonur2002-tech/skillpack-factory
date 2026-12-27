"""TEST ONLY. Execute original, SHA-verified package CLIs from accepted plan data.
This bridge is not the SkillPack isolated production Runner."""
import pathlib,hashlib,json,zipfile,tempfile,subprocess,sys,os
root=pathlib.Path(__file__).resolve().parent.parent
data=root/'data'
routes=json.loads((data/'skillpack-routes.json').read_text())
allowed={'sp03-8-1','sp03-8-17','sp03-8-18'}
req=json.load(sys.stdin);job=req['job'];inputs=req['inputs'];assert job in allowed
planfile=data/(job+'.plan.json');raw=planfile.read_bytes()
task=job.replace('sp03-','').replace('-','.')
assert hashlib.sha256(raw).hexdigest()==routes['tasks'][task]['plan_sha256']
plan=json.loads(raw);steps={}
def resolve(ref):
    x={'inputs':inputs,'steps':steps}
    for item in ref.split('.'):x=x[item]
    return x
assert set(inputs)==set(plan['inputs'])
with tempfile.TemporaryDirectory() as tmp:
    for s in plan['steps']:
        ref=s['skill'];name=ref['name'];meta=routes['skills'][name]
        archive=pathlib.Path(os.environ.get('SKILLPACK_TEST_CATALOG',root.parent.parent/'chain'/'catalog'))/f'{name}-{ref["version"]}.zip'
        assert hashlib.sha256(archive.read_bytes()).hexdigest()==ref['archive_sha256']==meta['archive_sha256']
        with zipfile.ZipFile(archive) as z:z.extractall(tmp)
        arg={**{k:resolve(v) for k,v in s['bind'].items()},**s.get('params',{})}
        env=dict(os.environ);dep=str(root/'test/python-deps')
        env['PYTHONPATH']=dep+(os.pathsep+env['PYTHONPATH'] if env.get('PYTHONPATH') else '')
        result=subprocess.run([sys.executable,str(pathlib.Path(tmp)/name/'tool/main.py')],input=json.dumps(arg,ensure_ascii=False).encode(),capture_output=True,env=env,timeout=10)
        if result.returncode!=0:raise RuntimeError(f'{name} exit {result.returncode}: {result.stdout.decode()[:500]} {result.stderr.decode()[:200]}')
        r=json.loads(result.stdout);assert r['ok'] is True;steps[s['id']]=r
    result={n:resolve(o['from']) for n,o in plan['outputs'].items()}
    print(json.dumps(result,ensure_ascii=False))
