const fs=require('fs');const {createCanvas,loadImage}=require('@napi-rs/canvas');
const html=fs.readFileSync('index.html','utf8');
const grab=n=>{const i=html.indexOf('function '+n+'(');const j=html.indexOf('\nfunction ',i+2);return html.slice(i,j)};
const acc=html.slice(html.indexOf('const OG_BG'),html.indexOf('\nasync function ogLogoSpec'));
eval([acc,grab('ogFit'),grab('ogDraw')].join('\n'));
global.document={body:{}};
global.getComputedStyle=()=>({getPropertyValue:()=>'#6d4aff',fontFamily:'"Tajawal","Segoe UI",sans-serif'});
(async()=>{
  const svgTxt=fs.readFileSync('images/577999657d32d3f099e4b0b07347bcf4.svg','utf8');
  const m=/viewBox\s*=\s*["']([0-9.\-+\s,]+)["']/i.exec(svgTxt);
  const q=m[1].trim().split(/[\s,]+/).map(Number);const ar=q[2]/q[3];
  console.log('viewBox ar',ar.toFixed(3));
  const im=await loadImage('images/577999657d32d3f099e4b0b07347bcf4.svg');
  const H=150,W=Math.round(H*ar);
  const lc=createCanvas(W,H);const lx=lc.getContext('2d');
  lx.drawImage(im,0,0,W,H);
  lx.globalCompositeOperation='source-in';lx.fillStyle='#fff';lx.fillRect(0,0,W,H);
  fs.writeFileSync('/tmp/logo-sil.png',lc.toBuffer('image/png'));
  for(const [name,cap,sub] of [['logo-only','',''],['logo-name','MT','مصمم جرافيك']]){
    const cv=createCanvas(1200,630);
    ogDraw(cv.getContext('2d'),1200,630,{layout:'logo',caption:cap,sub,align:'center',logo:{cv:lc,W,H}},1);
    fs.writeFileSync('/tmp/card-'+name+'.png',cv.toBuffer('image/png'));
  }
  console.log('done',W,H);
})();
