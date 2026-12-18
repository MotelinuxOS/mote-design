export const themes=['Classic','Mint','Crystal'];
export const states=['Default','Link','Text','Busy','Wait','Resize','Precision'];
export const tips=[[4,3],[14,3],[16,16],[4,3],[16,16],[16,16],[16,16]];
const paths=[
'M4 3L26 19L16 20L10 28Z',
'M12 12V5C12 1 17 1 17 5V12C17 9 22 9 22 13C23 11 27 12 27 15V21L23 29H12L4 18C2 15 6 13 8 15L12 19Z',
'M10 4H22V8H18V24H22V28H10V24H14V8H10Z',
'','',
'M2 16L10 8V14H22V8L30 16L22 24V18H10V24Z',
'M14 3H18V12H14Z M14 20H18V29H14Z M3 14H12V18H3Z M20 14H29V18H20Z'
];
export function cursor(t,i,spin=false){
 const body=['#191e25','#102b30','#133958'][t],accent=['#fff','#70efd0','#a4dfff'][t];
 const arrow=['M4 3L26 19H16L10 28Z','M4 3L26 18L24 20H16L11 28L9 27Z','M4 3L27 17L24 21L16 20L10 28L7 24Z'][t];
 const p=i===0||i===3?arrow:paths[i];
 let g=p?'<path d="'+p+'" fill="'+body+'" stroke="white" stroke-width="1.8" stroke-linejoin="'+(t===2?'bevel':'round')+'"/>':'';
 if(t&&p){
 const detail=['M8 9L21 18L15 17L11 23Z','M13 23H23L21 26H14Z','M15 9H17V23H15Z','','','M6 16L9 13V19Z M26 16L23 13V19Z','M15 15H17V17H15Z'];
 const a=i===3?0:i;
 g+='<path fill="'+accent+'" d="'+(a?detail[a]:t===1?'M11 22L9 12L14 17Z':'M6 6L23 18L15 16L10 24Z')+'"/>';
 if(t===2&&a===0)g+='<path fill="#468cbc" d="M6 6L15 16L10 24Z"/>';
 }
 if(i===3||i===4){
 const ring=t===2?'M10 6H22L28 16L22 26H10L4 16Z':'M16 5A11 11 0 1 1 15.999 5Z';
 g+='<g transform="'+(i===3?'translate(15 15) scale(.52)':'')+'"><g>'+
 (spin?'<animateTransform attributeName="transform" type="rotate" from="0 16 16" to="360 16 16" dur="1s" repeatCount="indefinite"/>':'')+
 '<g fill="none" stroke-linejoin="round" stroke-linecap="round"><path d="'+ring+'" stroke="white" stroke-width="7"/><path d="'+ring+'" stroke="'+body+'" stroke-width="4.5"/><path d="'+ring+'" stroke="'+accent+'" stroke-width="2.8" stroke-dasharray="'+(t===2?'8 4':'19 60')+'"/></g></g></g>';
 }
 return g;
}
