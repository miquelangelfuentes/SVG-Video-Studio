// Provisional audiovisual design system; native SVG coordinates, no external assets.
const freeze = o => Object.freeze(o);
export const design = freeze({
  canvas: freeze({width:1920,height:1080}),
  safe: freeze({left:120,right:1800,top:72,bottom:864}),
  captions: freeze({left:192,right:1728,top:886,bottom:1048}),
  font: freeze({family:'DejaVu Sans, sans-serif',title:68,label:52,body:44,small:36,lineHeight:1.15}),
  space: freeze({xs:12,sm:24,md:36,lg:60,xl:96}),
  color: freeze({paper:'#F8FAFC',ink:'#182536',accent:'#245F85',onAccent:'#FFFFFF',surface:'#DBE7EE',surfaceAlt:'#E3EBF0',connector:'#526E80',muted:'#45596A'}),
  radius:12, stroke:8
});
export function contrast(a,b){
  const luminance=hex=>{if(!/^#[\da-f]{6}$/i.test(hex))throw Error('Use six-digit hex colours');const c=[1,3,5].map(i=>parseInt(hex.slice(i,i+2),16)/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4);return .2126*c[0]+.7152*c[1]+.0722*c[2]};
  const x=luminance(a),y=luminance(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05);
}
export function columns(count,gap=design.space.lg){
  const {left,right}=design.safe;
  if(!Number.isInteger(count)||count<1||count>6||!Number.isFinite(gap)||gap<0||gap*(count-1)>=right-left)throw Error('Invalid column layout');
  const width=(right-left-(count-1)*gap)/count;
  return Array.from({length:count},(_,i)=>({x:left+i*(width+gap),width}));
}
export function insideSafe({x,y,width,height}){
  const s=design.safe;return [x,y,width,height].every(Number.isFinite)&&width>=0&&height>=0&&x>=s.left&&y>=s.top&&x+width<=s.right+1e-8&&y+height<=s.bottom+1e-8;
}
