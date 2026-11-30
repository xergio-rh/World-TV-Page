// usage: node cdp_shot.js <url> <out.png> [width]
const [url,out,w='1440']=process.argv.slice(2);
const fs=require('fs');
(async()=>{
  const t=await (await fetch('http://127.0.0.1:9222/json/new?about:blank',{method:'PUT'})).json();
  const ws=new WebSocket(t.webSocketDebuggerUrl); await new Promise(r=>ws.onopen=r);
  let id=0; const pend={};
  ws.onmessage=e=>{const m=JSON.parse(e.data); if(m.id&&pend[m.id]){pend[m.id](m.result);delete pend[m.id];}};
  const send=(method,params={})=>new Promise(r=>{const i=++id;pend[i]=r;ws.send(JSON.stringify({id:i,method,params}));});
  await send('Emulation.setDeviceMetricsOverride',{width:+w,height:900,deviceScaleFactor:1,mobile:+w<600});
  await send('Page.enable'); await send('Page.navigate',{url});
  await new Promise(r=>setTimeout(r,6000));
  // scroll to trigger lazy content
  const h=(await send('Runtime.evaluate',{expression:'document.documentElement.scrollHeight',returnByValue:true})).result.value;
  for(let y=0;y<h;y+=700){await send('Runtime.evaluate',{expression:`scrollTo(0,${y})`});await new Promise(r=>setTimeout(r,150));}
  await send('Runtime.evaluate',{expression:'scrollTo(0,0)'}); await new Promise(r=>setTimeout(r,800));
  const H=(await send('Runtime.evaluate',{expression:'document.documentElement.scrollHeight',returnByValue:true})).result.value;
  const s=await send('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y:0,width:+w,height:Math.min(H,12000),scale:1}});
  fs.writeFileSync(out,Buffer.from(s.data,'base64')); console.log(out,H);
  await fetch('http://127.0.0.1:9222/json/close/'+t.id); process.exit(0);
})();
