import test from 'node:test';
import assert from 'node:assert/strict';
import {mkdtemp,readFile,writeFile} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import path from 'node:path';
import {setTimeout as delay} from 'node:timers/promises';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {createCapture} from '../scripts/review-capture.mjs';
import {encodeCapture} from '../scripts/review-capture-encode.mjs';

const sha='a'.repeat(40),jpeg=Uint8Array.from([255,216,255,217]);
const root=await mkdtemp(path.join(tmpdir(),'review-capture-test-'));
let serial=0;
const folder=()=>path.join(root,String(serial++));
const tab={screenshot:async()=>jpeg};
const edge={hubDecision:'opt-in',builtIn:'unavailable',reason:'Synthetic missing capture interface',permission:'owner'};
test('Edge is unavailable without both approvals and an unavailable built-in capture interface',async()=>{
  for(const change of [{permission:undefined},{permission:true},{hubDecision:'opt-out'},{hubDecision:undefined},
    {builtIn:'available'},{builtIn:'denied'},{builtIn:undefined},{reason:' '}])
    await assert.rejects(createCapture({directory:folder(),sourceSha:sha,edge:{...edge,...change}}),/explicit permission/);
});
test('missing scenario names are rejected before the action runs',async()=>{
  const c=await createCapture({directory:folder(),sourceSha:sha,framesPerStep:2});
  let invoked=false;
  for (const name of [undefined,null,123])
    await assert.rejects(c.step({tab,name,action:async()=>{invoked=true;}}),/step name/);
  assert.equal(invoked,false);
});
test('authorized Playwright page adapter preserves provenance and exports only selected checkpoints on request',async()=>{
  // Exercise the adapter with synthetic image bytes. This is not a browser run.
  const viewport={width:640,height:360};
  const image=spawnSync('ffmpeg',['-v','error','-f','lavfi','-i','color=c=blue:s=640x360','-frames:v','1','-f','mjpeg','-']);
  assert.equal(image.status,0,String(image.stderr));
  const page={context:()=>({browser:()=>({version:()=>'123.4.5.6'})}),viewportSize:()=>viewport,
    screenshot:async options=>{assert.deepEqual(options,{type:'jpeg',fullPage:false});return image.stdout;}};
  const c=await createCapture({directory:folder(),sourceSha:sha,edge:{...edge,permission:'repository-instruction'},framesPerStep:2});
  await c.step({tab:page,name:'desktop-after',checkpoint:true,action:async()=>{}});
  const {manifest}=await c.finish(),record=JSON.parse(await readFile(manifest));
  assert.equal(record.edge.version,'123.4.5.6');
  assert.deepEqual(record.steps[0].viewport,viewport);
  assert.equal(record.steps[0].name,'desktop-after');
  assert.ok(Date.parse(record.frames[1].at));
  const cli=fileURLToPath(new URL('../scripts/review-capture-encode.mjs',import.meta.url));
  const r=spawnSync(process.execPath,[cli,manifest,folder(),sha,'--screenshots-only'],{encoding:'utf8'});
  assert.equal(r.status,0,r.stderr);
  const result=JSON.parse(r.stdout);
  assert.equal(result.source,'authorized-computer-use');
  assert.equal(result.source_sha,sha);
  assert.deepEqual(result.assets.map(a=>a.mime),['image/png']);
  assert.match(result.assets[0].caption,/Playwright headless Microsoft Edge 123\.4\.5\.6/);
  for (const value of ['desktop-after','640x360',record.frames[1].at,sha])
    assert.ok(result.assets[0].caption.includes(value));
  await assert.rejects(encodeCapture(manifest,folder(),'b'.repeat(40),{screenshotsOnly:true}),/SHA mismatch/);
  record.steps[0].viewport=null;
  await writeFile(manifest,JSON.stringify(record));
  await assert.rejects(encodeCapture(manifest,folder(),sha,{screenshotsOnly:true}),/viewport/);
  record.steps[0].viewport=viewport;
  const missing=structuredClone(record);
  delete missing.steps[0].name;
  for (const frame of missing.frames) delete frame.step;
  await writeFile(manifest,JSON.stringify(missing));
  await assert.rejects(encodeCapture(manifest,folder(),sha,{screenshotsOnly:true}),/scenario/);
  delete record.edge.permission;
  await writeFile(manifest,JSON.stringify(record));
  await assert.rejects(encodeCapture(manifest,folder(),sha,{screenshotsOnly:true}),/explicit permission/);
});
test('actions run once; distinct steps preserve order and bounded checkpoints',async()=>{
  const dir=folder(),c=await createCapture({directory:dir,sourceSha:sha,fps:12,framesPerStep:2});
  let actions=0;
  await c.step({tab,name:'desktop',checkpoint:true,action:async()=>{actions++;}});
  await c.step({tab,name:'mobile',checkpoint:true,action:async()=>{actions++;}});
  const result=await c.finish(),m=JSON.parse(await readFile(result.manifest));
  assert.equal(actions,2);assert.equal(result.status,'captured');
  assert.deepEqual(m.frames.map(f=>f.step),['desktop','desktop','mobile','mobile']);
  assert.deepEqual(m.checkpoints.map(c=>c.step),['desktop','mobile']);
  assert.equal(result.behavior_review,'not verified by capture helper');
  await assert.rejects(c.step({tab,name:'again',action:async()=>{}}),/closed/);
  await assert.rejects(createCapture({directory:dir,sourceSha:sha}),/EEXIST/);
});
test('failed action retains a failure checkpoint and refuses further capture',async()=>{
  const c=await createCapture({directory:folder(),sourceSha:sha,framesPerStep:2});
  const result=await c.step({tab,name:'broken',action:async()=>{throw new Error('private failure detail');}});
  assert.equal(result.status,'failed');assert.ok(result.checkpoint);
  const end=await c.finish(),text=await readFile(end.manifest,'utf8');
  assert.equal(end.status,'failed');assert.ok(!text.includes('private failure detail'));
  await assert.rejects(c.step({tab,name:'later',action:async()=>{}}),/closed/);
  await assert.rejects(encodeCapture(end.manifest,folder(),sha),/incomplete or failed/);
});
test('frame and checkpoint limits prevent additional actions',async()=>{
  const c=await createCapture({directory:folder(),sourceSha:sha,maxFrames:2,checkpointLimit:1,framesPerStep:2});
  await c.step({tab,name:'one',checkpoint:true,action:async()=>{}});
  let invoked=false;
  await assert.rejects(c.step({tab,name:'two',checkpoint:true,action:async()=>{invoked=true;}}),/Checkpoint budget/);
  await assert.rejects(c.step({tab,name:'two',action:async()=>{invoked=true;}}),/frame budget/);
  assert.equal(invoked,false);assert.equal((await c.finish()).status,'budget-exhausted');
});
test('sampling is bounded, overlapping steps rejected, active action awaited',async()=>{
  const c=await createCapture({directory:folder(),sourceSha:sha,fps:12,framesPerStep:3});
  let done=false;
  const step=c.step({tab,name:'slow',action:async()=>{await delay(250);done=true;}});
  await assert.rejects(c.step({tab,name:'overlap',action:async()=>{}}),/already running/);
  await assert.rejects(c.finish(),/active step/);
  const result=await step;
  assert.equal(done,true);assert.equal(result.frames,3);assert.equal(result.sampling_truncated,true);
});
test('screenshot failure preserves failed state without retrying the action',async()=>{
  let shots=0,actions=0;
  const broken={screenshot:async()=>{if(shots++)throw new Error('screen failed');return jpeg;}};
  const c=await createCapture({directory:folder(),sourceSha:sha,fps:12,framesPerStep:3});
  await assert.rejects(c.step({tab:broken,name:'failure',action:async()=>{actions++;await delay(200);}}),/Capture failed/);
  assert.equal(actions,1);assert.equal((await c.finish()).status,'failed');
});
test('encode genuine-format synthetic frames, normalize changing widths, reject tampering and stale SHA',async()=>{
  const desktop=path.join(root,'synthetic-desktop.jpg'),mobile=path.join(root,'synthetic-mobile.jpg');
  for(const [file,size,color] of [[desktop,'640x360','blue'],[mobile,'390x844','red']]) {
    const r=spawnSync('ffmpeg',['-v','error','-f','lavfi','-i','color=c='+color+':s='+size,'-frames:v','1',file]);
    assert.equal(r.status,0,String(r.stderr));
  }
  const dir=folder(),prKey='github.com:123:50',c=await createCapture({directory:dir,sourceSha:sha,fps:2,framesPerStep:2,prKey});
  for(const [name,file] of [['desktop',desktop],['mobile',mobile]])
    await c.step({tab:{screenshot:async()=>new Uint8Array(await readFile(file))},name,checkpoint:true,action:async()=>{}});
  const result=await c.finish();
  await assert.rejects(encodeCapture(result.manifest,folder(),'b'.repeat(40)),/SHA mismatch/);
  const encodedDirectory=folder(),encoded=await encodeCapture(result.manifest,encodedDirectory,sha);
  assert.equal(JSON.parse(await readFile(path.join(encodedDirectory,'.review-evidence-owner.json'),'utf8')).pr_key,prKey);
  assert.equal(encoded.assets.length,3);
  assert.equal(encoded.assets[0].codec,'h264');assert.equal(encoded.assets[0].width,1280);
  assert.equal(encoded.assets[2].width,390);
  assert.equal(encoded.behavior_review,'not verified by encoder');
  await writeFile(path.join(dir,'frame-00000.jpg'),jpeg);
  await assert.rejects(encodeCapture(result.manifest,folder(),sha),/hash mismatch/);
});

test('falsy promise rejections still fail capture',async()=>{
  const c=await createCapture({directory:folder(),sourceSha:sha,framesPerStep:2});
  const step=await c.step({tab,name:'rejected',action:()=>Promise.reject(undefined)});
  assert.equal(step.status,'failed');assert.equal((await c.finish()).status,'failed');
});


test('exactly thirty seconds encodes within the limit and retains the last frame',async()=>{
 const first=path.join(root,'boundary-first.jpg'),last=path.join(root,'boundary-last.jpg');
 for(const [file,color] of [[first,'blue'],[last,'red']]){
  const r=spawnSync('ffmpeg',['-v','error','-f','lavfi','-i','color=c='+color+':s=32x32','-frames:v','1',file]);
  assert.equal(r.status,0,String(r.stderr));
 }
 const c=await createCapture({directory:folder(),sourceSha:sha,fps:2,maxFrames:60,framesPerStep:2});
 for(let step=0;step<30;step++)await c.step({tab:{screenshot:async()=>new Uint8Array(await readFile(step===29?last:first))},name:'step-'+step,action:async()=>{}});
 const capture=await c.finish();assert.equal(capture.status,'captured');
 const out=folder(),encoded=await encodeCapture(capture.manifest,out,sha);
 assert.equal(encoded.assets[0].duration_ms,30000);
 const tail=spawnSync('ffmpeg',['-v','error','-ss','29.9','-i',path.join(out,'assets','navigation.mp4'),'-vf','crop=1:1:640:450,format=rgb24','-frames:v','1','-f','rawvideo','-']);
 assert.equal(tail.status,0,String(tail.stderr));assert.ok(tail.stdout[0]>200&&tail.stdout[1]<50&&tail.stdout[2]<50,'last frame remains red');
});
