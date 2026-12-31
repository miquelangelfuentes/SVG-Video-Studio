import {process,compare} from '../../studio/components.js';
export const scenes={process:(t,s)=>process('From draft to decision',['Generate','Review','Decide'],t,s.end-s.start),comparison:(t,s)=>compare('Compare the result',['Draft','Revision'],t,s.end-s.start)};
