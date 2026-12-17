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
