/* Medición de Zittano (Google Analytics 4). No envía nombres, respuestas ni el texto de los mensajes. */
(function(){
  var ID = 'G-CCZLTJRWPX';
  if(!/^G-[A-Z0-9]{6,}$/.test(ID)) return;
  if(!/(^|\.)zittano\.com\.ar$/.test(location.hostname)) return;
  window.dataLayer = window.dataLayer || [];
  function gtag(){ dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag('js', new Date());
  gtag('config', ID, {allow_google_signals:false, allow_ad_personalization_signals:false});
  var s = document.createElement('script');
  s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID;
  document.head.appendChild(s);
  document.addEventListener('click', function(e){
    var a = e.target && e.target.closest && e.target.closest('a[href]');
    if(!a) return;
    var m = a.href.match(/^https:\/\/(?:wa\.me|api\.whatsapp\.com)\/(\d*)/);
    if(!m) return;
    // sin número = "compartir con un amigo"; con número = consulta a Zittano
    gtag('event', m[1] ? 'whatsapp_clic' : 'compartir_whatsapp', {pagina: location.pathname, transport_type:'beacon'});
  }, true);
  // buscador de la portada: abre WhatsApp desde un formulario
  document.addEventListener('submit', function(e){
    if(e.target && e.target.id==='finder') gtag('event','whatsapp_clic',{pagina: location.pathname, transport_type:'beacon'});
  }, true);
})();
