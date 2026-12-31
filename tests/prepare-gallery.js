import {mkdirSync,writeFileSync,readFileSync,mkdtempSync,rmSync} from 'node:fs';
import {join} from 'node:path';
import {tmpdir} from 'node:os';
import {fileURLToPath} from 'node:url';
import {execFileSync} from 'node:child_process';
import {hierarchy} from '../studio/concept-patterns.js';
import {buildRegistry,metadata,sampleHierarchy,svgFrame} from '../studio/registry.js';
const dest=fileURLToPath(new URL('../studio/generated/',import.meta.url));
mkdirSync(dest,{recursive:true});
const tmp=mkdtempSync(join(tmpdir(),'svg-gallery-'));
try{
 const input=join(tmp,'source.svg'),png=join(dest,'gallery-sample.png');
 writeFileSync(input,svgFrame(hierarchy('Criteris de revisió',sampleHierarchy,6,6)));
 execFileSync('ffmpeg',['-v','error','-y','-i',input,'-frames:v','1',png]);
 const entries=await buildRegistry(readFileSync(png));
 writeFileSync(join(dest,'registry.json'),JSON.stringify(metadata(entries),null,2)+'\n');
 if(process.argv[2]){mkdirSync(process.argv[2],{recursive:true});for(let i=0;i<entries.length*60;i++){const e=entries[Math.floor(i/60)];writeFileSync(join(process.argv[2],`${String(i).padStart(3,'0')}.svg`),svgFrame(e.draw(i%60/10)))}}
 console.log(`Prepared ${entries.length} gallery entries`);
}finally{rmSync(tmp,{recursive:true,force:true})}
