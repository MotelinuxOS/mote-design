import {cursor,tips} from './shapes.mjs';
import {writeFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
const png=svg=>execFileSync('rsvg-convert',[],{input:svg});
const wrap=(w,h,body)=>`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}">${body}</svg>`;
const place=(i,x,y,n)=>`<g transform="translate(${x} ${y}) scale(${n/32})">${cursor(2,i)}</g>`;
const label=(x,y,s,size,color='#e7f5ff')=>`<text x="${x}" y="${y}" font-family="Helvetica Neue,sans-serif" font-size="${size}" fill="${color}">${s}</text>`;
let sheet='<rect width="1080" height="540" fill="#081d31"/>'+label(50,62,'MOTE   /   POINTER SYSTEM                                      01    —    CRYSTAL',18,'#a4dfff')+label(48,154,'Mote Crystal',68)+label(52,204,'Ice blue   ·   32 unit grid   ·   1.8 unit outline',22)+place(0,749,14,273);
['133958','468cbc','a4dfff','ffffff'].forEach((c,j)=>{
 const x=52+j*164;
 sheet+='<rect x="'+x+'" y="247" width="28" height="28" rx="5" fill="#'+c+'" stroke="#779bb6"/>'+label(x+38,268,'#'+c,17);
});
sheet+='<rect y="320" width="1080" height="640" fill="#edf5fb"/>';
const samples=[
 ['Arrow',0],['Link',1],['Text',2],['Progress',3],['Wait',4],['Crosshair',6],
 ['Move',7],['Grab',8],['Grabbing',9],['Zoom in',10],['Zoom out',11],['Blocked',12],
 ['Copy',13],['Alias',14],['Help',15],['Menu',16],['Vertical text',2,90],['Cell',18],
 ['East / West',5],['North / South',5,90],['NW / SE',5,45],['NE / SW',5,-45]
];
samples.forEach(([name,id,deg=0],i)=>{
 const x=48+(i%6)*172,y=350+Math.floor(i/6)*155;
 sheet+='<g transform="rotate('+deg+' '+(x+38)+' '+(y+38)+')">'+place(id,x,y,76)+'</g>'+label(x,y+108,name,18,'#133958');
});
writeFileSync('Crystal.png',png(wrap(1080,960,sheet)));
let entries='';
for(const [id,i] of [['Arrow',0],['Wait',4],['Move',7],['IBeam',2],['13',1]]){
 const count=i===4?12:1;
 let reps='';
 for(const n of [32,64]){
 let strip='';
 for(let f=0;f<count;f++)strip+='<g transform="translate(0 '+f*n+') scale('+n/32+') rotate('+f*5+' 16 16)">'+cursor(2,i)+'</g>';
 reps+='<data>'+png(wrap(n,n*count,strip)).toString('base64')+'</data>';
 }
 entries+=`<key>com.apple.${id==='13'?'cursor':'coregraphics'}.${id}</key><dict>
 <key>FrameCount</key><integer>${count}</integer>
 <key>FrameDuration</key><real>${i===4?0.08:1}</real>
 <key>HotSpotX</key><real>${tips[i][0]}</real>
 <key>HotSpotY</key><real>${tips[i][1]}</real>
 <key>PointsWide</key><real>32</real><key>PointsHigh</key><real>32</real>
 <key>Representations</key><array>${reps}</array></dict>`;
}
writeFileSync('Mote-Crystal.cape',`<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0"><dict>
<key>Author</key><string>Mote Linux</string>
<key>CapeName</key><string>Mote Crystal</string>
<key>Identifier</key><string>org.motelinux.crystal</string>
<key>CapeVersion</key><real>0.2</real>
<key>Cloud</key><false/>
<key>MinimumVersion</key><real>2</real>
<key>Version</key><real>2</real>
<key>Cursors</key><dict>${entries}</dict></dict></plist>`);
