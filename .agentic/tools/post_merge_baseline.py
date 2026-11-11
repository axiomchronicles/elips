from pathlib import Path
import datetime, json, os, subprocess, sys, xml.etree.ElementTree as ET
root=Path(__file__).absolute().parents[2]
state=root/'.agentic'
label=sys.argv[1]
logs=state/'logs'/'orchestrator'/label
logs.mkdir(parents=True,exist_ok=True)
python=str(state/'build'/'p0-build'/'python-venv'/'bin'/'python')
runtime=state/'build'/'p0-build'/'python-runtime-tree'
commands=[
 ('cpu',['ctest','--test-dir',str(state/'build'/'p0-build'/'cpu'),'--output-on-failure','--output-junit',str(logs/'cpu.xml'),'-j','1'],root,0,state/'logs'/'p0-build'/'cpu-run-1.xml'),
 ('python',[python,'-m','pytest','tests/python','-q','-ra','--junitxml='+str(logs/'python.xml'),'-o','cache_dir='+str(state/'build'/'orchestrator'/'pytest-cache')],runtime,1,state/'logs'/'p0-build'/'python-run-1.xml'),
 ('doctests',[python,'-m','pytest','--doctest-modules','bindings/python/elips','-q','-ra','--junitxml='+str(logs/'doctests.xml'),'-o','cache_dir='+str(state/'build'/'orchestrator'/'pytest-cache')],runtime,1,state/'logs'/'p0-build'/'python-doctests.xml'),
 ('mypy',[python,'-m','mypy','--strict','--cache-dir',str(state/'build'/'orchestrator'/'mypy-cache'),'elips'],runtime/'bindings'/'python',1,None),
]
def statuses(file):
 out=[]
 for x in ET.parse(file).getroot().iter('testcase'):
  result='failed' if x.find('failure') is not None or x.find('error') is not None else 'skipped' if x.find('skipped') is not None else 'passed'
  out.append((x.get('classname',''),x.get('name',''),result))
 return sorted(out)
rows=[]
for name,argv,cwd,expected,baseline in commands:
 start=datetime.datetime.now(datetime.timezone.utc).isoformat()
 with (logs/(name+'.txt')).open('w') as f:
  env=os.environ.copy();env.update({'PYTHONPATH':str(runtime/'bindings'/'python'),'PYTHONDONTWRITEBYTECODE':'1'})
  f.write('COMMAND '+json.dumps(argv)+'\nCWD '+str(cwd)+'\nENV '+json.dumps({k:env[k] for k in ['PYTHONPATH','PYTHONDONTWRITEBYTECODE']})+'\n');f.flush()
  run=subprocess.run(argv,cwd=cwd,env=env,stdout=f,stderr=subprocess.STDOUT)
  f.write('\nEXIT_CODE '+str(run.returncode)+'\n')
 row={'name':name,'command':argv,'cwd':str(cwd),'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exit_code':run.returncode,'expected_baseline_exit':expected,'evidence_level':'E0','log':str(logs/(name+'.txt'))}
 row['regression_free_against_recorded_baseline']=run.returncode==expected
 if baseline:
  actual=statuses(logs/(name+'.xml'));old=statuses(baseline)
  row['regression_free_against_recorded_baseline'] &= actual==old
  row['statuses']={v:sum(t[2]==v for t in actual) for v in ['passed','failed','skipped']}
  row['test_count']=len(actual)
 else:
  row['regression_free_against_recorded_baseline'] &= 'Found 5 errors in 3 files (checked 28 source files)' in (logs/(name+'.txt')).read_text()
 rows.append(row)
 with (logs/'commands.jsonl').open('a') as f:f.write(json.dumps(row)+'\n')
 print(json.dumps(row),flush=True)
 (logs/'results.json').write_text(json.dumps(rows,indent=2)+'\n')
 with (state/'ledger'/'orchestrator.jsonl').open('a') as f:f.write(json.dumps({'ts':row['end'],'agent':'orchestrator','task':'phase0 post-merge regression','status':'running','milestone':label+' '+name+' captured','next':'remaining available baseline commands','blockers':['Metal offline toolchain unavailable','existing Python failures preserved'],'evidence':row})+'\n')
result=all(x['regression_free_against_recorded_baseline'] for x in rows)
print(json.dumps({'comparison_matches_baseline':result,'full_suite_green':False,'metal':'NOT EXECUTED, build blocker','known_python_failures':6,'known_python_skips':17,'doctest_failures':1,'mypy_errors':5}),flush=True)
sys.exit(0 if result else 1)
