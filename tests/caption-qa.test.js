import {test} from 'node:test';
import assert from 'node:assert/strict';
import {inspectCaption} from '../studio/visual-qa.js';
const b={x:192,y:900,width:1536,height:120};
const item=(id,y,opacity=1)=>({id,box:{x:200,y,width:200,height:60},opacity});
test('caption collision checks measured content, not invisible objects',()=>{const r=inspectCaption([item('safe',800),item('collision',880),item('hidden',920,0)],b);assert.equal(r.status,'measured');assert.deepEqual(r.issues.map(x=>x.ids),[['collision']])});
test('caption overflow and unavailable layout are distinguished',()=>{assert.equal(inspectCaption([],null).status,'no_active_caption');assert.equal(inspectCaption([],{...b,height:0}).status,'unverified');assert.equal(inspectCaption([],{...b,height:200}).issues[0].code,'caption-overflow')});
