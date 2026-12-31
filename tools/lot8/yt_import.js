// Import et programmation en série dans YouTube Studio (lot 8). Page : studio.youtube.com/channel/UC5VV3zQs6bv_fgRC5On6YyQ/videos/short
// Mettre l'onglet au premier plan, puis : eval(await fetch('https://raw.githubusercontent.com/bigmind243/bigmind-shorts/main/tools/lot8/yt_import.js').then(r=>r.text())); await ytInit(213); run2(266);
// Suivi : LOG, RES (id + date confirmée), BUSY. Limite YouTube constatée : environ 100 mises en ligne par 24 h. Mois codé en dur : janvier 2027.
window.sl=ms=>new Promise(r=>setTimeout(r,ms));
window.requestAnimationFrame=f=>setTimeout(()=>f(performance.now()),16);
window.vis=q=>[...document.querySelectorAll(q)].filter(e=>e.offsetParent!==null&&e.getBoundingClientRect().width>0);
window.until=async(fn,ms,st=500)=>{for(let i=0;i<Math.max(ms/st*1.5,20);i++){let v;try{v=fn()}catch(e){}if(v)return v;await sl(st)}return null};
window.RES=window.RES||{};window.LOG=[];window.STOP=false;window.BUSY=false;
window.ytInit=async first=>{window.META=await fetch('https://raw.githubusercontent.com/bigmind243/bigmind-shorts/main/tools/lot8_meta.json').then(r=>r.json());for(let n=112;n<first;n++)RES[n]={id:'?',d:'déjà programmé'};
 // connexion locale : évite que Chrome ralentisse les minuteries quand la fenêtre est masquée
 window.pa=new RTCPeerConnection();window.pb=new RTCPeerConnection();pa.onicecandidate=e=>e.candidate&&pb.addIceCandidate(e.candidate);pb.onicecandidate=e=>e.candidate&&pa.addIceCandidate(e.candidate);window.dc=pa.createDataChannel('x');await pa.setLocalDescription(await pa.createOffer());await pb.setRemoteDescription(pa.localDescription);await pb.setLocalDescription(await pb.createAnswer());await pa.setRemoteDescription(pb.localDescription);return META.length};
window.confDlgs=()=>[...document.querySelectorAll('ytcp-video-share-dialog,ytcp-uploads-still-processing-dialog')].filter(d=>[...d.querySelectorAll('button')].some(b=>/Fermer/.test(b.innerText)&&b.getBoundingClientRect().width>0));
window.closeConf=()=>confDlgs().forEach(d=>[...d.querySelectorAll('button')].filter(b=>/Fermer/.test(b.innerText)).forEach(b=>b.click()));
window.sched=async m=>{const want=(+m.date.slice(8))+' janv. 2027',day=+m.date.slice(8),trg=()=>vis('ytcp-visibility-scheduler ytcp-text-dropdown-trigger')[0],mon=()=>[...document.querySelectorAll('.calendar-month')].filter(x=>x.offsetParent&&/JANV\. 2027/.test(x.innerText));
 for(let t=0;t<4;t++){let mo=mon();if(!mo.length){(trg().querySelector('#right-container,.container,[role=button]')||trg()).click();await sl(1200);mo=mon();}
  if(mo.length){let d=[...mo[mo.length-1].querySelectorAll('.calendar-day')].find(x=>x.innerText.trim()==String(day));d&&d.click();await sl(900);}
  if(trg().innerText.trim()==want)break;}
 for(let t=0;t<4;t++){let i=vis('ytcp-visibility-scheduler input')[0];if(i.value==m.time)break;i.focus();i.click();await sl(900);let o=vis('tp-yt-paper-item').find(x=>x.innerText.trim()==m.time);if(o){o.click();await sl(700);}}
 return [trg().innerText.trim(),vis('ytcp-visibility-scheduler input')[0].value,want]};
window.one=async m=>{
 let r=await fetch('https://raw.githubusercontent.com/bigmind243/bigmind-shorts/main/'+m.file);if(!r.ok)throw 'fetch '+r.status;let bl=await r.blob();if(bl.size<300000)throw 'petit';
 for(let t=0;t<3&&!document.querySelector('ytcp-uploads-dialog input[name=Filedata]');t++){vis('button').find(x=>x.innerText.trim()=='Créer').click();await sl(1000);let it=vis('tp-yt-paper-item').find(x=>/Importer des vid/.test(x.innerText));it&&it.click();await until(()=>document.querySelector('ytcp-uploads-dialog input[name=Filedata]'),6000);}
 let inp=document.querySelector('ytcp-uploads-dialog input[name=Filedata]');if(!inp)throw 'pas de champ fichier';await sl(600);
 let dt=new DataTransfer();dt.items.add(new File([bl],m.file,{type:'video/mp4'}));inp.files=dt.files;inp.dispatchEvent(new Event('change',{bubbles:true}));
 const D=()=>document.querySelector('ytcp-uploads-dialog').innerText,re=/(?:shorts|youtu\.be)\/([\w-]{11})/;let lim=false;
 let ok=await until(()=>{if(/Limite quotidienne/i.test(D())){lim=true;return 1}return D().includes(m.file)&&vis('#title-textarea #textbox')[0]&&re.test(D())},60000);
 if(lim)throw 'LIMITE QUOTIDIENNE';if(!ok)throw 'import: '+D().slice(-300);
 await sl(1500);let id=D().match(re)[1];RES[m.n]={id,d:'BROUILLON'};
 for(let [sel,t] of [['#title-textarea #textbox',m.title],['#description-textarea #textbox',m.desc]]){let good=false;for(let k=0;k<3&&!good;k++){let e=vis(sel)[0];e.focus();document.execCommand('selectAll');document.execCommand('insertText',false,t);await sl(500);good=e.innerText.replace(/\s+/g,'').startsWith(t.replace(/\s+/g,'').slice(0,60))&&Math.abs(e.innerText.replace(/\s/g,'').length-t.replace(/\s/g,'').length)<12;}if(!good)throw 'texte '+sel;}
 let k=vis('[name=VIDEO_MADE_FOR_KIDS_NOT_MFK]')[0];k.click();await sl(500);if(k.getAttribute('aria-checked')!='true')throw 'enfants';
 await until(()=>/Mise en ligne terminée|Vérification|traitement/i.test(D().slice(-300)),60000);
 vis('#step-badge-3')[0].click();await until(()=>vis('#second-container-expand-button')[0]||vis('ytcp-visibility-scheduler')[0],8000);await sl(700);
 let ex=vis('#second-container-expand-button')[0];if(ex&&!vis('ytcp-visibility-scheduler input')[0]){ex.click();await until(()=>vis('ytcp-visibility-scheduler input')[0],6000);await sl(500);}
 let s=await sched(m);for(let q=0;q<4&&(s[0]!=s[2]||s[1]!=m.time);q++){await sl(1500);s=await sched(m)}if(s[0]!=s[2]||s[1]!=m.time)throw 'date '+s;
 let want=(+m.date.slice(8))+' janvier 2027 à '+m.time;await sl(600);vis('#done-button button, #done-button')[0].click();
 let done=await until(()=>{let o=vis('button').filter(x=>x.innerText.trim()=='OK').at(-1);if(o)o.click();return confDlgs().map(d=>d.innerText.replace(/\u00a0/g,' ')).find(x=>x.includes(m.title.slice(0,25))&&/janvier 2027 à \d\d:\d\d/.test(x))},45000,900);
 if(!done)throw 'pas de confirmation';let dd=done.match(/le (\d+(?:er)? janvier 2027 à \d\d:\d\d)/);RES[m.n]={id,d:dd[1]};if(dd[1]!=want)throw 'date finale '+dd[1]+' / '+want;
 closeConf();await sl(1800)};
window.run2=async b=>{if(BUSY)return;window.BUSY=true;for(let n=112;n<=b&&!STOP;n++){if(RES[n]&&RES[n].d!='BROUILLON')continue;let t=Date.now();const m=META[n-112];try{await one(m);LOG.push(n+' '+RES[n].id+' '+RES[n].d+' '+Math.round((Date.now()-t)/1000)+'s')}catch(e){LOG.push('ERR '+n+' '+e);break}}window.BUSY=false};
'prêt'
