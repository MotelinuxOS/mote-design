import {cursor,tips} from './shapes.mjs';
import {mkdirSync,writeFileSync,symlinkSync,readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {resolve} from 'node:path';
const out=resolve(process.argv[2] || 'build');
const theme=out+'/Mote-Crystal';
const frames=out+'/frames';
const compile=!process.argv.includes('--frames-only');
mkdirSync(frames,{recursive:true});
if(compile){
 execFileSync('which',['xcursorgen']);
 mkdirSync(theme+'/cursors',{recursive:true});
 writeFileSync(theme+'/index.theme','[Icon Theme]\nName=Mote Crystal\nComment=Mote ice blue cursors\nInherits=Adwaita\n');
}
const shapes=[
 [0,'default left_ptr arrow top_left_arrow'],
 [1,'pointer hand2 hand1 pointing_hand'],
 [2,'text xterm'],
 [3,'progress left_ptr_watch'],
 [4,'wait watch'],
 [5,'ew-resize e-resize w-resize size_hor sb_h_double_arrow right_side left_side col-resize'],
 [5,'ns-resize n-resize s-resize size_ver sb_v_double_arrow top_side bottom_side row-resize',90],
 [5,'nwse-resize nw-resize se-resize size_fdiag top_left_corner bottom_right_corner',45],
 [5,'nesw-resize ne-resize sw-resize size_bdiag top_right_corner bottom_left_corner',-45],
 [6,'crosshair cross tcross'],
 [7,'move fleur dnd-move'],[8,'grab openhand hand'],[9,'grabbing closedhand'],
 [10,'zoom-in'],[11,'zoom-out'],[12,'not-allowed forbidden no-drop dnd-none'],
 [13,'copy dnd-copy'],[14,'alias dnd-link'],[15,'help question_arrow'],
 [16,'context-menu'],[2,'vertical-text vertical-text-cursor',90],
 [18,'cell']
];
writeFileSync(out+'/aliases.txt',shapes.map(row=>row[1]).join('\n'));
for(const [id,names,angle=0] of shapes){
 const [name,...aliases]=names.split(' ');
 const lines=[];
 const moving=id===3||id===4;
 for(const size of [24,32,40,48,64,96]){
  const [x,y]=tips[id].map(v=>Math.round(v*size/32));
  for(let f=0;f<(moving?12:1);f++){
   const png=name+'-'+size+'-'+f+'.png';
   // Rotate the ring only, keeping the progress arrow and its hotspot fixed.
   const icon=cursor(2,id).replace('><g><g fill="none"', '><g transform="rotate('+f*5+' 16 16)"><g fill="none"');
   if(moving&&!icon.includes('rotate('))throw Error('missing animation layer');
   const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="${size}" height="${size}" viewBox="0 0 32 32"><g transform="rotate(${angle} 16 16)">${icon}</g></svg>`;
   const data=execFileSync('rsvg-convert',[],{input:svg});
   if(data.readUInt32BE(16)!==size||data.readUInt32BE(20)!==size)throw Error(png);
   writeFileSync(frames+'/'+png,data);
   lines.push([size,x,y,png,moving?80:0].join(' '));
  }
 }
 writeFileSync(frames+'/'+name+'.cfg',lines.join('\n')+'\n');
 if(compile){
  const dest=theme+'/cursors/'+name;
  execFileSync('xcursorgen',[name+'.cfg',dest],{cwd:frames});
  if(readFileSync(dest).toString('ascii',0,4)!=='Xcur')throw Error(name);
  for(const alias of aliases)symlinkSync(name,theme+'/cursors/'+alias);
 }
}
