import {apps,symbols} from './extended.mjs';
import {writeFileSync} from 'node:fs';
const navy='#133958',blue='#468cbc',ice='#a4dfff',mint='#70d6bc',white='#effaff';
const path=(d,c=navy)=>'<path fill="'+c+'" d="'+d+'"/>';
const line=(d,c=white,w=3)=>'<path fill="none" stroke="'+c+'" stroke-width="'+w+'" stroke-linejoin="bevel" d="'+d+'"/>';
const frame=path('M3 11L8 6H40L45 11V37L40 42H8L3 37Z');
const icons={
 Files:path('M3 10L7 6H19L25 12H41L45 16V37L40 42H8L3 37Z')+path('M7 15H41V36H7Z',white)+path('M2 19H46L41 41H7Z',blue)+path('M2 19H46L7 41Z',ice),
 Terminal:frame+path('M3 11L8 6H40L45 11Z',ice)+path('M45 14V37L40 42H16Z','#215779')+line('M11 18L19 25L11 32',mint,4)+line('M24 32H36'),
 Settings:path('M13 4H35L46 24L35 44H13L2 24Z')+path('M13 4H35L24 24L2 24Z',ice)+path('M35 4L46 24L35 44L24 24Z',blue)+path('M18 13H30L36 24L30 35H18L12 24Z',white)+path('M20 17H28L32 24L28 31H20L16 24Z'),
 Store:path('M7 15H41L45 38L40 43H8L3 38Z')+line('M16 18V10L20 6H28L32 10V18',blue,4)+path('M7 15H41L3 38Z',mint)+path('M41 15L45 38L40 43H8Z','#277f82')+line('M24 21V35M17 28H31'),
};
const small={
 wifi:'M2 6L5 3H11L14 6M4 9L7 6H9L12 9M6 12L8 10L10 12M8 13V15',
 battery:'M1 4H13V12H1ZM15 6V10M4 6V10M7 6V10M10 6V10',
 volume:'M1 6H4L8 3V13L4 10H1ZM10 5L12 8L10 11M12 2L15 8L12 14',
 search:'M2 5L5 2H9L12 5V9L9 12H5L2 9ZM11 11L15 15'
};
Object.assign(icons,apps({path,line,frame,ice,blue,mint,white}));
Object.assign(small,symbols);
let sheet='<rect width="960" height="840" fill="#f0f7fb"/><rect y="534" width="960" height="306" fill="#102b44"/>';
const label=(x,y,s,size,c=navy)=>'<text x="'+x+'" y="'+y+'" font-family="Helvetica Neue,sans-serif" font-size="'+size+'" fill="'+c+'">'+s+'</text>';
const save=(name,n,body)=>writeFileSync(name+'.svg','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+n+' '+n+'" width="'+n+'" height="'+n+'">'+body+'</svg>');
sheet+=label(46,56,'Mote Crystal   /   System icons',30)+label(747,52,'01     —     CORE',16);
Object.entries(icons).forEach(([key,body],i)=>{
 save('mote-'+key.toLowerCase(),48,body);
 const x=46+i%4*224,y=96+Math.floor(i/4)*107;
 sheet+='<g transform="translate('+x+' '+y+') scale(1.5)">'+body+'</g>'+label(x+80,y+44,key,18);
});
Object.entries(small).forEach(([key,d],i)=>{
 save(key+'-symbolic',16,line(d,'currentColor',1.5));
 const x=34+i%6*152,y=574+Math.floor(i/6)*68;
 sheet+='<g transform="translate('+x+' '+y+') scale(1.6)">'+line(d,white,1.5)+'</g>'+label(x+34,y+18,key,14,ice);
});
writeFileSync('Crystal-Icons.svg','<svg xmlns="http://www.w3.org/2000/svg" width="960" height="840">'+sheet+'</svg>');
