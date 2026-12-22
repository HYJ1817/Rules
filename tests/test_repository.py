import hashlib,ipaddress,json,re,subprocess,sys,unittest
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
 def test_counts_and_media_policy(self):
  personal=native('rules/personal.list');media=native('rules/media-extra.list')
  self.assertEqual((len(personal),len(media)),(35,32))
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
  third=load('metadata/netease-module.json')
  self.assertEqual({p.name for p in (ROOT/'scripts').glob('*.js')},{Path(r['path']).name for r in meta['scripts']} | {Path(third['script_path']).name})
  for r in meta['scripts']:
   self.assertFalse(r['behavior_changes']);self.assertEqual(hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest(),r['sha256'])
 def test_rewrites_and_local_script_dependencies(self):
  counts={'rewrites/keep-personal.snippet':8,'rewrites/123pan-personal.snippet':11}
  self.assertEqual({'rewrites/'+p.name for p in (ROOT/'rewrites').glob('*.snippet')},set(counts) | {load('metadata/netease-module.json')['snippet_path']})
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
 def test_service_snapshots_and_policy_mapping(self):
  meta=load('metadata/service-snapshots.json')
  self.assertEqual(meta['upstream_commit'],'0b6897dc17e0c513d25449c935a9694818e32f0c')
  self.assertEqual(meta['rule_total'],190)
  self.assertEqual([s['rule_count'] for s in meta['sources']],[35,3,13,35,31,33,40])
  mapping={'OpenAI':'AI','Claude':'AI','Gemini':'AI','TikTok':'TikTok','GitHub':'GitHub','Twitter':'X/Facebook','Telegram':'Telegram'}
  allowed={'host','host-suffix','host-keyword','host-wildcard','user-agent','ip-cidr','ip6-cidr','ip-asn'}
  mapped={}
  for s in meta['sources']:
   raw=(ROOT/s['snapshot_path']).read_bytes()
   self.assertEqual(hashlib.sha256(raw).hexdigest(),s['sha256'])
   self.assertEqual(s['policy'],mapping[s['name']])
   rows=[]
   for line in raw.decode('utf-8-sig').splitlines():
    if not line.strip() or line.lstrip().startswith(('#',';','//')):continue
    c=[v.strip() for v in line.split(',')];self.assertEqual(len(c),3,line)
    t=c[0].lower();self.assertIn(t,allowed)
    rows.append((t,c[1],mapping[s['name']]))
   self.assertEqual(len(rows),s['rule_count']);mapped[s['name']]=rows
  self.assertEqual([g['path'] for g in meta['groups']],['rules/services-ai.list','rules/services-tiktok.list','rules/services-github.list','rules/services-x.list','rules/services-telegram.list'])
  self.assertEqual([g['rule_count'] for g in meta['groups']],[51,35,31,33,40])
  self.assertEqual([name for g in meta['groups'] for name in g['sources']],list(mapping))
  actual_sequence=[]
  for g in meta['groups']:
   rows=native(g['path']);self.assertEqual(len(rows),g['rule_count'])
   expected=[r for name in g['sources'] for r in mapped[name]]
   self.assertEqual(rows,expected)
   actual_sequence.extend(rows)
  self.assertEqual(len(actual_sequence),190)
  self.assertEqual(len([r for r in actual_sequence if r[0]=='user-agent']),1)
  self.assertEqual(len([r for r in actual_sequence if r[0] in ('ip-cidr','ip6-cidr','ip-asn')]),24)
 def test_service_generator_is_reproducible_offline(self):
  run=subprocess.run([sys.executable,str(ROOT/'tools/build_services.py')],cwd=ROOT,capture_output=True,text=True,timeout=20)
  self.assertEqual(run.returncode,0,run.stderr)
  lines=run.stdout.strip().splitlines();self.assertEqual(len(lines),6)
  self.assertTrue(all(line.startswith('Verified rules/services-') for line in lines),lines)
 def test_service_license_and_notices_preserved(self):
  meta=load('metadata/service-snapshots.json')
  lic=ROOT/meta['license_path'];txt=lic.read_text()
  self.assertEqual(hashlib.sha256(lic.read_bytes()).hexdigest(),meta['license_sha256'])
  self.assertIn('GNU GENERAL PUBLIC LICENSE',txt[:100]);self.assertIn('Version 2, June 1991',txt[:200])
  notice=ROOT/meta['notices']['root_readme']
  self.assertEqual(hashlib.sha256(notice.read_bytes()).hexdigest(),meta['notices']['root_readme_sha256'])
  up=notice.read_text();self.assertIn('禁止任何公众号',up);self.assertIn('24小时',up);self.assertIn('并及时删除',up)
  for name,rel in meta['notices']['service_readmes'].items():
   self.assertIn('请不要对外宣传本项目',(ROOT/rel).read_text(),name)
  for rel in ('licenses/README.md','third-party/blackmatrix7/data-sources/README.md','third-party/blackmatrix7/data-sources/licenses/CC-BY-SA-4.0.txt','third-party/blackmatrix7/data-sources/licenses/SVE1R-MIT.txt','third-party/blackmatrix7/data-sources/licenses/AGPL-3.0.txt','third-party/blackmatrix7/data-sources/licenses/Loyalsoldier-GPL-3.0.txt'):
   self.assertTrue((ROOT/rel).is_file(),rel)
  self.assertIn('Copyright (c) 2020 SVE1R',(ROOT/'third-party/blackmatrix7/data-sources/licenses/SVE1R-MIT.txt').read_text())
  for g in meta['groups'] + meta['compatibility_groups']:
   header=(ROOT/g['path']).read_text().splitlines()[:8]
   ref=next(line.split('Attribution and license: ',1)[1] for line in header if 'Attribution and license: ' in line)
   self.assertTrue((ROOT/g['path']).parent.joinpath(ref).resolve().is_file(),ref)
 def test_netease_module_snapshot_and_notices(self):
  meta=load('metadata/netease-module.json')
  for key,kind in (('snippet_path','snippet_sha256'),('script_path','script_sha256'),('license_path','license_sha256'),('readme_path','readme_sha256')):
   data=(ROOT/meta[key]).read_bytes();self.assertEqual(hashlib.sha256(data).hexdigest(),meta[kind],key)
  self.assertIn('Copyright (c) 2026 Yu9191',(ROOT/meta['license_path']).read_text())
  self.assertIn('MIT License',(ROOT/meta['license_path']).read_text().splitlines()[0])
  self.assertIn('Quantumult X 远程重写',(ROOT/meta['readme_path']).read_text())
  rows=[s for n,s in active(meta['snippet_path'])]
  hosts=[s for s in rows if s.lower().startswith('hostname')]
  self.assertEqual(len(hosts),1)
  self.assertEqual([x.strip() for x in hosts[0].split('=',1)[1].split(',')],['music.163.com','ipv4.music.163.com','ipv6.music.163.com','interface.music.163.com','interface3.music.163.com','interface9.music.163.com','interface*.music.163.com'])
  url=[s for s in rows if s.startswith('^')]
  filters=[s for s in rows if s.startswith('host, ')]
  self.assertEqual((len(url),len(filters)),(19,5))
  self.assertTrue(all(s.endswith(', reject') for s in filters))
  self.assertEqual(sum(' url script-response-body ' in s for s in url),9)
  self.assertEqual(sum(' url script-echo-response ' in s for s in url),1)
  self.assertEqual(sum(' url reject-dict' in s for s in url),9)
  import re
  extra=meta['local_supplement']['rule'].split(' url ')[0]
  for probe in ('https://music.163.com/eapi/ad/loading/judge','https://ipv6.music.163.com/api/ad/prefetch/select','https://interface2.music.163.com/neapi/ad/loading/current','https://interface.music.163.com/xeapi/ad/flow/get'):
   self.assertTrue(re.search(extra,probe),probe)
  self.assertFalse(re.search(extra,'https://music.163.com/api/ad/listening/get'))
  own='https://raw.githubusercontent.com/HYJ1817/Rules/main/scripts/'
  refs=[s.split(' url script-',1)[1].split(' ',1)[1].split('#',1)[0] for s in url if ' url script-' in s]
  self.assertEqual(len(refs),10);self.assertTrue(all(u.startswith(own) and (ROOT/'scripts'/u[len(own):]).is_file() for u in refs))
  self.assertFalse(any('githubdulong' in s for s in rows))
 def test_non_service_third_party_files_not_mirrored(self):
  for remote in ('rules/ChinaMax.list','rules/Ai.yaml','rules/Facebook.list','rules/YouTube.list','rules/Google.list','rules/Apple.list'):
   self.assertFalse((ROOT/remote).exists(),remote)
 def test_inventory_has_no_private_subscription(self):
  data=load('metadata/upstreams.json');self.assertTrue(data['no_third_party_script_mirroring'])
  for r in data['resources']:
   self.assertIn(r['kind'],{'filter_remote','rewrite_remote','general','task_local'})
   self.assertNotRegex(r['url'],r'[?&](?:token|key|password|auth)=')
  self.assertFalse((ROOT/'Claude').exists());self.assertFalse((ROOT/'grok').exists())
if __name__=='__main__': unittest.main()
