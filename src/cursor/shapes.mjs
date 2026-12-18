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
 if(i>=7)return extra(i);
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

// Additional states share a high-contrast outline and the same physical hotspot grid.
tips.push([16,16],[16,16],[16,16],[13,13],[13,13],[16,16],[4,3],[4,3],[4,3],[4,3],[16,16],[16,16]);
function extra(i){
 const fill=(d,c='#133958')=>'<path fill="'+c+'" stroke="white" stroke-width="1.6" stroke-linejoin="round" d="'+d+'"/>';
 const ink=d=>'<path fill="none" stroke="#a4dfff" stroke-width="2.2" d="'+d+'"/>';
 if(i===7)return fill('M16 2L22 9H18V14H23V10L30 16L23 22V18H18V23H22L16 30L10 23H14V18H9V22L2 16L9 10V14H14V9H10Z')+ink('M12 16H20M16 12V20');
 if(i===8||i===9)return fill(i===8?'M11 29L3 17Q2 12 8 15L10 17L7 8Q7 4 11 6L14 13L13 4Q15 1 17 4L18 13L20 5Q22 3 24 6L22 15L26 10Q30 9 29 14L25 25L21 29Z':'M10 27L4 18Q3 13 8 14V10Q10 6 13 10Q16 5 19 9Q23 6 24 11Q29 10 27 18L23 27Z')+ink('M12 23H22');
 if(i===10||i===11)return fill('M18 22A11 11 0 1 1 22 18L30 26L26 30Z')+ink('M7 13H19'+(i===10?'M13 7V19':''));
 if(i===12)return fill('M16 3A13 13 0 1 0 16.01 3Z','#a52c49')+'<path stroke="white" stroke-width="3" d="M9 9L23 23"/>';
 if(i>=13&&i<=16)return cursor(2,0)+fill('M17 15H28L31 18V28L28 31H17L14 28V18Z')+ink(['M17 23H28M22.5 18V28','M18 27L27 19M19 19H27V27','M19 21Q19 16 24 19Q28 21 22 24V25M22 27V29','M18 20H27M18 23H27M18 26H24'][i-13]);
 if(i===17)return fill('M6 7H26V27H6Z')+ink('M10 12H22M10 16H22M10 20H17');
 return fill('M3 10L10 3H22L29 10V22L22 29H10L3 22Z')+ink('M9 16H23M16 9V23');
}
