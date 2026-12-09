import {test} from 'node:test';
import assert from 'node:assert/strict';
import {classify,pinned,escapeHtml} from '../src/lifecycle.mjs';
test('pending is never reported as success',()=>{ for(const s of ['PENDING','ACTIVATED','PROPOSING','COMMITTING','REVEALING'])assert.equal(classify({status:s}),'pending');});
test('accepted is provisional and finalized requires execution success',()=>{assert.equal(classify({status:'ACCEPTED',execution_result:'FINISHED_WITH_RETURN'}),'accepted');assert.equal(classify({status:'FINALIZED',execution_result:'FINISHED_WITH_RETURN'}),'successful');assert.equal(classify({status:'FINALIZED',execution_result:'VM_ERROR'}),'failed');assert.equal(classify({status:'FINALIZED'}),'failed');});
test('cancellation is a failure',()=>assert.equal(classify({status:'CANCELED'}),'failed'));
test('rejects mutable or unsafe evidence',()=>{let u='https://raw.githubusercontent.com/acme/test/'+'a'.repeat(40)+'/docs/runbook.md';assert.ok(pinned(u)); for(let bad of [u.replace('a'.repeat(40),'main'),u+'?x=1',u.replace('https:','http:'),u.replace('/docs/','/../')])assert.ok(!pinned(bad));});
test('untrusted evidence escaped',()=>assert.equal(escapeHtml('<script>"&'),'&lt;script&gt;&quot;&amp;'));

test('actual Studio numeric receipt is successful only with execution return',()=>{assert.equal(classify({status:7,txExecutionResult:1}),'successful');assert.equal(classify({status:7,txExecutionResult:2}),'failed');});
