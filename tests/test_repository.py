import hashlib,ipaddress,json,re,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(name): return json.loads((ROOT/name).read_text())
def active(path):
 return [(n,s.strip()) for n,s in enumerate((ROOT/path).read_text().splitlines(),1) if s.strip() and not s.strip().startswith(('#',';','//'))]
def native(path):
 out=[]
 for n,s in active(path):
  c=[x.strip() for x in s.split(',')]
  if len(c)!=3: raise AssertionError(f'{path}:{n}: expected three fields')
  out.append(tuple(c))
 return out
class RepositoryChecks(unittest.TestCase):
 def test_native_rule_format(self):
  allowed={'host','host-suffix','host-keyword','host-wildcard','ip-cidr'}
  policies={'AI','X/Facebook','Emby','proxy','direct','reject'}
  for f in ('rules/personal.list','rules/media-extra.list'):
   for t,v,p in native(f):
    self.assertIn(t,allowed);self.assertIn(p,policies);self.assertTrue(v);self.assertNotRegex(v,r'\s')
    if t=='ip-cidr':self.assertTrue(ipaddress.ip_network(v).is_private or v=='100.64.0.0/10')
    elif t!='host-keyword':self.assertRegex(v,r'^(?:\*\.)?[a-z0-9_.-]+$')
 def test_counts_and_no_exact_duplicates(self):
  personal=native('rules/personal.list');media=native('rules/media-extra.list')
  self.assertEqual((len(personal),len(media)),(35,32))
  allrules=personal+media;self.assertEqual(len({(t,v) for t,v,p in allrules}),len(allrules))
  self.assertEqual({p for t,v,p in media},{'Emby'})
 def test_explicit_policy_decisions(self):
  rules={(t,v):p for t,v,p in native('rules/personal.list')}
  self.assertEqual(rules['host-suffix','grok.x.com'],'AI')
  self.assertEqual(rules['host-suffix','x.com'],'X/Facebook')
  self.assertEqual(rules['host-suffix','binance.com'],'proxy')
  self.assertEqual(rules['host','pu.tedcdn.com'],'proxy')
  self.assertNotIn('YouTube',{p for t,v,p in native('rules/media-extra.list')})
 def test_routing_ledger_complete(self):
  rows=load('metadata/routing-map.json')['rules'];self.assertEqual(len(rows),134)
  self.assertEqual(len({r['line'] for r in rows}),134)
  counts={a:sum(r['action']==a for r in rows) for a in {r['action'] for r in rows}}
  self.assertEqual(counts,{'published':67,'local-only':22,'reuse-fw-modules':36,'reuse-emby':2,'same-policy-covered':7})
  published=[r for r in rows if r['action']=='published']
  expected={(r['path'],r['rule_type'],r['value'],r['policy']) for r in published}
  actual={(f,t,v,p) for f in ('rules/personal.list','rules/media-extra.list') for t,v,p in native(f)}
  self.assertEqual(expected,actual)
  for r in rows:
   if r['action']=='local-only':self.assertFalse({'value','text','url'} & set(r))
  self.assertEqual({r['line'] for r in rows if r['action']=='reuse-emby'},{418,419})
 def test_emby_byte_identical_and_legacy_format(self):
  meta=load('metadata/local-assets.json')['emby_copy'];data=(ROOT/meta['target_path']).read_bytes()
  self.assertEqual(len(data),1151);self.assertEqual(hashlib.sha256(data).hexdigest(),meta['sha256'])
  self.assertEqual(hashlib.sha256(data).hexdigest(),'556cc760185500056060d60fe9323105b9af8c9e533d2432f496c20cb1e315b4')
  lines=active(meta['target_path']);self.assertEqual(len(lines),27)
  for n,s in lines:
   c=s.split(',');self.assertEqual(len(c),2);self.assertIn(c[0],{'DOMAIN-SUFFIX','DOMAIN-KEYWORD'})
 def test_script_copy_hashes(self):
  meta=load('metadata/local-assets.json')
  self.assertEqual({Path(r['path']).name for r in meta['scripts']},{'123pan-adblock.js','123pan-qx-enhanced.js'})
  self.assertEqual({p.name for p in (ROOT/'scripts').glob('*.js')},{Path(r['path']).name for r in meta['scripts']})
  for r in meta['scripts']:
   self.assertFalse(r['behavior_changes']);self.assertEqual(hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest(),r['sha256'])
 def test_rewrites_and_local_script_dependencies(self):
  counts={'rewrites/keep-personal.snippet':8,'rewrites/123pan-personal.snippet':11}
  self.assertEqual({'rewrites/'+p.name for p in (ROOT/'rewrites').glob('*.snippet')},set(counts))
  self.assertEqual({r['path'] for r in load('metadata/local-assets.json')['rewrites']},set(counts))
  for r in load('metadata/local-assets.json')['rewrites']:
   rows=active(r['path']);hosts=[s for n,s in rows if s.startswith('hostname = ')]
   self.assertEqual(len(hosts),1);self.assertEqual(hosts[0].split('=',1)[1].strip(),', '.join(r['hostname']))
   rules=[s for n,s in rows if not s.startswith('hostname = ')]
   self.assertEqual(len(rules),counts[r['path']]);self.assertEqual(len(rules),len(r['source_lines']))
   for s in rules:
    self.assertIn(' url ',s);self.assertTrue(s.startswith('^'))
    for url in re.findall(r'url script-[\w-]+ (\S+)',s):
     prefix='https://raw.githubusercontent.com/HYJ1817/Rules/main/'
     self.assertTrue(url.startswith(prefix));self.assertTrue((ROOT/url[len(prefix):]).is_file())
 def test_no_complete_config_or_runtime_assets(self):
  forbidden={'.conf','.p12','.pfx','.pem','.key','.db','.sqlite','.zip'}
  for p in ROOT.rglob('*'):
   if not p.is_file() or any(x in {'.git','__pycache__'} for x in p.parts):continue
   self.assertNotIn(p.suffix.lower(),forbidden,str(p.relative_to(ROOT)))
   text=p.read_text(errors='replace')
   for section in ('[server_local]','[server_remote]','[mitm]'):
    self.assertIsNone(re.search(r'(?m)^\s*'+re.escape(section)+r'\s*$',text),str(p.relative_to(ROOT)))
   patterns=[r'(?im)^\s*(?:p12|passphrase)\s*=\s*\S+',r'-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----',r'gh[pousr]_[A-Za-z0-9]{30,}',r'eyJ[A-Za-z0-9_-]{12,}\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]{12,}']
   for pattern in patterns:self.assertIsNone(re.search(pattern,text),str(p.relative_to(ROOT)))
 def test_all_category_policies(self):
  rows={r['line']:r for r in load('metadata/routing-map.json')['rules']}
  for n in list(range(412,418))+list(range(429,434)):
   self.assertEqual(rows[n]['policy'],'proxy')
  for n in (336,340,489,490,495):self.assertEqual(rows[n]['policy'],'AI')
  self.assertEqual(rows[496]['policy'],'X/Facebook')
 def test_delegation_and_keyword_scope(self):
  rows={r['line']:r for r in load('metadata/routing-map.json')['rules']}
  delegated={343,345,346,347,348,351,352,353,354,355,357,358,360,361,364,365,366,367,370,371,374,375,378,385,386,387,388,389,390,391,392,394,406,407,409,484}
  self.assertEqual({n for n,r in rows.items() if r['action']=='reuse-fw-modules'},delegated)
  keywords={342:'missav',379:'mfpt8g',380:'hkq57tt',381:'2u7qzt7',382:'s7n7ue8',383:'upmf83',401:'fs1.app',410:'pikpak',417:'binance',463:'xunlei'}
  for n,value in keywords.items():
   self.assertEqual(rows[n]['action'],'published');self.assertEqual(rows[n]['rule_type'],'host-keyword');self.assertEqual(rows[n]['value'],value)
  for n in (402,404):self.assertEqual(rows[n]['action'],'local-only')
 def test_inventory_has_no_private_subscription(self):
  data=load('metadata/upstreams.json');self.assertTrue(data['no_third_party_script_mirroring'])
  for r in data['resources']:
   self.assertIn(r['kind'],{'filter_remote','rewrite_remote','general','task_local'})
   self.assertNotRegex(r['url'],r'[?&](?:token|key|password|auth)=')
  self.assertFalse((ROOT/'Claude').exists());self.assertFalse((ROOT/'grok').exists())
if __name__=='__main__': unittest.main()
