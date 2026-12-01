// ================= VERBINDUNG (PeerJS, direkt zwischen Geräten) =================
const NET={peer:null,conns:[],role:null,code:null};
function peerOpts(){const q=new URLSearchParams(location.search);const h=q.get("peer");if(h){const[host,port]=h.split(":");return{host,port:+port||9000,path:"/",secure:false,debug:0}}return{debug:0}}
function newCode(n){const A="ABCDEFGHJKMNPQRSTUVWXYZ23456789";const r=crypto.getRandomValues(new Uint8Array(n||5));return Array.from(r,x=>A[x%A.length]).join("")}
function netClose(){try{NET.conns.forEach(c=>c.close());if(NET.peer)NET.peer.destroy()}catch(e){}NET.peer=null;NET.conns=[];NET.role=null}
function netHost(prefix,code,h){netClose();if(typeof Peer==="undefined"){h.err({type:"browser-incompatible"});return}NET.role="host";NET.code=code;const p=new Peer(prefix+code,peerOpts());NET.peer=p;
  p.on("open",()=>h.ready());
  p.on("connection",c=>{c.on("open",()=>{NET.conns.push(c);h.conn(c,true)});c.on("data",d=>h.msg(d,c));c.on("close",()=>{NET.conns=NET.conns.filter(x=>x!==c);h.conn(c,false)})});
  p.on("disconnected",()=>{try{p.reconnect()}catch(e){}});
  p.on("error",e=>h.err(e))}
function netJoin(prefix,code,h){netClose();if(typeof Peer==="undefined"){h.err({type:"browser-incompatible"});return}NET.role="guest";NET.code=code;const p=new Peer(undefined,peerOpts());NET.peer=p;
  p.on("open",()=>{const c=p.connect(prefix+code,{reliable:true});c.on("open",()=>{NET.conns=[c];h.open(c)});c.on("data",d=>h.msg(d,c));c.on("close",()=>h.err({type:"closed"}))});
  p.on("error",e=>h.err(e))}
function send(m,c){(c?[c]:NET.conns).forEach(x=>{try{x.send(m)}catch(e){}})}
function errText(e){return({"peer-unavailable":"Diesen Code gibt es gerade nicht. Ist das andere Gerät noch auf der Seite geöffnet?","unavailable-id":"Dieser Code ist schon vergeben. Bitte neu starten.","network":"Keine Verbindung zum Vermittlungsdienst. Ist das Internet an?","server-error":"Der Vermittlungsdienst antwortet gerade nicht. Bitte später noch einmal versuchen.","browser-incompatible":"Dieser Browser kann keine direkte Verbindung aufbauen. Probiert Chrome, Safari oder Firefox.","closed":"Die Verbindung wurde beendet."})[e&&e.type]||"Die Verbindung hat nicht geklappt. Probiert es noch einmal, notfalls in einem anderen WLAN oder mit mobilen Daten."}
function qrSVG(text){try{const q=qrcode(0,"M");q.addData(text);q.make();return q.createSvgTag({cellSize:4,margin:2,scalable:true})}catch(e){return""}}
function baseURL(){return location.origin+location.pathname}
const clean=t=>String(t??"").replace(/<(?!\/?b>)[^>]*>/gi,"").slice(0,700);
function cleanCard(c){if(!c||!DECKS[c.deck])return null;const o={deck:c.deck};["t","txt","name","typ","satz","kd","hin","vor","bsp","zeigt","unter","aus","szene","loes"].forEach(k=>{if(c[k]!=null)o[k]=DECKS[c.deck].kind==="persp"&&k==="txt"?clean(c[k]):String(c[k]).slice(0,700)});return o}
async function shareText(text,title){try{if(navigator.share){await navigator.share({title:title||"Liebst du mich noch?",text});return true}}catch(e){if(e&&e.name==="AbortError")return true}try{await navigator.clipboard.writeText(text);alert("Kopiert. Füge den Text jetzt in WhatsApp, Signal oder eine Mail ein.");return true}catch(e){prompt("Kopiere diesen Text:",text);return true}}

// ================= ZU ZWEIT AUF ZWEI HANDYS =================
let Z=null;
VIEWS.zwei=()=>{setTitle("Zu zweit auf zwei Handys");if(Z&&Z.stage==="play"&&NET.conns.length){renderZwei();return}Z={stage:"start",me:null,other:"",round:null,mine:null};renderZwei()};
const ZKIND=[["kennen","Wie gut kennst du mich?","Einer antwortet über sich, der andere tippt."],["gleich","Gleiche Frage","Beide antworten auf dieselbe Frage."],["kk","Kamera oder Kopf","Beide stimmen verdeckt ab."],["muster","Muster-Selbstblick","Jeder wählt sein Muster und tippt das des Gegenübers."],["skala","Gleichzeitig einschätzen","Beide schätzen eine Frage von 0 bis 6 ein."]];
function myName(){return S.myName||""}
function renderZwei(){
  const st=Z.stage;let h="";
  if(st==="start")h=`<div class="box" style="max-width:620px;margin:0 auto"><h2 style="margin-bottom:8px">Zwei Handys, eine Runde</h2><p>Jeder spielt auf dem eigenen Handy. Antworten bleiben wirklich verdeckt, bis beide fertig sind, dann wird gleichzeitig aufgedeckt.</p><div class="lbl" style="margin-top:14px">Dein Name</div><input id="zmy" value="${esc(myName())}" placeholder="Wie heißt du?"><div class="row" style="margin-top:14px"><button class="btn c" onclick="zHost()">Einladen</button><button class="btn l" onclick="Z.stage='code';renderZwei()">Ich habe einen Code</button></div><p class="small mut" style="margin-top:14px">Die Verbindung läuft direkt zwischen euren Geräten. Ein Vermittlungsdienst (PeerJS) stellt nur den Kontakt her, Antworten werden verschlüsselt übertragen und nirgends gespeichert.</p></div>`;
  if(st==="code")h=`<div class="box" style="max-width:520px;margin:0 auto"><h2 style="margin-bottom:8px">Code eingeben</h2><div class="lbl">Dein Name</div><input id="zmy" value="${esc(myName())}"><div class="lbl" style="margin-top:12px">Code vom anderen Handy</div><input id="zcode" style="text-transform:uppercase;font-size:24px;letter-spacing:.2em" maxlength="5" value="${esc(Z.code||"")}"><div class="row" style="margin-top:14px"><button class="btn c" onclick="zJoin($('#zcode').value)">Verbinden</button><button class="btn l" onclick="Z.stage='start';renderZwei()">Zurück</button></div></div>`;
  if(st==="wait")h=`<div class="box" style="max-width:520px;margin:0 auto;text-align:center"><div class="lbl">Einladung</div><h2>Scannt den Code mit dem anderen Handy</h2><div style="max-width:240px;margin:14px auto">${qrSVG(baseURL()+"#join="+Z.code)}</div><p>oder gebt diesen Code ein:</p><div style="font-family:Fraunces;font-size:44px;letter-spacing:.2em;margin:6px 0">${Z.code}</div><p class="small mut" id="zst">${Z.status||"Warte auf das andere Handy …"}</p><div class="row" style="justify-content:center;margin-top:10px"><button class="btn s l" onclick="shareText('Spielst du mit? '+baseURL()+'#join='+Z.code)">Link teilen</button></div></div>`;
  if(st==="connecting")h=`<div class="box" style="max-width:520px;margin:0 auto;text-align:center"><h2>Verbinde …</h2><p class="small mut" style="margin-top:8px">${Z.status||""}</p><div class="row" style="justify-content:center;margin-top:12px"><button class="btn l s" onclick="netClose();Z.stage='start';renderZwei()">Abbrechen</button></div></div>`;
  if(st==="play")h=zPlayHTML();
  app().innerHTML=h;
  const my=$("#zmy");if(my)my.oninput=e=>{S.myName=e.target.value.slice(0,30);save()};
}
const zHandlers={
  msg:(d,c)=>{if(!d||typeof d!=="object")return;
    if(d.t==="hello"){Z.other=String(d.name||"").slice(0,30)||(Z.me==="A"?"Person B":"Person A");Z.stage="play";renderZwei();if(NET.role==="host")send({t:"hello",name:myName()||"Person A"},c)}
    if(d.t==="req"&&NET.role==="host")zNewRound(d.kind);
    if(d.t==="round"){Z.round=d.round;Z.round.card=cleanCard(Z.round.card);Z.mine=null;Z.reveal=null;renderZwei()}
    if(d.t==="ans"&&NET.role==="host"&&Z.round&&d.id===Z.round.id){Z.round.answers=Z.round.answers||{};Z.round.answers.B=d.val;zCheck()}
    if(d.t==="reveal"&&Z.round&&d.id===Z.round.id){Z.reveal=d.answers;renderZwei()}
  },
  err:e=>{Z.status=errText(e);if(Z.stage==="play"){modal(`<h2>Verbindung weg</h2><p>${esc(errText(e))}</p><div class="row" style="margin-top:12px"><button class="btn" onclick="closeModal();Z.stage='start';renderZwei()">Neu verbinden</button></div>`)}else{Z.stage=NET.role==="host"?"wait":"code";renderZwei()}}
};
function zHost(){Z.me="A";Z.code=newCode(5);Z.status="";Z.stage="wait";renderZwei();netHost("bu2p-",Z.code,{ready:()=>{},conn:(c,on)=>{if(!on&&Z.stage==="play")zHandlers.err({type:"closed"})},msg:zHandlers.msg,err:zHandlers.err})}
function zJoin(code){code=String(code||"").trim().toUpperCase();if(code.length<4)return;Z.me="B";Z.code=code;Z.stage="connecting";Z.status="Code "+code;renderZwei();netJoin("bu2p-",code,{open:c=>send({t:"hello",name:myName()||"Person B"}),msg:zHandlers.msg,err:zHandlers.err})}
function zNewRound(kind){
  if(NET.role!=="host"){send({t:"req",kind});return}
  const id=Date.now();let card=null,about=null;
  if(kind==="kennen"){card=draw("kennen");about=Z.round&&Z.round.kind==="kennen"&&Z.round.about==="A"?"B":"A"}
  if(kind==="gleich"){const ks=["geschichte","gute"].concat(D.persp.map(p=>p.key));for(let i=0;i<10&&!card;i++)card=draw(ks[Math.random()*ks.length|0],c=>(!c.t||c.t==="F")&&c.typ!=="Traum im Konflikt")}
  if(kind==="kk")card=draw("kamera");
  if(kind==="skala")card={deck:"kennen",txt:D.check[Math.random()*D.check.length|0]};
  Z.round={id,kind,card:card?cleanCard(card):null,about,answers:{},names:{A:myName()||"Person A",B:Z.other}};Z.mine=null;Z.reveal=null;
  send({t:"round",round:{id,kind,card:Z.round.card,about,names:Z.round.names}});renderZwei();
}
function zAnswer(val){if(!Z.round||Z.mine!=null)return;Z.mine=val;if(NET.role==="host"){Z.round.answers.A=val;zCheck()}else send({t:"ans",id:Z.round.id,val});renderZwei()}
function zCheck(){const a=Z.round.answers;if(a.A!=null&&a.B!=null){Z.reveal={A:a.A,B:a.B};send({t:"reveal",id:Z.round.id,answers:Z.reveal});renderZwei()}}
function zPlayHTML(){
  const r=Z.round,nm=p=>esc(p===Z.me?(myName()||"Du"):Z.other),me=Z.me,ot=me==="A"?"B":"A";
  const pick=`<div class="lbl" style="margin-top:6px">Nächste Runde wählen</div><div class="grid2">${ZKIND.map(k=>`<button class="pickc" onclick="zNewRound('${k[0]}')">${k[1]}<br><span class="small mut" style="font-weight:400">${k[2]}</span></button>`).join("")}</div>`;
  let head=`<div class="row" style="justify-content:space-between;margin-bottom:12px"><span class="badge on">Verbunden mit ${esc(Z.other)}</span><button class="btn s l" onclick="netClose();Z=null;go('home')">Trennen</button></div>`;
  if(!r)return `<div style="max-width:640px;margin:0 auto">${head}<div class="box">${pick}</div></div>`;
  let body="",input="";
  const card=r.card&&r.kind!=="skala"?cardHTML(r.card,{static:true}):"";
  if(r.kind==="kennen"){body=`<div class="hint">${r.about===me?"Die Frage ist über dich. Antworte ehrlich.":`Was würde ${esc(Z.other)} antworten? Tipp verdeckt.`}</div>`;input="text"}
  if(r.kind==="gleich"){body=`<div class="hint">Beide antworten für sich. Aufgedeckt wird gleichzeitig.</div>`;input="text"}
  if(r.kind==="kk"){body=`<div class="hint">Beobachtung oder Deutung?</div>`;input="kk"}
  if(r.kind==="muster"){body=`<div class="hint">Wähle das Muster, das am meisten zu dir passt, und tippe, welches ${esc(Z.other)} für sich wählt.</div>`;input="muster"}
  if(r.kind==="skala"){body=`<div class="box" style="text-align:center"><p style="font-family:Fraunces;font-size:22px">${esc(r.card.txt)}</p></div>`;input="skala"}
  let form="";
  if(Z.reveal){
    const A=Z.reveal,show=v=>{if(r.kind==="kk")return v==="K"?"Kamera":"Kopf";if(r.kind==="muster"){const ms=deck("muster");return `Ich: <b>${esc((ms[v.self]||{}).name)}</b><br>Tipp für das Gegenüber: ${esc((ms[v.tip]||{}).name)}`}return esc(v)};
    let extra="";
    if(r.kind==="kk")extra=`<div class="hint"><b>${r.card.kd==="K"?"Kamera.":"Kopf."}</b> ${esc(r.card.hin)}</div>`;
    if(r.kind==="kennen")extra=`<div class="hint">${r.about===me?"Wie nah war der Tipp?":"Wie nah warst du dran?"} Bei einem Fehltipp gilt: Erzähl mir mehr.</div>`;
    if(r.kind==="muster"){const hitA=A.B.tip===A.A.self,hitB=A.A.tip===A.B.self;extra=`<div class="hint">${hitA||hitB?"Mindestens ein Treffer. ":""}Jeder erzählt ein Beispiel zu seinem eigenen Muster. Das Gegenüber fragt nur nach.</div>`}
    if(r.kind==="skala"){const d=Math.abs(A.A-A.B);extra=`<div class="hint">${d>=2?"Ihr liegt auseinander. Erzählt euch, wie ihr zu eurer Zahl gekommen seid, neugierig und ohne zu verteidigen.":"Ihr seht es ähnlich. Was trägt dazu bei?"}</div>`}
    form=`<div class="vote"><div class="box"><div class="lbl">${nm(me)}</div><p>${show(A[me])}</p></div><div class="box"><div class="lbl">${nm(ot)}</div><p>${show(A[ot])}</p></div></div>${extra}`;
  }else if(Z.mine!=null){form=`<div class="box" style="text-align:center"><p><b>Gespeichert.</b> Warte auf ${esc(Z.other)} …</p></div>`}
  else{
    if(input==="text")form=`<textarea id="za" placeholder="Deine Antwort"></textarea><div class="acts" style="margin-top:10px"><button class="btn c" onclick="const v=$('#za').value.trim();if(v)zAnswer(v.slice(0,400))">Verdeckt abschicken</button></div>`;
    if(input==="kk")form=`<div class="kd"><button class="k" onclick="zAnswer('K')">Kamera</button><button class="d" onclick="zAnswer('D')">Kopf</button></div>`;
    if(input==="skala")form=`<div class="row" style="justify-content:center">${[0,1,2,3,4,5,6].map(n=>`<button class="tab" onclick="zAnswer(${n})">${n}</button>`).join("")}</div><p class="small mut" style="text-align:center;margin-top:6px">0 gar nicht, 6 sehr</p>`;
    if(input==="muster"){const ms=deck("muster");window._zm={};form=`<div class="lbl">Mein Muster</div><div class="grid2">${ms.map((m,i)=>`<button class="pickc" data-g="s" onclick="window._zm.self=${i};document.querySelectorAll('[data-g=s]').forEach(b=>b.classList.remove('sel'));this.classList.add('sel')">${esc(m.name)}</button>`).join("")}</div><div class="lbl" style="margin-top:12px">Mein Tipp für ${esc(Z.other)}</div><div class="grid2">${ms.map((m,i)=>`<button class="pickc" data-g="t" onclick="window._zm.tip=${i};document.querySelectorAll('[data-g=t]').forEach(b=>b.classList.remove('sel'));this.classList.add('sel')">${esc(m.name)}</button>`).join("")}</div><div class="acts" style="margin-top:12px"><button class="btn c" onclick="if(window._zm.self!=null&&window._zm.tip!=null)zAnswer({self:window._zm.self,tip:window._zm.tip})">Verdeckt abschicken</button></div>`}
  }
  return `<div style="max-width:640px;margin:0 auto">${head}${card}${body}${form}<div class="box" style="margin-top:16px">${pick}</div></div>`;
}

// ================= SEMINARMODUS =================
let SEM=null;
VIEWS.seminar=()=>{setTitle("Seminarmodus");if(SEM&&NET.peer){SEM.role==="lead"?renderLead():renderPart();return}SEM={role:null};renderSemStart()};
function renderSemStart(){app().innerHTML=`<div class="box" style="max-width:640px;margin:0 auto"><h2 style="margin-bottom:8px">Seminarmodus</h2><p>Für Paarseminare und Workshops. Die Leitung zeigt die Aufgaben über den Beamer, alle anderen machen mit dem eigenen Handy mit. Abstimmungen sind anonym, es werden keine Namen übertragen.</p><div class="row" style="margin-top:16px"><button class="btn c" onclick="semLead()">Ich leite</button><button class="btn l" onclick="SEM.role='code';renderSemCode()">Ich nehme teil</button></div><p class="small mut" style="margin-top:12px">Die Verbindungen laufen direkt zum Gerät der Leitung. Ein Vermittlungsdienst (PeerJS) stellt nur den Kontakt her. Es wird nichts gespeichert, nach dem Schließen der Seite ist alles weg.</p></div>`}
function renderSemCode(){app().innerHTML=`<div class="box" style="max-width:480px;margin:0 auto"><h2 style="margin-bottom:8px">Seminarcode</h2><input id="scode" style="text-transform:uppercase;font-size:26px;letter-spacing:.2em" maxlength="5"><div class="row" style="margin-top:14px"><button class="btn c" onclick="semJoin($('#scode').value)">Teilnehmen</button></div><p class="small mut" id="sst" style="margin-top:10px"></p></div>`}
// Leitung
function semLead(){SEM={role:"lead",code:newCode(5),act:null,votes:{},hidden:{},n:0,open:false};renderLead();
  netHost("bu2s-",SEM.code,{ready:()=>renderLead(),conn:(c,on)=>{SEM.n=NET.conns.length;if(on&&SEM.act)send({t:"act",act:semPublic()},c);renderLead()},
   msg:(d,c)=>{if(d&&d.t==="vote"&&SEM.act&&d.id===SEM.act.id&&SEM.open){let v=d.val;if(SEM.act.kind==="offen")v=String(v||"").slice(0,200).trim();if(SEM.act.kind==="skala")v=Math.max(0,Math.min(6,+v|0));if(v===""||v==null)return;SEM.votes[c.peer]=v;renderLead()}},
   err:e=>{modal(`<h2>Verbindungsproblem</h2><p>${esc(errText(e))}</p><div class="row" style="margin-top:12px"><button class="btn" onclick="closeModal()">Okay</button></div>`)}})}
function semPublic(){const a=SEM.act;return{id:a.id,kind:a.kind,q:a.q,card:a.card,options:a.options,open:SEM.open,solution:SEM.open?null:a.solution}}
function semStart(kind){
  const id=Date.now();let a={id,kind};
  if(kind==="kk"){const c=draw("kamera");a.card=cleanCard(c);a.q="Kamera oder Kopf?";a.options=["Kamera","Kopf"];a.solution=(c.kd==="K"?"Kamera. ":"Kopf. ")+c.hin}
  if(kind==="szene"){const c=draw("szenen");a.card=cleanCard(c);a.q="Welches Muster steckt in dieser Szene?";a.options=deck("muster").map(m=>m.name);a.solution="Lösungsidee: "+c.loes+". Es gibt mehrere richtige Antworten. Geht gemeinsam die vier Ebenen durch: Ereignis, Bedeutung, Schutz, Schleife."}
  if(kind==="musterich"){a.q="Welches Muster kennst du am besten von dir selbst?";a.options=deck("muster").map(m=>m.name)}
  if(kind==="skala"){a.q=$("#sq")?$("#sq").value.trim()||D.semskala[0]:D.semskala[0]}
  if(kind==="offen"){a.q=$("#so")?$("#so").value.trim()||D.semoffen[0]:D.semoffen[0]}
  SEM.act=a;SEM.votes={};SEM.hidden={};SEM.open=true;send({t:"act",act:semPublic()});renderLead();
}
function semClose(){SEM.open=false;send({t:"act",act:semPublic()});renderLead()}
function semResults(){
  const a=SEM.act,v=Object.values(SEM.votes),n=v.length;
  if(a.kind==="skala"){const c=[0,0,0,0,0,0,0];v.forEach(x=>c[x]++);const avg=n?(v.reduce((s,x)=>s+x,0)/n).toLocaleString("de-DE",{maximumFractionDigits:1}):"–";const mx=Math.max(1,...c);return `<div class="bars">${c.map((x,i)=>`<div class="bc"><div class="bv" style="height:${x/mx*100}%"></div><span>${i}</span><b>${x}</b></div>`).join("")}</div><p class="proj-s">Durchschnitt ${avg} · ${n} Antworten</p>`}
  if(a.kind==="offen"){const list=Object.entries(SEM.votes).filter(([k])=>!SEM.hidden[k]);return `<div class="wall">${list.map(([k,t])=>`<div class="note">${esc(t)}<button onclick="SEM.hidden['${k}']=1;renderLead()" title="Ausblenden">×</button></div>`).join("")||`<p class="mut">Noch keine Antworten.</p>`}</div><p class="proj-s">${n} Antworten · mit × lässt sich eine Antwort ausblenden</p>`}
  const opts=a.options,c=opts.map(()=>0);v.forEach(x=>{if(c[x]!=null)c[x]++});const mx=Math.max(1,...c);
  const order=opts.map((o,i)=>i).filter(i=>a.kind==="kk"||c[i]>0).sort((x,y)=>c[y]-c[x]);
  return `<div class="hbars">${order.map(i=>`<div class="hb"><span>${esc(opts[i])}</span><div><i style="width:${c[i]/mx*100}%"></i></div><b>${c[i]}</b></div>`).join("")||`<p class="mut">Noch keine Stimmen.</p>`}</div><p class="proj-s">${n} Stimmen</p>`;
}
function renderLead(){
  const a=SEM.act,link=baseURL()+"#seminar="+SEM.code;
  const ctrl=`<div class="box noprint" style="margin-top:18px"><div class="lbl">Neue Aufgabe</div><div class="row"><button class="btn s" onclick="semStart('kk')">Kamera oder Kopf</button><button class="btn s" onclick="semStart('szene')">Fremde Paare</button><button class="btn s" onclick="semStart('musterich')">Mein Muster</button></div>
   <div class="row" style="margin-top:10px"><select id="sq" style="flex:1">${D.semskala.map(q=>`<option>${esc(q)}</option>`).join("")}</select><button class="btn s" onclick="semStart('skala')">Skala 0 bis 6</button></div>
   <div class="row" style="margin-top:10px"><input id="so" list="sol" placeholder="Offene Frage" style="flex:1"><datalist id="sol">${D.semoffen.map(q=>`<option value="${esc(q)}">`).join("")}</datalist><button class="btn s" onclick="semStart('offen')">Offene Frage</button></div>
   <div class="row" style="margin-top:12px"><button class="btn s l" onclick="try{document.documentElement.requestFullscreen()}catch(e){}">Vollbild</button><button class="btn s l" onclick="if(confirm('Seminar beenden? Alle Verbindungen werden getrennt.')){netClose();SEM=null;go('home')}">Seminar beenden</button></div></div>`;
  const join=`<div class="joinbox"><div class="qr">${qrSVG(link)}</div><div><div class="lbl">Mitmachen</div><div class="proj-code">${SEM.code}</div><p class="small mut">QR-Code scannen oder auf der Startseite „Seminarmodus“, „Ich nehme teil“ wählen.</p><p class="proj-s">${SEM.n} ${SEM.n===1?"Gerät":"Geräte"} verbunden</p></div></div>`;
  let stage=`<div class="proj"><h2>Willkommen</h2><p class="proj-s">Sobald alle verbunden sind, startet die erste Aufgabe.</p></div>`;
  if(a){stage=`<div class="proj"><div class="lbl">${{kk:"Kamera oder Kopf",szene:"Fremde Paare",musterich:"Selbstblick",skala:"Einschätzung",offen:"Offene Frage"}[a.kind]}</div>${a.card&&a.kind==="kk"?`<p class="proj-q">„${esc(a.card.satz)}“</p>`:""}${a.card&&a.kind==="szene"?`<h3 style="font-size:26px">${esc(a.card.name)}</h3><p class="proj-t">${esc(a.card.szene)}</p>`:""}<p class="proj-h">${esc(a.q)}</p>${semResults()}${!SEM.open&&a.solution?`<div class="hint" style="max-width:none;font-size:18px">${esc(a.solution)}</div>`:""}<div class="row noprint" style="margin-top:14px">${SEM.open?`<button class="btn c" onclick="semClose()">${a.solution?"Abstimmung schließen und auflösen":"Abstimmung schließen"}</button>`:`<span class="badge">Abstimmung geschlossen</span>`}</div></div>`}
  app().innerHTML=`<div class="lead">${join}${stage}${ctrl}</div>`;
}
// Teilnahme
function semJoin(code){code=String(code||"").trim().toUpperCase();if(code.length<4)return;SEM={role:"part",code,act:null,mine:null};app().innerHTML=`<div class="box" style="max-width:480px;margin:0 auto;text-align:center"><h2>Verbinde …</h2></div>`;
  netJoin("bu2s-",code,{open:()=>renderPart(),msg:d=>{if(d&&d.t==="act"){const keep=SEM.act&&SEM.act.id===d.act.id;SEM.act=d.act;if(SEM.act.card)SEM.act.card=cleanCard(SEM.act.card);if(!keep)SEM.mine=null;renderPart()}},
   err:e=>{app().innerHTML=`<div class="box" style="max-width:480px;margin:0 auto"><h2>Hat nicht geklappt</h2><p style="margin:8px 0">${esc(errText(e))}</p><button class="btn" onclick="SEM={role:'code'};renderSemCode()">Noch einmal</button></div>`}})}
function semVote(v){if(!SEM.act||!SEM.act.open)return;SEM.mine=v;send({t:"vote",id:SEM.act.id,val:v});renderPart()}
function renderPart(){
  const a=SEM.act;let h=`<div class="box" style="text-align:center"><div class="lbl">Verbunden mit Seminar ${esc(SEM.code)}</div><h2>Gleich geht es los</h2><p class="mut" style="margin-top:6px">Schaut nach vorn. Hier erscheint gleich die erste Aufgabe.</p></div>`;
  if(a){let inp="";
    if(!a.open)inp=`<div class="box" style="text-align:center"><p><b>Abstimmung geschlossen.</b> Schaut auf die Leinwand.</p></div>`;
    else if(a.kind==="skala")inp=`<div class="row" style="justify-content:center">${[0,1,2,3,4,5,6].map(n=>`<button class="tab ${SEM.mine===n?"on":""}" style="font-size:20px;padding:12px 16px" onclick="semVote(${n})">${n}</button>`).join("")}</div><p class="small mut" style="text-align:center;margin-top:6px">0 gar nicht, 6 sehr</p>`;
    else if(a.kind==="offen")inp=`<textarea id="pv" maxlength="200" placeholder="Deine Antwort, anonym"></textarea><div class="acts" style="margin-top:10px"><button class="btn c" onclick="const v=$('#pv').value.trim();if(v)semVote(v)">${SEM.mine?"Neue Antwort senden":"Senden"}</button></div>`;
    else inp=`<div class="grid2">${a.options.map((o,i)=>`<button class="pickc ${SEM.mine===i?"sel":""}" onclick="semVote(${i})">${esc(o)}</button>`).join("")}</div>`;
    h=`${a.card&&a.kind==="kk"?`<p style="font-family:Fraunces;font-style:italic;font-size:22px;text-align:center;margin-bottom:10px">„${esc(a.card.satz)}“</p>`:""}${a.card&&a.kind==="szene"?`<div class="box" style="margin-bottom:10px"><b>${esc(a.card.name)}</b><p class="small" style="margin-top:4px">${esc(a.card.szene)}</p></div>`:""}<h3 style="text-align:center;margin-bottom:12px">${esc(a.q)}</h3>${inp}${SEM.mine!=null&&a.open?`<p class="small mut" style="text-align:center;margin-top:10px">Danke. Du kannst deine Antwort noch ändern.</p>`:""}`}
  app().innerHTML=`<div style="max-width:520px;margin:0 auto">${h}<div class="row" style="justify-content:center;margin-top:20px"><button class="btn s l" onclick="netClose();SEM=null;go('home')">Verlassen</button></div></div>`;
}

// ================= FRAGE DES TAGES =================
const today=()=>{const d=new Date();return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0")};
const b64u={enc:b=>btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g,"-").replace(/\//g,"_").replace(/=+$/,""),dec:s=>Uint8Array.from(atob(s.replace(/-/g,"+").replace(/_/g,"/")),c=>c.charCodeAt(0))};
async function pairKey(code){const h=await crypto.subtle.digest("SHA-256",new TextEncoder().encode("bu2-tag|"+code));return crypto.subtle.importKey("raw",h,"AES-GCM",false,["encrypt","decrypt"])}
async function encTag(obj){const k=await pairKey(S.pair.code),iv=crypto.getRandomValues(new Uint8Array(12));const ct=await crypto.subtle.encrypt({name:"AES-GCM",iv},k,new TextEncoder().encode(JSON.stringify(obj)));const out=new Uint8Array(12+ct.byteLength);out.set(iv);out.set(new Uint8Array(ct),12);return b64u.enc(out)}
async function decTag(s){const b=b64u.dec(s),k=await pairKey(S.pair.code);const pt=await crypto.subtle.decrypt({name:"AES-GCM",iv:b.slice(0,12)},k,b.slice(12));return JSON.parse(new TextDecoder().decode(pt))}
function dayQ(d){let h=0;const s=(S.pair?S.pair.code:"")+"|"+d;for(const ch of s)h=(h*31+ch.charCodeAt(0))>>>0;return D.tagesfragen[h%D.tagesfragen.length]}
function fmtDay(d){const[y,m,t]=d.split("-");return t+"."+m+"."}
VIEWS.tag=()=>{setTitle("Frage des Tages");renderTag()};
function renderTag(){
  if(!S.pair){app().innerHTML=`<div class="box" style="max-width:620px;margin:0 auto"><h2 style="margin-bottom:8px">Frage des Tages</h2><p>Jeden Tag gibt es eine Frage für euch beide. Jeder antwortet für sich, wann es passt, und schickt die Antwort als Link per WhatsApp oder Signal. Aufgedeckt wird erst, wenn beide geantwortet haben. Kleine Einladungen zur Nähe, über den ganzen Tag verteilt.</p><p class="small mut" style="margin:10px 0 14px">Dafür verbindet ihr eure Handys einmal mit einem gemeinsamen Paarcode. Die Antworten werden mit diesem Code verschlüsselt. Wer den Link ohne Code sieht, kann ihn nicht lesen. Es gibt keinen Server, alles bleibt auf euren Geräten.</p><div class="lbl">Dein Name</div><input id="tmy" value="${esc(myName())}"><div class="row" style="margin-top:14px"><button class="btn c" onclick="S.myName=$('#tmy').value.trim().slice(0,30);pairCreate()">Paarcode erstellen</button></div><p class="small mut" style="margin-top:10px">Hat dein Gegenüber schon einen Code geschickt? Dann öffne einfach den Link.</p></div>`;return}
  const d=today(),q=dayQ(d),day=(S.pair.days||{})[d]||{};const pn=esc(S.pair.partner||"dein Gegenüber");
  let main="";
  if(day.mine==null)main=`<textarea id="tans" placeholder="Deine Antwort"></textarea><div class="acts" style="margin-top:10px"><button class="btn c" onclick="tagAnswer()">Antworten und teilen</button></div>${day.theirs!=null?`<p class="small" style="text-align:center;margin-top:10px">Die Antwort von ${pn} ist schon da. Sie wird aufgedeckt, sobald du geantwortet hast.</p>`:""}`;
  else if(day.theirs==null)main=`<div class="box"><div class="lbl">Deine Antwort</div><p>${esc(day.mine)}</p></div><p class="small mut" style="text-align:center;margin-top:10px">Warte auf ${pn}. Sobald du den Antwort-Link öffnest, wird aufgedeckt.</p><div class="acts" style="margin-top:8px"><button class="btn s l" onclick="tagShare()">Meine Antwort noch einmal teilen</button></div>`;
  else main=`<div class="vote"><div class="box"><div class="lbl">${esc(myName()||"Du")}</div><p>${esc(day.mine)}</p></div><div class="box"><div class="lbl">${pn}</div><p>${esc(day.theirs)}</p></div></div><div class="hint">Schreibt euch eine echte Nachfrage oder sprecht heute Abend darüber. „Erzähl mir mehr“ reicht.</div>`;
  const hist=Object.entries(S.pair.days||{}).filter(([k,v])=>k!==d&&v.mine!=null&&v.theirs!=null).sort((a,b)=>b[0].localeCompare(a[0])).slice(0,14);
  const both=Object.values(S.pair.days||{}).filter(v=>v.mine!=null&&v.theirs!=null).length;
  app().innerHTML=`<div style="max-width:640px;margin:0 auto"><div class="box" style="text-align:center;margin-bottom:14px"><div class="lbl">${fmtDay(d)} · Frage des Tages</div><p style="font-family:Fraunces;font-size:26px;line-height:1.3">${esc(q)}</p></div>${main}
  <p class="small mut" style="text-align:center;margin-top:16px">${both?`Ihr habt schon ${both} ${both===1?"Frage":"Fragen"} gemeinsam beantwortet.`:""}</p>
  ${hist.length?`<h3 style="margin:20px 0 8px">Frühere Tage</h3>${hist.map(([k,v])=>`<div class="box" style="margin-bottom:8px"><div class="lbl">${fmtDay(k)} · ${esc(dayQ(k))}</div><p class="small"><b>${esc(myName()||"Du")}:</b> ${esc(v.mine)}</p><p class="small"><b>${pn}:</b> ${esc(v.theirs)}</p></div>`).join("")}`:""}
  <details style="margin-top:20px"><summary class="small" style="cursor:pointer">Einstellungen</summary><div class="row" style="margin-top:10px"><button class="btn s l" onclick="tagReminder()">Tägliche Erinnerung in den Kalender</button><button class="btn s l" onclick="pairShare()">Paarcode noch einmal teilen</button><button class="btn s l" onclick="if(confirm('Paarcode und alle Antworten auf diesem Gerät löschen?')){S.pair=null;save();renderTag()}">Paarcode löschen</button></div></details></div>`;
}
function pairCreate(){S.pair={code:newCode(16),partner:"",days:{}};save();pairShare(true)}
function pairShare(first){const link=baseURL()+"#pair="+S.pair.code+"."+encodeURIComponent(myName());modal(`<h2>${first?"Paarcode erstellt":"Paarcode teilen"}</h2><p>Schick diesen Link deinem Gegenüber oder lass den QR-Code scannen. Wer ihn öffnet, ist mit dir verbunden.</p><div style="max-width:220px;margin:14px auto">${qrSVG(link)}</div><div class="row" style="justify-content:center"><button class="btn c" onclick="shareText('Lass uns die Frage des Tages spielen: '+'${link.replace(/'/g,"")}')">Link teilen</button><button class="btn l" onclick="closeModal();renderTag()">Fertig</button></div><p class="small mut" style="margin-top:10px">Behandelt den Link wie einen Schlüssel. Wer ihn hat, kann eure Antwort-Links lesen.</p>`)}
async function tagAnswer(){const v=$("#tans").value.trim();if(!v)return;const d=today();S.pair.days=S.pair.days||{};S.pair.days[d]=Object.assign(S.pair.days[d]||{},{mine:v.slice(0,500)});save();renderTag();tagShare()}
async function tagShare(){const d=today(),day=S.pair.days[d];const p=await encTag({v:1,d,n:myName(),a:day.mine});await shareText("Meine Antwort auf die Frage des Tages. Öffnen zum Aufdecken: "+baseURL()+"#tag="+p);stat("tag")}
async function tagReceive(p){
  if(!S.pair){modal(`<h2>Noch kein Paarcode</h2><p>Dieser Link ist eine Antwort auf die Frage des Tages. Öffne zuerst den Paarcode-Link deines Gegenübers.</p><div class="row" style="margin-top:12px"><button class="btn" onclick="closeModal();go('tag')">Okay</button></div>`);return}
  try{const o=await decTag(p);if(!o||!o.d)throw 0;S.pair.days=S.pair.days||{};S.pair.days[o.d]=Object.assign(S.pair.days[o.d]||{},{theirs:String(o.a||"").slice(0,500)});if(o.n)S.pair.partner=String(o.n).slice(0,30);save();history.replaceState(null,"",baseURL()+"#tag");go("tag")}
  catch(e){modal(`<h2>Das hat nicht geklappt</h2><p>Dieser Link gehört zu einem anderen Paarcode oder ist unvollständig.</p><div class="row" style="margin-top:12px"><button class="btn" onclick="closeModal();go('tag')">Okay</button></div>`)}
}
function pairReceive(v){const [code,name]=v.split(".");if(!code||code.length<10)return go("tag");
  if(S.pair&&S.pair.code!==code&&!confirm("Auf diesem Gerät gibt es schon einen anderen Paarcode. Ersetzen?"))return go("tag");
  if(!S.pair||S.pair.code!==code)S.pair={code,partner:decodeURIComponent(name||""),days:{}};save();history.replaceState(null,"",baseURL()+"#tag");
  modal(`<h2>Verbunden</h2><p>Du bist jetzt mit ${esc(S.pair.partner||"deinem Gegenüber")} für die Frage des Tages verbunden.</p><div class="lbl" style="margin-top:12px">Dein Name</div><input id="tmy2" value="${esc(myName())}"><div class="row" style="margin-top:12px"><button class="btn c" onclick="S.myName=$('#tmy2').value.trim().slice(0,30);save();closeModal();go('tag')">Zur heutigen Frage</button></div>`)}
function tagReminder(){const t=prompt("Um wie viel Uhr möchtet ihr erinnert werden? (zum Beispiel 20:30)","20:30");if(!t)return;const m=t.match(/(\d{1,2})[:.](\d{2})/);if(!m)return;const d=today().replace(/-/g,""),hh=m[1].padStart(2,"0"),mm=m[2];
  const ics=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//BeziehungsUpdate//Frage des Tages//DE","BEGIN:VEVENT","UID:bu2-tag-"+Date.now()+"@beziehungsupdate","DTSTAMP:"+d+"T000000","DTSTART:"+d+"T"+hh+mm+"00","DURATION:PT10M","RRULE:FREQ=DAILY","SUMMARY:Frage des Tages","DESCRIPTION:"+baseURL()+"#tag","BEGIN:VALARM","ACTION:DISPLAY","DESCRIPTION:Frage des Tages","TRIGGER:PT0M","END:VALARM","END:VEVENT","END:VCALENDAR"].join("\r\n");
  const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([ics],{type:"text/calendar"}));a.download="frage-des-tages.ics";document.body.appendChild(a);a.click();a.remove()}
