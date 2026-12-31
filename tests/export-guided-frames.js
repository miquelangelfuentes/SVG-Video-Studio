import {mkdirSync,writeFileSync,readFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';
import {approveRaster,screenshotFocus,guidedScreenshot,documentExcerpt} from '../studio/guided-patterns.js';
const out=process.argv[2],png=process.argv[3];if(!out||!png)throw Error('Output directory and rasterized sample PNG required');mkdirSync(out,{recursive:true});
const bytes=readFileSync(png),asset=await approveRaster({path:'input/assets/sample.png',source:'Raster of the project-owned concept demo',permission:'Project-owned sample',redactionReviewed:true,useApproved:true,sha256:createHash('sha256').update(bytes).digest('hex')},bytes);
const r=(x,y,width,height)=>({x:x*asset.width,y:y*asset.height,width:width*asset.width,height:height*asset.height});
const patterns=[t=>screenshotFocus('Context i detall',{asset,area:r(.31,.20,.38,.20),note:'Composició SVG pròpia, rasteritzada'},t,6),t=>guidedScreenshot('Lectura del diagrama',{asset,steps:[{area:r(.31,.20,.38,.20),label:'Identifica el concepte principal'},{area:r(.06,.50,.88,.18),label:'Observa les categories'}]},t,6),t=>documentExcerpt('Lectura d’un fragment',{lines:['Preserve supplied narration and SRT bytes.','Read actual audio duration using ffprobe;','flag timing mismatches, never silently stretch','or rewrite input.'],source:'AGENTS.md — fragment del repositori'},t,6)];
for(let i=0;i<180;i++){const t=i/10;writeFileSync(join(out,`${String(i).padStart(3,'0')}.svg`),`<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="640" height="360" viewBox="0 0 1920 1080">${patterns[Math.floor(t/6)](t%6)}</svg>`)}
