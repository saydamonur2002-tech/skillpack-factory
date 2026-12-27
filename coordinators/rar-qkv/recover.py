import json, pathlib, collections, hashlib, zipfile, tempfile, importlib.util, os
from jsonschema import Draft202012Validator
R=pathlib.Path(__file__).resolve().parent
data=R/'data'
rows=[r for p in sorted((data/'memory/by-scope').glob('*.json')) for r in json.load(open(p))['templates'] if r['status']!='existing_skill_render_verified']
assert len(rows)==975
paths=[pathlib.Path(os.environ.get('SKILLPACK_TEST_CATALOG', R.parent.parent/'chain'/'catalog'))/'template-fill-0.1.0.zip'];assert paths[0].is_file()
assert hashlib.sha256(paths[0].read_bytes()).hexdigest()=='a8a0169119dedb77ccb56f54621308e986831b9514b0f45f6b96a44ce77c45fb'
tmp=tempfile.TemporaryDirectory()
with zipfile.ZipFile(paths[0]) as z:z.extractall(tmp.name)
p=pathlib.Path(tmp.name)/'template-fill/tool/main.py'
spec=importlib.util.spec_from_file_location('actual_fill',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
schema=json.load(open(pathlib.Path(tmp.name)/'template-fill/schema/input.schema.json'))
validator=Draft202012Validator(schema)
ref='https://github.com/garbas/vim-snipmate/blob/1331cfe8cbf9b9d79f4b60c1afc211b77c181ad4/doc/SnipMate.txt'
out=[]
for row in rows:
    values={};bindings={};segments=[];reviews=[];expected=[]
    for x in row['micro_steps']:
        k=x['kind'];i=x['step'];raw=x['raw']
        if k=='literal':
            name='fixed_'+str(i);values[name]=raw
        elif k=='escape' and x.get('supported'):
            name='fixed_'+str(i);values[name]=x['decoded']
        elif k=='escape' and raw=='\\\n':
            name='fixed_'+str(i);values[name]=''
        elif k in ('tabstop','placeholder'):
            name=x['binding'];bindings.setdefault(name,{'source_slot':x['slot'],'type':'string','kind':'explicit_parent_override' if k=='placeholder' and not x.get('flat') else 'explicit_slot','source_rule':'SnipMate-placeholders / SnipMate-mirrors','source_example':x.get('default')})
            if k=='placeholder' and not x.get('flat'):
                bindings[name]['kind']='explicit_parent_override';bindings[name]['source_rule']='SnipMate-placeholders: replacing parent skips nested tab stops'
        elif k=='editor_context':
            name='context_visual_'+str(i);bindings[name]={'type':'string','kind':'explicit_editor_selection','source_rule':'SnipMate-visual','source_expression':raw}
        elif k=='editor_eval':
            name='context_eval_'+str(i);bindings[name]={'type':'string','kind':'explicit_external_result','source_rule':'SnipMate-eval','source_expression':raw,'note':'No Vim evaluation, no subprocess, filesystem or shell.'}
        elif k=='transform':
            name='context_transform_'+str(i);bindings[name]={'type':'string','kind':'explicit_transformed_result','source_rule':'SnipMate-mirrors substitutions','source_expression':raw}
        elif k=='choice':
            name='context_choice_'+str(i);bindings[name]={'type':'string','kind':'explicit_choice','source_rule':'SnipMate-selections','source_expression':raw}
        else:
            name='review_'+str(i);bindings[name]={'type':'string','kind':'explicit_source_correction','source_rule':'unresolved syntax, source review required','source_expression':raw};reviews.append(name)
        segments.append('{{'+name+'}}');expected.append(values.get(name,'RAR_EXPLICIT_'+name))
    call={'template':''.join(segments),'values':{**values,**{k:'RAR_EXPLICIT_'+k for k in bindings}},'missing':'error'}
    validator.validate(call);assert len(json.dumps(call,ensure_ascii=False).encode())<=65536
    expected=''.join(expected)
    assert m.perform(call)=={'text':expected,'missing':[]}
    assert m.perform(call)=={'text':expected,'missing':[]}
    out.append({'id':row['id'],'scope':row['scope'],'trigger':row['trigger'],'source_path':row['source_path'],'source_line':row['source_line'],'source_grammar':ref,'original_blocked_reasons':row['blocked_reasons'],'status':'source_review_explicit_override_only' if reviews else 'verified_explicit_context_render','requires_source_override_confirmation':bool(reviews),'source_review_slots':reviews,'bindings':bindings,'call':{'skill':{'name':'template-fill','version':'0.1.0','archive_sha256':hashlib.sha256(paths[0].read_bytes()).hexdigest()},'input_template':call['template'],'fixed_values':values,'required_user_values':list(bindings),'missing':'error'},'note':'Explicit value substitution, not automatic evaluation of upstream editor expressions or semantic equivalence of source correction.'})
counts=collections.Counter(r['status'] for r in out)
(data/'recovered-templates.json').write_text(json.dumps({'schema':'rar.recovered-templates.v1','source':ref,'counts':dict(counts),'templates':out},ensure_ascii=False,indent=2)+'\n')
(R/'RECOVERY_TEST_REPORT.json').write_text(json.dumps({'mapped':len(out),'schema_and_real_perform_tests':len(out),'repeat_tests':len(out),'counts':dict(counts),'automatic_editor_evaluation':False,'runtime_cli_for_every_record':False},indent=2)+'\n')
print(counts)
