# Fábrica de reels diarios Zittano — 3 por día
Aprobado por Belu 17/12/2026. Piezas de código: 1080x1920 30fps, cairocffi + ffmpeg (libx264 crf19, vignette+noise).
- scripts/cine.py y cool.py: helpers (ease, glow, caption, punch, shake, flag_wipe, echo_text, sticker, Confetti, word_pop). GOLD/CREMA, SERIF=Gelasio.
- apellido3.py: molde "El apellido del día" (editar APE, origen, pueblo, coords del mapa, fechas de ola). arbol.py: molde "¿Calificás?".
- Energía obligatoria: flag_wipe de apertura desde el frame 1, flashes blancos en los golpes, shimmer sobre el apellido, confetti + logo real (assets/logo_dark.png, 520px, y~1210) al cierre. SIEMPRE música.
- SIGLA: assets/sigla_full.m4a (Balada Gitana, ya masterizada). Cortar a la duración del video: atrim, afade in 0.25, afade out ~1.3s al final, -c:v copy.
- Deploy: copiar mp4 a reels/ de este repo, push, URL https://www.zittano.com.ar/reels/<nombre>.mp4
- Metricool blogId 7429217, IG+FB: instagramData {type:REEL, isAiGenerated:true}, facebookData {type:REEL, title}, publicationDate timezone America/Argentina/Buenos_Aires. Horarios: 12:30 apellido, 15:30 útil, 18:00 tercero.
- Captions: skill voz-zittano. Apellido lleva firstCommentText pidiendo apellidos.
- Regla de oro: NADA se programa sin el DALE de Belu (mostrar videos + captions antes).

## REGLA DE DAMERO (Belu, 17/12/2026 — sagrada)
El grid de IG alterna SIEMPRE placa/carrusel y video, nunca dos iguales pegados. Un reel lleva showReelOnFeed:true SOLO si entre él y el último video del grid hay una placa/carrusel; los demás van showReelOnFeed:false (salen igual en la pestaña Reels). Si hay placas aprobadas en el Mother, intercalar horarios: placa → reel → placa → reel.

## ACTRIZ ZITTANO (consistencia de personaje — Belu 17/12/2026)
La protagonista de los reels cine es SIEMPRE la misma: assets/actriz_zittano.png (referencia). En Higgsfield, subir esa imagen como "Referencia" antes de generar cada escena con personas, y arrancar el prompt con "The same woman from the reference image, identical face and long brown hair". Verificar caras en los fotogramas antes de montar.
## GENERACIONES GRATIS (truco)
El regalito 🎁 de la barra superior de Higgsfield tiene ofertas con generaciones GRATIS por modelo (ej. Happy Wan 3, Taiju 2, Nano Banana 10): reclamarlas ANTES de gastar créditos y activar el toggle "Usar generación gratuita". El primer upscale a 1080p del día es gratis; cada 6 borradores (480p, 15 cr) regalan otro, hasta 5/día.
## DESCARGA DE CLIPS (Chrome bloquea descargas múltiples)
Los clips viven en https://d8j0ntlcm91z4.cloudfront.net/user_.../hf_*.mp4 (URL pública, sacarla de los <video> de "Mis generaciones"). Navegar el tab a la URL del clip e inyectar un botón que haga fetch+blob+a.download, y clickearlo con un click real: una descarga por navegación. Después device_stage_files desde Downloads.

## MUSICA DE LOS REELS CINE (Belu, 17/12/2026)
Belu rechazó la música de biblioteca (Balada Gitana y O sole mio: "malas"). Para los reels CINE la canción la elige ella del catálogo de Instagram. Metricool NO puede: audioConfiguration devuelve "only supported on Instagram Business accounts connected to a Facebook Page" (restricción de Meta, probado 2 veces). Por eso el reel cine se entrega SIN música (solo ambiente suave, loudnorm I=-20) y Belu lo publica desde la app de IG eligiendo el audio, con "Compartir en Facebook" activado. En Metricool queda cargado como BORRADOR con el caption listo. Las piezas de código (apellido del día, útiles) siguen con la sigla embebida.

## PLACAS Y CARRUSELES DEL GRID: SIEMPRE LÍNEA AZUL (Belu, 18/12/2026 — "que no vuelva a pasar")
El 18/12 salió "Tu mesa navideña habla italiano" en fondo crema y rompió el grid. Regla fija:
- Todo carrusel o placa del feed de @zittano sale en la LÍNEA AZUL, igual a "Tu apellido te delata" y "Tu título, válido en España": fondo azul noche #1A1F3A, etiqueta bordó #8B1A1A, título Playfair blanca en mayúsculas, palabra final en Playfair Bold inclinada dorada #C9A84C, bajada Rubik clara, logo blanco, "Deslizá →" dorado; última placa con botón verde WhatsApp #0a8f4a.
- NUNCA fondo crema ni blanco en el grid. La paleta crema de la web (#fdf8ef) es para la web, Brevo y el brochure, no para el feed.
- Se arma SOLO con el molde: `python3 fabrica/scripts/placa_azul.py fabrica/carruseles/<nombre>.json placas/` (JSON de ejemplo: carruseles/navidad-azul.json). URL: https://www.zittano.com.ar/placas/<nombre>-N.png
- Antes de mostrarle nada a Belu, mirar la tira entera al lado de una placa ya publicada: mismo fondo, misma etiqueta, mismo dorado. Sin "¿" (el molde corta si aparece). Textos que no se pisen con el botón ni con el logo.

## RUTA DE PUBLICACIÓN — CAMBIO DEL 18/12/2026 (leer antes de programar nada)
Metricool llegó al tope de su plan y rebota las publicaciones con el error exacto "You have reached your Metricool account limit".
El 18/12 rebotó el carrusel de Navidad (10:00) y la historia de las 9:30. Belu decidió NO pagar otro plan.

**Instagram (reels y carruseles): se programa DESDE INSTAGRAM WEB.** Gratis y sin tope.
Pasos con Claude in Chrome (Browser 1, deviceId 83afbe05-bf09-4336-916c-ead0be9dbf66):
1. Pestaña nueva en https://www.instagram.com/ -> barra lateral "Crear" -> "Publicacion".
   OJO: el item de abajo del menu es "Video en directo". Nunca tocarlo. Si se abre, cerrar con la X.
2. El input de archivos esta oculto y se crea al abrir el modal: buscarlo con find ("file input") y subir con
   mcp__claude-in-chrome__file_upload (origin https://www.instagram.com). Los archivos tienen que estar bajo /home/claude.
3. Icono de recorte (abajo a la izquierda del preview) -> "Original". Si no, Instagram recorta a 1:1 y se come el logo.
4. "Siguiente" (filtros) -> "Siguiente" (caption).
5. Clic en el campo de descripcion y escribir con computer type. Es un DIV contenteditable: form_input NO funciona.
   Despues clic en el nombre de la cuenta para cerrar el desplegable de hashtags.
6. Scroll hacia abajo en el panel derecho -> activar "Programar contenido" -> elegir la fecha en el calendario.
7. La hora son dos inputs separados con aria-label "Hours" y "Minutes". Los clics NO los enfocan: enfocarlos con javascript
   (g=l=>[...document.querySelectorAll('input')].find(i=>i.getAttribute('aria-label')===l); g('Hours').focus())
   y escribir con computer type. Verificar en pantalla que quedo la hora correcta antes de confirmar.
8. Boton "Programar" arriba a la derecha. Esperar hasta "Se ha programado tu publicacion" (tarda 15-25 s).
Limites de esta via: no hay primer comentario programado y no publica en Facebook. Avisarle a Belu cuando aplique.

**TikTok, YouTube y Pinterest:** siguen por Metricool (blogId 7429217). Si devuelve el error del tope, subirlos a mano y avisar.

**Nunca duplicar:** si una pieza se programa desde Instagram web, poner la copia de Metricool en draft:true con
updateScheduledPost (mantener todo el contenido original y solo cambiar draft/autoPublish), para que no salga dos veces.

## UN SOLO TABLERO (Belu, 18/12/2026)
Belu trabaja en dos chats: esta fabrica diaria y "Resumen de contenido de Motherhood". Pidio que no se pisen.
El unico lugar donde se juntan es el Motherboard: Supabase gcbmsbkkzodmszrqtdfb, tabla public.motherboard, fila id='actual'
(lo lee el artifact del tablero y el boton "Mother" del Sistema Zittano). Todo lo que se decida en cualquiera de los dos chats
se escribe ahi antes de cerrar. Antes de programar algo, leer esa fila para no chocar con lo que hizo el otro chat.
