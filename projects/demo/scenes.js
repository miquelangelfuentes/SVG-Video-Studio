import {process,compare} from '../../studio/components.js';
export const scenes={process:(t,s,ctx)=>process('From draft to decision',['Generate','Review','Decide'],t,s.end-s.start,ctx),comparison:(t,s,ctx)=>compare('Compare the result',['Draft','Revision'],t,s.end-s.start,ctx)};
export const eventTargets={process:['reveal-0','reveal-1','reveal-2'],comparison:['reveal-0','reveal-1']};
