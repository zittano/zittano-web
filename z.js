/* Zittano · medición y formulario "Dejanos tus datos". Una sola fuente para toda la web. */
(function(){
  var PIXEL='3195810617279448', SUPA='https://gcbmsbkkzodmszrqtdfb.supabase.co/rest/v1/rpc/web_lead', KEY='sb_publishable_8DaoozfaLFtaYjwa220GpQ_jAhj_BkB', WA='5491173674060';

  /* Píxel de Meta: visita, toque en WhatsApp y formulario enviado. No se le mandan datos personales. */
  if(!window.fbq){
    !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
    fbq('set','autoConfig',false,PIXEL); fbq('init',PIXEL); fbq('track','PageView');
  }
  function px(ev){ try{ fbq('track',ev); }catch(e){} }
  document.addEventListener('click',function(e){ var a=e.target.closest&&e.target.closest('a[href*="wa.me/"]'); if(a) px('Contact'); });

  /* De dónde vino: se guarda la primera llegada de la visita */
  function origen(){
    var o=null; try{ o=JSON.parse(sessionStorage.getItem('z_origen')||'null'); }catch(e){}
    if(o) return o;
    var q=new URLSearchParams(location.search), s=q.get('utm_source')||'', m=(q.get('utm_medium')||'').toLowerCase(), r='';
    try{ r=document.referrer?new URL(document.referrer).hostname.replace(/^(www|l|lm|m)\./,''):''; }catch(e){}
    if(/zittano\.com\.ar$/.test(r)) r='';
    o={t:s?(s+(q.get('utm_campaign')?' / '+q.get('utm_campaign'):'')):(r||'directo'), p:!!q.get('gclid')||/^(paid|cpc|ads|pauta)/.test(m)};
    try{ sessionStorage.setItem('z_origen',JSON.stringify(o)); }catch(e){}
    return o;
  }
  var ORI=origen(), box=document.querySelector('[data-zform]');
  if(!box) return;

  var css='.zq{background:#fff;border:1px solid #ece4d6;border-radius:24px;padding:32px;max-width:640px;margin:0 auto;text-align:left;font-family:"DM Sans",system-ui,sans-serif;color:#3b4457}'
  +'.zq h2{font-family:Fraunces,Georgia,serif;font-weight:500;color:#16213a;font-size:clamp(1.6rem,4vw,2.1rem);line-height:1.15;margin:0 0 8px}.zq h2 em{font-style:italic;font-weight:400;color:#0a8f4a}'
  +'.zq p{margin:0 0 20px;color:#6b7385}.zq label{display:block;font-weight:600;color:#16213a;font-size:.95rem;margin:0 0 6px}'
  +'.zq input,.zq select{width:100%;box-sizing:border-box;font:inherit;font-size:16px;padding:13px 14px;border:1.5px solid #ece4d6;border-radius:12px;background:#fdf8ef;color:#16213a;min-height:50px}'
  +'.zq input:focus,.zq select:focus{outline:2px solid #0a8f4a;outline-offset:1px}.zq .g{display:grid;grid-template-columns:1fr 1fr;gap:16px}.zq .hp{position:absolute;left:-9999px}'
  +'.zq button,.zq .w{display:flex;align-items:center;justify-content:center;width:100%;box-sizing:border-box;margin-top:20px;border:0;border-radius:999px;background:#0a8f4a;color:#fff;font:600 1.05rem "DM Sans",sans-serif;padding:16px;cursor:pointer;text-decoration:none}.zq button:hover,.zq .w:hover{background:#077a3e}.zq button:disabled{opacity:.6}'
  +'.zq small{display:block;margin-top:12px;color:#6b7385;font-size:.82rem;line-height:1.5}.zq .er{color:#c8262b;font-weight:600;margin:12px 0 0}.zq .ok:focus{outline:none}.zq [hidden]{display:none!important}@media(max-width:560px){.zq{padding:24px 18px}.zq .g{grid-template-columns:1fr}}';
  var st=document.createElement('style'); st.textContent=css; document.head.appendChild(st);
  box.innerHTML='<div class="zq" id="dejanos-tus-datos"><form novalidate><h2>Dejanos tus datos y <em>te escribimos.</em></h2><p>Nos contás lo básico y el equipo te escribe por WhatsApp.</p>'
  +'<div class="g"><div><label for="zq-n">Tu nombre</label><input id="zq-n" autocomplete="name" maxlength="120"></div><div><label for="zq-t">Tu WhatsApp</label><input id="zq-t" type="tel" inputmode="tel" autocomplete="tel" maxlength="25" placeholder="11 1234 5678"></div>'
  +'<div><label for="zq-q">Qué necesitás</label><select id="zq-q"><option value="">Elegí una opción</option><option value="ciudadania">Hacer mi ciudadanía italiana</option><option value="ciudadano">Ya soy italiano: pasaporte, AIRE o CIE</option><option value="actas">Buscar un acta en Italia</option><option value="espana">Homologar mi título en España</option><option value="otro">Otro trámite</option></select></div>'
  +'<div id="zq-fb" hidden><label for="zq-f">Quién es el italiano de tu familia</label><select id="zq-f"><option value="">Elegí una opción</option><option value="padres">Mi papá o mi mamá</option><option value="abuelos">Mi abuelo o mi abuela</option><option value="otro">Otro familiar</option><option value="ns">No estoy seguro</option></select></div></div>'
  +'<div class="hp" aria-hidden="true"><label for="zq-w">No completar</label><input id="zq-w" tabindex="-1" autocomplete="off"></div>'
  +'<div class="er" role="alert" hidden></div><button type="submit">Quiero que me escriban</button><small>Respondemos de lunes a viernes. Usamos tus datos solo para responder tu consulta. Esta web mide sus visitas con Meta y Google.</small></form>'
  +'<div class="ok" hidden tabindex="-1"><h2>Listo, <em class="nm"></em></h2><p>Ya tenemos tus datos. Te escribimos por WhatsApp, de lunes a viernes.</p><a class="w" target="_blank" rel="noopener">Prefiero escribir ahora</a></div></div>';
  var $=function(s){return box.querySelector(s)}, f=$('form'), er=$('.er'), b=$('button');
  $('#zq-q').onchange=function(){ $('#zq-fb').hidden=this.value!=='ciudadania'; };
  function mal(m,s){ er.textContent=m; er.hidden=false; if(s) $(s).focus(); }
  /* Argentina: deja 10 dígitos (sin 0, 15, 54 ni 9). Otros países, con + adelante. */
  function tel(v){ var ext=/^\s*(\+|00)/.test(v), d=v.replace(/\D/g,'').replace(/^00/,'');
    if(ext&&!/^54/.test(d)) return d.length>=10&&d.length<=15?d:'';
    if(d.length>10) d=d.replace(/^54/,'').replace(/^9(?=\d{10})/,''); d=d.replace(/^0/,'');
    if(d.length===12) for(var k=2;k<5;k++) if(d.substr(k,2)==='15'){ d=d.slice(0,k)+d.slice(k+2); break; }
    return /^(11|[23]\d)\d{8}$/.test(d)?d:''; }
  f.onsubmit=function(e){ e.preventDefault(); er.hidden=true;
    var n=$('#zq-n').value.trim(), t=tel($('#zq-t').value), q=$('#zq-q').value, i=$('#zq-f').value;
    if(n.length<2) return mal('Contanos tu nombre.','#zq-n');
    if(!t) return mal('Revisá tu WhatsApp: va con código de área, por ejemplo 11 1234 5678.','#zq-t');
    if(!q) return mal('Elegí qué necesitás.','#zq-q');
    if(q==='ciudadania'&&!i) return mal('Elegí quién es el italiano de tu familia.','#zq-f');
    b.disabled=true; b.textContent='Enviando…';
    fetch(SUPA,{method:'POST',headers:{apikey:KEY,'Content-Type':'application/json'},body:JSON.stringify({p_nombre:n,p_telefono:t,p_necesita:q,p_italiano:q==='ciudadania'?i:null,p_origen:ORI.t,p_pagina:location.pathname,p_pago:ORI.p,p_hp:$('#zq-w').value})})
    .then(function(r){ if(!r.ok) throw 0; px('Lead'); if(window.gtag) gtag('event','formulario_enviado',{pagina:location.pathname}); f.hidden=true; $('.nm').textContent=n.split(/\s+/)[0]+'.'; $('.ok .w').href='https://wa.me/'+WA+'?text='+encodeURIComponent('Hola Zittano! Soy '+n+', acabo de dejar mis datos en la página'); $('.ok').hidden=false; $('.ok').focus(); })
    .catch(function(){ b.disabled=false; b.textContent='Quiero que me escriban'; mal('No se pudo enviar. Probá de nuevo o escribinos por WhatsApp al 11 7367-4060.'); });
  };
})();
