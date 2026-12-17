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
