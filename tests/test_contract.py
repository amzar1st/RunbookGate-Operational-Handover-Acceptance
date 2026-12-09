"""Actual contract exercised with isolated GenVM boundary doubles; no claim of live consensus."""
import importlib.util, sys, types, unittest, json
from datetime import datetime, timezone
class Address(str):
    @property
    def as_hex(self): return str(self)
class Write:
    def __call__(self, f): return f
    @property
    def payable(self): return self
class Return:
    def __init__(self,v): self.calldata=v
class UserError(Exception): pass
transfers=[]
def evm(c):
    c.__init__=lambda s,a:setattr(s,'addr',a)
    c.emit_transfer=lambda s,**kw:transfers.append((s.addr,kw))
    return c
msg=types.SimpleNamespace(sender_address=Address('0x'+'1'*40),value=100)
gl=types.SimpleNamespace(Contract=object,public=types.SimpleNamespace(write=Write(),view=lambda f:f),evm=types.SimpleNamespace(contract_interface=evm),message=msg,vm=types.SimpleNamespace(UserError=UserError,Return=Return),nondet=types.SimpleNamespace())
sys.modules['genlayer']=types.SimpleNamespace(gl=gl,Address=Address,TreeMap=dict,u256=int)
spec=importlib.util.spec_from_file_location('contract','contracts/runbookgate.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
CLIENT=Address('0x'+'1'*40);DEV=Address('0x'+'2'*40);OTHER=Address('0x'+'3'*40)
URL='https://raw.githubusercontent.com/acme/service/'+'a'*40+'/runbook.md'
class Tests(unittest.TestCase):
    def setUp(self):
        self.t=1800000000;m.now=lambda:self.t;msg.sender_address=CLIENT;msg.value=100;transfers.clear()
        self.c=m.RunbookGate();self.c.handovers={}
        gl.nondet.web=types.SimpleNamespace(get=lambda u:types.SimpleNamespace(status=200,body=b'Deploy with npm run build. Rollback to previous release.'))
        gl.nondet.exec_prompt=lambda *a,**k:{'findings':[{'status':'DOCUMENTED','source':URL,'quote':'Deploy with npm run build.','reason':'Explains a concrete build step.'}]}
        def consensus(l,v):
            x=l()
            if not v(Return(x)):raise UserError('Consensus rejected')
            return x
        gl.vm.run_nondet_unsafe=consensus
    def create(self):self.c.create_handover('Service',DEV,json.dumps(['Explain deployment steps']),self.t+1000)
    def submit(self):
        self.create();msg.sender_address=DEV;self.c.approve_checklist('1');self.c.submit_revision('1',json.dumps([URL]))
    def state(self):return json.loads(self.c.get_handover('1'))
    def test_accept_release_and_replay(self):
        self.submit();self.c.review('1');msg.sender_address=CLIENT;self.c.accept('1')
        self.assertEqual(self.state()['state'],'ACCEPTED');self.assertEqual(transfers,[(DEV,{'value':100,'on':'finalized'})])
        with self.assertRaises(UserError):self.c.accept('1')
        self.t+=1000
        with self.assertRaises(UserError):self.c.refund_expired('1')
    def test_expired_refund_once(self):
        self.create()
        with self.assertRaises(UserError):self.c.refund_expired('1')
        self.t+=1000;msg.sender_address=OTHER;self.c.refund_expired('1');self.assertEqual(transfers[0][0],CLIENT)
        with self.assertRaises(UserError):self.c.refund_expired('1')
    def test_roles(self):
        self.create()
        with self.assertRaises(UserError):self.c.approve_checklist('1')
        with self.assertRaises(UserError):self.c.submit_revision('1',json.dumps([URL]))
        msg.sender_address=DEV;self.c.approve_checklist('1')
        with self.assertRaises(UserError):self.c.approve_checklist('1')
        self.c.submit_revision('1',json.dumps([URL]));msg.sender_address=OTHER
        with self.assertRaises(UserError):self.c.review('1')
    def test_challenge_requires_new_revision(self):
        self.submit();self.c.review('1');msg.sender_address=CLIENT;self.c.challenge('1','Rollback procedure omits recovery verification')
        with self.assertRaises(UserError):self.c.accept('1')
        msg.sender_address=DEV
        with self.assertRaises(UserError):self.c.submit_revision('1',json.dumps([URL]))
        url=URL.replace('a'*40,'b'*40);self.c.submit_revision('1',json.dumps([url]));self.assertEqual(len(self.state()['revisions']),2)
        self.assertIn('Rollback',self.state()['revisions'][1]['challenge'])
    def test_review_once_and_accept_requires_review(self):
        self.submit();msg.sender_address=CLIENT
        with self.assertRaises(UserError):self.c.accept('1')
        self.c.review('1')
        with self.assertRaises(UserError):self.c.review('1')
    def test_missing_and_conflict_cannot_release(self):
        for status in ['MISSING','CONFLICT','INSUFFICIENT']:
            self.setUp();self.submit()
            gl.nondet.exec_prompt=lambda *a,**k:{'findings':[{'status':status,'source':URL if status=='CONFLICT' else '', 'quote':'Deploy with npm run build.' if status=='CONFLICT' else '', 'reason':'Procedure needs work.'}]}
            self.c.review('1');msg.sender_address=CLIENT
            with self.assertRaises(UserError):self.c.accept('1')
    def test_unavailable_or_oversize_source(self):
        for response in [types.SimpleNamespace(status=404,body=b'Not found'),types.SimpleNamespace(status=200,body=b'x'*24001)]:
            self.setUp();self.submit();gl.nondet.web.get=lambda u:response;self.c.review('1');self.assertEqual(self.state()['revisions'][-1]['outcome'],'INSUFFICIENT_EVIDENCE')
    def test_fake_quotes_and_bad_schema(self):
        for f in [{'status':'HACKED'},{'status':'DOCUMENTED','source':URL,'quote':'invented','reason':'Bad.'},{'status':'DOCUMENTED','source':'','quote':'','reason':'Bad.'}]:
            self.setUp();self.submit();gl.nondet.exec_prompt=lambda *a,**k:{'findings':[f]}
            with self.assertRaises(UserError):self.c.review('1')
    def test_validator_rejects_forged_result(self):
        self.submit()
        def forged(l,v):
            x=l();x['findings'][0]['quote']='fabricated';self.assertFalse(v(Return(x)));raise UserError('Rejected')
        gl.vm.run_nondet_unsafe=forged
        with self.assertRaises(UserError):self.c.review('1')
    def test_validator_rejects_status_disagreement(self):
        self.submit()
        def forged(l,v):
            x=l();x['findings'][0]['status']='MISSING';self.assertFalse(v(Return(x)));raise UserError('Rejected')
        gl.vm.run_nondet_unsafe=forged
        with self.assertRaises(UserError):self.c.review('1')
    def test_pinned_url_rules(self):
        m.evidence_url(URL)
        for url in [URL.replace('a'*40,'main'),URL.replace('https:','http:'),URL+'?x=1',URL.replace('raw.githubusercontent.com','evil.com'),URL.replace('.md','.py'),URL.replace('/runbook.md','/../runbook.md')]:
            with self.subTest(url=url),self.assertRaises(UserError):m.evidence_url(url)
    def test_revision_same_commit(self):
        self.submit()
        with self.assertRaises(UserError):self.c.submit_revision('1',json.dumps([URL,URL.replace('a'*40,'b'*40)]))
    def test_expired_write_guards(self):
        self.submit();self.t+=1000
        with self.assertRaises(UserError):self.c.review('1')
        with self.assertRaises(UserError):self.c.submit_revision('1',json.dumps([URL.replace('a'*40,'b'*40)]))
    def test_limits(self):
        for amount in [0,-1,10**20+1]:
            msg.value=amount
            with self.assertRaises(UserError):self.create()
    def test_aggregate(self):
        self.assertEqual(m.outcome([{'status':'DOCUMENTED'},{'status':'MISSING'}]),'PARTIALLY_DOCUMENTED')
        self.assertEqual(m.outcome([{'status':'CONFLICT'},{'status':'DOCUMENTED'}]),'REQUIREMENT_CONFLICT')
        self.assertEqual(m.outcome([]),'INSUFFICIENT_EVIDENCE')
if __name__=='__main__':unittest.main()
