import {test} from 'node:test';
import assert from 'node:assert/strict';
import {easing,phase,mix,revealState,transformState,transformAttr,lineState,crossfade,emphasis} from '../studio/motion.js';
import {animationContext} from '../studio/events.js';

test('curves have bounded monotonic progress and exact endpoints',()=>{
 for(const c of ['linear','smooth','out','inOut']){assert.equal(easing(-1,c),0);assert.equal(easing(2,c),1);let last=0;for(let i=0;i<=100;i++){const p=easing(i/100,c);assert.ok(p>=last&&p<=1);last=p}}
 assert.throws(()=>easing(.5,'unknown'));assert.throws(()=>easing(NaN));assert.throws(()=>phase(1,0,0));
});
test('anchored phase remains deterministic under backwards seeking',()=>{
 const s={id:'a',start:0,end:3},p={events:[{sceneId:'a',target:'draw',anchor:{cue:0,edge:'start',offset:0},duration:1}]},c=[{start:1,end:2}];
 const at=t=>phase(t,0,.2,{ctx:animationContext(p,c,s,t),target:'draw',curve:'linear'});
 assert.equal(at(1.5),.5);assert.equal(at(0),0);assert.equal(at(3),1);assert.equal(at(1.5),.5);
});
test('reveal, translation and scaling endpoints are exact',()=>{
 assert.deepEqual(revealState(0),{opacity:0,x:0,y:20});assert.deepEqual(revealState(1),{opacity:1,x:0,y:0});
 const m=transformState({x:0,scale:1},{x:100,scale:2},.5);assert.deepEqual(m,{x:50,y:0,scale:1.5});assert.equal(transformAttr(m,10,20),'translate(50 0) translate(10 20) scale(1.5) translate(-10 -20)');assert.throws(()=>transformState({scale:0},{},.5));assert.throws(()=>mix(0,Infinity,.5));
});
test('drawn line, crossfade and single emphasis have bounded endpoints',()=>{
 assert.deepEqual(lineState(10,20,110,220,.5),{x1:10,y1:20,x2:60,y2:120});assert.deepEqual(crossfade(.25),{out:.75,in:.25});assert.equal(emphasis(0),0);assert.equal(emphasis(.5),1);assert.equal(emphasis(1),0);
});
