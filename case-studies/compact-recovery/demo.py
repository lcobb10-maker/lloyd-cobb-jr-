"""Synthetic build recovery demonstration; Python 3.10+, standard library only."""
import hashlib, io, json, random, statistics, time, unittest, zipfile
from pathlib import Path

def sha(b): return hashlib.sha256(b).hexdigest()
def manifest(files): return {k:sha(v) for k,v in sorted(files.items())}
def canonical(obj): return json.dumps(obj,sort_keys=True,separators=(',',':')).encode()
def archive(files):
    buf=io.BytesIO()
    with zipfile.ZipFile(buf,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for key,data in sorted(files.items()):
            info=zipfile.ZipInfo(key,(2020,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED
            info.external_attr=0o100600<<16
            z.writestr(info,data)
    return buf.getvalue()
def make_delta(base,target):
    changes={k:v for k,v in target.items() if base.get(k)!=v}
    meta={'base':manifest(base),'target':manifest(target),'removed':sorted(set(base)-set(target))}
    return archive({'manifest.json':canonical(meta),**{'payload/'+k:v for k,v in changes.items()}})
def restore(base,delta):
    with zipfile.ZipFile(io.BytesIO(delta)) as z:
        names=z.namelist()
        if len(names)!=len(set(names)) or names.count('manifest.json')!=1: raise ValueError('member identity')
        m=json.loads(z.read('manifest.json'))
        if manifest(base)!=m['base']: raise ValueError('base mismatch')
        if len(set(m['removed']))!=len(m['removed']) or set(m['removed'])!=set(base)-set(m['target']): raise ValueError('removal mismatch')
        expected={k for k,v in m['target'].items() if m['base'].get(k)!=v}
        if set(names)-{'manifest.json'}!={'payload/'+k for k in expected}: raise ValueError('unexpected member')
        out={k:v for k,v in base.items() if k not in m['removed']}
        for k in expected: out[k]=z.read('payload/'+k)
    if manifest(out)!=m['target']: raise ValueError('target mismatch')
    return out

def fixtures():
    rng=random.Random(20261221)
    # Deterministic synthetic byte assets approximate incompressible mesh payloads.
    base={f'assets/{i:03d}.bin':rng.randbytes(16384) for i in range(96)}
    target=dict(base)
    target['assets/011.bin']=rng.randbytes(16384)
    target['assets/081.bin']=rng.randbytes(16384)
    target['assets/096.bin']=rng.randbytes(16384)
    del target['assets/009.bin']
    return base,target

class RecoveryTests(unittest.TestCase):
    def setUp(self): self.base,self.target=fixtures(); self.delta=make_delta(self.base,self.target)
    def test_round_trip(self): self.assertEqual(restore(self.base,self.delta),self.target)
    def test_deterministic(self): self.assertEqual(self.delta,make_delta(self.base,self.target))
    def test_unmodified_base(self):
        before=manifest(self.base);restore(self.base,self.delta);self.assertEqual(before,manifest(self.base))
    def test_wrong_base(self):
        b=dict(self.base); b['assets/001.bin']=b'wrong'
        with self.assertRaisesRegex(ValueError,'base mismatch'): restore(b,self.delta)
    def test_truncated_archive(self):
        with self.assertRaises(zipfile.BadZipFile): restore(self.base,self.delta[:-10])
    def test_payload_mismatch(self):
        with zipfile.ZipFile(io.BytesIO(self.delta)) as z: members={k:z.read(k) for k in z.namelist()}
        members['payload/assets/011.bin']=b'wrong'
        with self.assertRaisesRegex(ValueError,'target mismatch'): restore(self.base,archive(members))
    def test_missing_member(self):
        with zipfile.ZipFile(io.BytesIO(self.delta)) as z: members={k:z.read(k) for k in z.namelist()}
        del members['payload/assets/096.bin']
        with self.assertRaisesRegex(ValueError,'unexpected member'): restore(self.base,archive(members))
    def test_unexpected_member(self):
        with zipfile.ZipFile(io.BytesIO(self.delta)) as z: members={k:z.read(k) for k in z.namelist()}
        members['payload/unexpected.bin']=b'wrong'
        with self.assertRaisesRegex(ValueError,'unexpected member'): restore(self.base,archive(members))
    def test_removed_asset(self): self.assertNotIn('assets/009.bin',restore(self.base,self.delta))
    def test_stable_target(self): self.assertEqual(sha(canonical(manifest(self.target))),sha(canonical(manifest(restore(self.base,self.delta)))))
def measure():
    base,target=fixtures(); full=archive(target); delta=make_delta(base,target); times=[]
    for _ in range(25):
        t=time.perf_counter_ns(); restored=restore(base,delta); times.append((time.perf_counter_ns()-t)/1e6)
        assert restored==target
    return {'scope':'synthetic assets only; in-memory restore CPU timing, not network or production benchmark','base_assets':len(base),'target_assets':len(target),'changed_or_added':3,'removed':1,'full_zip_bytes':len(full),'delta_zip_bytes':len(delta),'reduction_pct':round(100*(1-len(delta)/len(full)),2),'restore_runs':len(times),'restore_median_ms':round(statistics.median(times),3),'restore_p95_ms':round(sorted(times)[23],3),'target_manifest_sha256':sha(canonical(manifest(target)))}
if __name__=='__main__':
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(RecoveryTests); result=unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful(): raise SystemExit(1)
    print(json.dumps({'tests_passed':result.testsRun,**measure()},indent=2))
