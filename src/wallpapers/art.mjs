import {readFileSync,writeFileSync} from 'node:fs';
const logo=readFileSync('mote.svg','utf8').match(/ d="([^"]+)/)[1];
const themes={
 glacier:['031828','096775','3bf1c7','a3faff','0c354b'],
 prism:['0e0925','4d368f','e6a6ff','91deff','28186c'],
 flare:['230b20','a43348','ffbb62','fff4bb','592038']
};
for(const [name,[base,mid,light,ice,dark]] of Object.entries(themes)){
 const grad=(id,colors,angle=0)=>`<linearGradient id="${id}" gradientTransform="rotate(${angle} .5 .5)">${colors.map((c,i)=>`<stop offset="${i/(colors.length-1)}" stop-color="#${c}"/>`).join('')}</linearGradient>`;
 let svg=`<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="3840" height="2160" viewBox="0 0 1920 1080">
 <defs>
 <path id="mark" fill-rule="evenodd" d="${logo}"/>
 <radialGradient id="sky" cx="62%" cy="36%" r="71%"><stop stop-color="#${light}"/><stop offset=".43" stop-color="#${mid}"/><stop offset="1" stop-color="#${base}"/></radialGradient>
 ${grad('face',[ice,light,mid,dark,mid,light],57)}
 ${grad('edge',[dark,ice,mid,base,light,dark,ice,mid,base,light],24)}
 ${grad('rim',['ffffff',mid,ice,light,'ffffff'],135)}
 ${grad('floor',[mid,base,dark],65)}
 </defs>
 <rect width="1920" height="1080" fill="url(#sky)"/>`;
 const use=(fill,extra='')=>`<use xlink:href="#mark" fill="url(#${fill})" ${extra}/>`;
 for(let i=0;i<6;i++){
 const k=76-i*7;
 svg+=`<g transform="translate(960 540) rotate(-12) scale(${k}) translate(-16 -16)" opacity=".27">${use('floor','stroke="url(#edge)" stroke-width=".035"')}</g>`;
 }
 svg+='<g transform="translate(960 540) rotate(-12) skewX(-9) scale(27 24) translate(-16 -16)">';
 for(let i=36;i>=1;i--)svg+=use('edge',`transform="translate(${i*.03} ${i*.06})" stroke="url(#edge)" stroke-width=".09"`);
 svg+=use('face','opacity=".97" stroke="url(#rim)" stroke-width=".13"');
 svg+='<path d="M0 16L8 4H24L7 10Z M11 10L24 4L16 15Z M25 10L32 16L25 22Z M8 28L16 21L24 28Z" fill="white" opacity=".13"/>';
 svg+='<path d="M0 16L7 22L8 28Z M24 4L25 10L32 16Z M11 22L16 21L8 28Z" opacity=".18"/>';
 svg+=use('rim','fill-opacity=".05" stroke="white" stroke-width=".035"')+'</g></svg>';
 writeFileSync('art/'+name+'.svg',svg);
}

// Paper series: off-centre folded layers leave an open field for desktop shortcuts.
for(const [id,a,b,c,d] of [
 ['mist','f6fffd','bce8de','7bc7bc','176359'],
 ['linen','fff9ee','f7d9b9','e4a786','954939'],
 ['frost','f8faff','d7e5ff','9bb8ed','364b87']
]){
 const defs=[a,b,c].map((color,i)=>`<linearGradient id="p${i}" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#${color}"/><stop offset="1" stop-color="#${[b,c,d][i]}"/></linearGradient>`).join('');
 let svg=`<svg xmlns="http://www.w3.org/2000/svg" width="3840" height="2160" viewBox="0 0 1920 1080"><defs>${defs}</defs><rect width="1920" height="1080" fill="url(#p0)"/>`;
 for(let j=0;j<7;j++){
  svg+=`<path transform="translate(${j*106} 0)" d="M-120 1100L660 470L820 470L1310 -20H2200V1100Z" fill="url(#p${j<3?0:1})" stroke="white" stroke-opacity=".6"/>`;
 }
 svg+='<path d="M0 760L680 1080H0Z" fill="url(#p1)"/><path d="M0 910L440 1080H0Z" fill="url(#p2)"/>';
 for(const [y,color] of [[548,d],[540,'ffffff']])svg+=`<path fill-rule="evenodd" d="${logo}" transform="translate(1220 ${y}) scale(13) translate(-16 -16)" fill="#${color}"/>`;
 writeFileSync('art/'+id+'.svg',svg+'</svg>');
}
