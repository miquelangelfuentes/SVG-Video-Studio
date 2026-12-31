import {mkdirSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {sequence,comparisonMatrix,transformation} from '../studio/process-patterns.js';
const out=process.argv[2];if(!out)throw Error('Output directory required');mkdirSync(out,{recursive:true});
const patterns=[t=>sequence('Verificació de la informació',[{label:'Font original',detail:'Localitza la referència'},{label:'Contrast',detail:'Comprova les afirmacions'},{label:'Decisió',detail:'Documenta el resultat'}],t,6),t=>comparisonMatrix('Contrast de respostes',['Esborrany','Revisió'],[{criterion:'Font',left:'No indicada',right:'Identificada'},{criterion:'Evidència',left:'Sense contrast',right:'Verificada'},{criterion:'Decisió',left:'Pendent',right:'Justificada'}],t,6),t=>transformation('Revisió del text',{before:'Esborrany',action:'Contrast i revisió',after:'Text revisat'},t,6)];
for(let i=0;i<180;i++){const t=i/10;writeFileSync(join(out,`${String(i).padStart(3,'0')}.svg`),`<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 1920 1080">${patterns[Math.floor(t/6)](t%6)}</svg>`)}
