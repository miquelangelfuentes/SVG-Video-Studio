import {test} from 'node:test';
import assert from 'node:assert/strict';
import {design,contrast,columns,insideSafe} from '../studio/design.js';
import {process,compare,focus} from '../studio/components.js';
const c=design.color;
test('design palette meets contrast targets for text and meaningful connectors',()=>{
  for(const [a,b] of [[c.ink,c.paper],[c.ink,c.surface],[c.ink,c.surfaceAlt],[c.onAccent,c.accent],[c.muted,c.paper]])assert.ok(contrast(a,b)>=4.5);
  assert.ok(contrast(c.connector,c.paper)>=3);assert.equal(contrast('#FFFFFF','#FFFFFF'),1);assert.throws(()=>contrast('red',c.paper));
});
test('grid is within caption-safe bounds and preserves gaps',()=>{
  for(let n=1;n<=6;n++){const cells=columns(n,36);assert.equal(cells.length,n);assert.ok(cells.every(r=>insideSafe({...r,y:370,height:240})));assert.ok(Math.abs(cells.at(-1).x+cells.at(-1).width-design.safe.right)<1e-8);for(let i=1;i<n;i++)assert.ok(Math.abs(cells[i].x-cells[i-1].x-cells[i-1].width-36)<1e-8)}
  assert.ok(design.safe.bottom<design.captions.top);assert.equal(insideSafe({x:120,y:850,width:100,height:50}),false);assert.throws(()=>columns(0));assert.throws(()=>columns(3,1000));
});
test('components retain deterministic output, escape labels and reject unsupported counts',()=>{
  const a=process('Verificació',['Font\noriginal','Revisió & contrast','Decisió'],2,3);assert.equal(a,process('Verificació',['Font\noriginal','Revisió & contrast','Decisió'],2,3));assert.match(a,/Revisió &amp; contrast/);assert.match(a,/<tspan/);assert.throws(()=>process('A',[],0,3));assert.throws(()=>compare('A',['B'],0,3));assert.throws(()=>focus('A',['B','C','D','E'],0,3));assert.throws(()=>process('A',['B\nC\nD'],0,3));assert.match(focus('A',['B','C'],0,3),/<path/);
});
