"""Extra interface languages (ru, fr, es, fa, hi, zh, uk, tr).

Anything not translated here falls back to English automatically (see extend()).
"""
LANGS = {'es': '🇪🇸 Español',
 'fa': '🇮🇷 فارسی',
 'fr': '🇫🇷 Français',
 'hi': '🇮🇳 हिन्दी',
 'ru': '🇷🇺 Русский',
 'tr': '🇹🇷 Türkçe',
 'uk': '🇺🇦 Українська',
 'zh': '🇨🇳 中文'}

DATA = {'es': {'main': {'btn_add': 'Añadir el bot al chat',
                 'btn_order': 'Publicidad y promoción',
                 'btn_price': 'Precios y tarifas',
                 'btn_payment': 'Método de pago',
                 'btn_status': 'Mi estado y estadísticas',
                 'btn_lang': 'Language | ቋንቋ',
                 'btn_support': 'Soporte y ayuda',
                 'btn_back': 'Volver al menú',
                 'done_msg': '✅ <b>¡Listo! Tu idioma está configurado.</b>',
                 'loading': '<tg-emoji emoji-id="5305254783542667121">⏳</tg-emoji> <b>Cargando, espera por '
                            'favor...</b>',
                 'video_converted': '<tg-emoji emoji-id="5305534793935527938">🎵</tg-emoji> <b>Audio '
                                    'extraído</b>\n'
                                    '\n'
                                    '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Convertido '
                                    'con</b> @{bot_username} & @mame_posts',
                 'video_downloaded': '🚀 <b>Descargado con</b> @{bot_username} & @mame_posts\n'
                                     '\n'
                                     '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> '
                                     '<b>¡Disfrútalo!</b>',
                 'size_limit': '⚠️ <b>¡El archivo supera los 50 MB! Se excedió el límite de Telegram.</b>',
                 'fail_download': '💔 <b>¡No se pudo descargar el archivo! Comprueba que el enlace sea '
                                  'público.</b>',
                 'photo_download': '📸 <b>Foto descargada</b>\n'
                                   '\n'
                                   '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Descargado '
                                   'con</b> @{bot_username}',
                 'welcome': '<b>Servicios del bot:</b> <tg-emoji '
                            'emoji-id="5305739801314501775">ℹ️</tg-emoji>\n'
                            '\n'
                            '<tg-emoji emoji-id="5260726538302660868">✅</tg-emoji> <b>Descarga vídeos de '
                            'todas las redes sociales sin marca de agua,</b>\n'
                            '<tg-emoji emoji-id="5260726538302660868">✅</tg-emoji> <b>Convierte vídeo en '
                            'audio,</b>\n'
                            '<tg-emoji emoji-id="5321004106494526877">🎤</tg-emoji> <b>Voz ⇄ MP3</b>\n'
                            '<tg-emoji emoji-id="5257974976094412956">🖼</tg-emoji> <b>Foto ➝ PDF</b>\n'
                            '<tg-emoji emoji-id="5884290437459480896">📸</tg-emoji> <b>Creador de códigos '
                            'QR</b>\n'
                            '<tg-emoji emoji-id="5305789043114549850">✍️</tg-emoji> <b>Texto decorado</b>\n'
                            '<tg-emoji emoji-id="5039789890133296083">💰</tg-emoji> <b>Concursos semanales y '
                            'premios,</b>\n'
                            '<tg-emoji emoji-id="5041975203853239332">🎁</tg-emoji> <b>Regalos diarios.</b>\n'
                            '\n'
                            '<b>Y muchos más servicios.</b> <tg-emoji '
                            'emoji-id="5199785165735367039">⚡️</tg-emoji>',
                 'price': '<tg-emoji emoji-id="5447458260200214425">💰</tg-emoji> <b>Tarifas de '
                          'publicidad</b>\n'
                          '\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 12 horas — <b>precio a '
                          'negociar, ETB</b>\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 24 horas — <b>500 ETB</b>\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 48 horas — <b>700 ETB</b>\n'
                          '\n'
                          'Elige tu plan y continúa con el método de pago <tg-emoji '
                          'emoji-id="5463249828450424568">🤝</tg-emoji>',
                 'order': '<tg-emoji emoji-id="5197304993920616826">📢</tg-emoji> <b>Anunciarse en el canal '
                          '@mame_posts</b>\n'
                          '\n'
                          '<tg-emoji emoji-id="5305634553140912174">👇</tg-emoji> Envía abajo tu publicación '
                          'promocional y consulta nuestras tarifas <tg-emoji '
                          'emoji-id="5305739801314501775">ℹ️</tg-emoji>',
                 'payment': '<tg-emoji emoji-id="5186349709169525403">💳</tg-emoji> <b>Método de pago</b>\n'
                            '\n'
                            '<tg-emoji emoji-id="5961054379350955385">🏦</tg-emoji> <b>Commercial Bank of '
                            'Ethiopia (CBE)</b>\n'
                            '<code>1000528274394</code>\n'
                            '\n'
                            'Mohammed Seid\n'
                            '\n'
                            '<tg-emoji emoji-id="5960632377339285724">📱</tg-emoji> <b>TELEBIRR</b>\n'
                            '<code>+251963266849</code>\n'
                            '\n'
                            '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>¡Envía la captura del '
                            'recibo después de pagar!</b>',
                 'support': '<tg-emoji emoji-id="5305545479814161889">💬</tg-emoji> <b>Soporte y ayuda</b>\n'
                            '\n'
                            '<tg-emoji emoji-id="5305655375142364109">📺</tg-emoji> <b>Para descargar '
                            'vídeo/foto:</b> envía enlaces de TikTok, Instagram, Facebook, Reddit, Twitch, '
                            'Vimeo, SoundCloud, Threads, etc.\n'
                            '\n'
                            '<tg-emoji emoji-id="5305289658677108341">📹</tg-emoji> <b>Vídeo a audio:</b> '
                            'envía cualquier vídeo para obtener un MP3.\n'
                            '\n'
                            '<tg-emoji emoji-id="5949327894567195412">👩\u200d💻</tg-emoji> Puedes escribir '
                            'aquí para contactar con el administrador.',
                 'msg_received': '✅ Mensaje recibido. El administrador responderá si es necesario.',
                 'joined_ok': '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Te has unido al '
                              'canal.</b>\n'
                              '\n'
                              'Envía tu enlace de nuevo.',
                 'tg_limit': '⚠️ <b>Los bots de Telegram no pueden descargar vídeos de más de 20 MB.</b>',
                 'limit_reached': '⛔ <b>Has usado el límite de hoy: {limit} descargas/conversiones.</b>\n'
                                  '\n'
                                  'Inténtalo mañana (se reinicia a medianoche, hora de Etiopía).',
                 'btn_invite': 'Invitar amigos',
                 'btn_myads': '📋 Mis anuncios',
                 'btn_services': 'Otros servicios',
                 'btn_gift': 'Regalo diario',
                 'btn_cancel': 'Cancelar',
                 'btn_pdf': 'Foto ➝ PDF',
                 'joined_pdf': '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Te has unido al '
                               'canal.</b>\n'
                               '\n'
                               '<b>Pulsa de nuevo Foto ➝ PDF, o «Crear PDF» si ya enviaste tus fotos.</b>',
                 'price_users': '👥 <b>{n}+ usuarios</b> ya usan este bot'},
        'force': ('<tg-emoji emoji-id="6034962180875490251">🔒</tg-emoji> <b>¡Debes unirte a los canales de '
                  'abajo para usar el bot!</b>\n'
                  '\n'
                  '1️⃣ <tg-emoji emoji-id="5267442591548320083">📢</tg-emoji> <b>Pulsa Unirme:</b>\n'
                  '2️⃣ <tg-emoji emoji-id="5305749202997911340">✅</tg-emoji> <b>Pulsa «Ya me uní» y vuelve a '
                  'enviar tu enlace.</b>',
                  'Unirme',
                  'Ya me uní'),
        'usage': ('Uso de hoy', 'quedan {n} días', '💎 ¿Más límites? /pro'),
        'faq': 'Centro de ayuda',
        'yt': '▶️ <b>Las descargas de YouTube son solo para miembros Pro.</b>\n'
              '\n'
              '💎 Pulsa abajo para hacerte Pro.',
        'long': '⏱ <b>Este vídeo dura más de {mins} minutos.</b> Prueba con uno más corto.',
        'unsup': '⚠️ <b>Lo sentimos, este enlace no es compatible.</b>\n'
                 '\n'
                 'El bot solo descarga vídeos de sitios compatibles como TikTok, Instagram, YouTube, '
                 'Facebook, Twitter (X) y Vimeo.\n'
                 '\n'
                 '❓ Para más ayuda, abre el Centro de ayuda.',
        'dlx': {'checking': '🔎 <b>Comprobando el enlace...</b>',
                'pick': '🎬 <b>{title}</b>\n'
                        '⏱ {dur}\n'
                        '\n'
                        '<b>Elige la calidad 👇</b>\n'
                        '<i>Si el archivo supera {cap}, la calidad se reduce automáticamente.</i>',
                'yt_pro': '▶️ <b>Las descargas de YouTube son solo para miembros Pro.</b>\n'
                          '\n'
                          '💎 Pro: calidad HD, vídeos largos y límites diarios más altos.',
                'yt_fail': '⚠️ <b>YouTube no está disponible ahora.</b>\n'
                           '\n'
                           'Inténtalo más tarde. (No se descontó nada de tu límite diario)',
                'live': '⚠️ <b>No se pueden descargar transmisiones en directo.</b>',
                'too_long': '⚠️ <b>Este vídeo dura más de {mins} minutos y no se puede descargar.</b>',
                'expired': '⏳ Caducado. Envía el enlace de nuevo.',
                'busy': '⏳ Ya se está procesando, espera.',
                'lock': '🔒 Las calidades superiores a {h}p son solo para miembros Pro.',
                'lock_msg': '💎 <b>La calidad HD es para miembros Pro.</b>',
                'lock_btn': '🔒 {h}p · Pro',
                'down': 'ℹ️ <b>El archivo supera {cap}, así que la calidad se bajó a {h}p.</b>',
                'too_big': '⚠️ <b>El archivo supera {cap} y no se puede enviar.</b>\n'
                           '\n'
                           'Elige una calidad menor o MP3.',
                'no_subs': 'ℹ️ No se encontraron subtítulos para este idioma.',
                'thumb_fail': '⚠️ No se pudo obtener la miniatura.',
                'mp3': '🎵 MP3',
                'thumb': '🖼 Miniatura',
                'cancel': '❌ Cancelar',
                'auto': 'auto'},
        'growth': {'invite': '{gift} <b>¡Invita amigos y gana premios!</b>\n'
                             '\n'
                             '<b>Invita a tus amigos con tu enlace. Los 3 primeros de la semana ganan:</b>\n'
                             '\n'
                             '{gold} <b>1.º — {p1}</b>\n'
                             '{silver} <b>2.º — {p2}</b>\n'
                             '{bronze} <b>3.º — {p3}</b>\n'
                             '<b>4.º y 5.º — 1 día de 💎 Pro de regalo</b>\n'
                             '\n'
                             '💎 <a href="https://t.me/Ads_poster1botChannel/15">Ventajas de Pro</a>\n'
                             '\n'
                             '{linkp} <b>Tu enlace:</b>\n'
                             '<code>{link}</code>\n'
                             '\n'
                             '{users} <b>Amigos invitados: {total} (esta semana: {week})</b>\n'
                             '\n'
                             '{trophy} <b>Top {top} de la semana</b>\n'
                             '\n'
                             '{board}\n'
                             '\n'
                             '{pin} <b>Tu puesto: {myrank}</b>\n'
                             '{hourglass} <b>El concurso termina el domingo a las 21:00 (quedan: {left})</b>',
                   'empty': '<b>Nadie ha invitado a nadie todavía — ¡sé el primero! 🚀</b>',
                   'rank': '#{r}',
                   'people': '{n} amigo(s)',
                   'left': '{d} d {h} h',
                   'card': 'tarjeta de {n} ETB',
                   'pro_gift': '+ {d} d 💎 Pro',
                   'share_btn': '📤 Compartir mi enlace',
                   'share_text': '🔥 ¡Descarga cualquier vídeo gratis! Prueba este bot:',
                   'joined': '🎉 <b>¡Un nuevo amigo se unió con tu enlace!</b>\n'
                             '<b>{who}</b>\n'
                             '\n'
                             '<b>👥 Total de invitados: {total}</b>',
                   'ann_title': '{trophy} <b>¡Ganadores de la semana!</b>',
                   'ann_new': '🚀 <b>¡Empieza una nueva semana! Invita amigos y gana.</b>',
                   'invite_btn': '🎁 Invitar amigos',
                   'myads_title': '📋 <b>Mis anuncios</b>',
                   'myads_none': '<b>Aún no tienes anuncios.</b>',
                   'again': '🔄 Pedir de nuevo',
                   'st': {'pending': '⏳ Esperando al administrador',
                          'scheduled': '🗓 Programado: {t}',
                          'posted': '🟢 Activo hasta {t}',
                          'expired': '✔️ Finalizado',
                          'removed': '✔️ Finalizado',
                          'rejected': '❌ Rechazado',
                          'cancelled': '❌ Cancelado'},
                   'hours': 'h'},
        'pro_support': '🆘 <b>Soporte de pagos</b>\n'
                       '\n'
                       'Si algo salió mal o no recibiste lo que pagaste, envía al administrador:\n'
                       '• La cantidad de Stars y la fecha\n'
                       '• Tu ID de Telegram: <code>{uid}</code>\n'
                       '\n'
                       'Lo solucionaremos o te reembolsaremos.',
        'pro_refund': '↩️ <b>Tu pago ha sido reembolsado.</b> Pro fue retirado.',
        'pro': {'info': '{e_gem} <b>Hazte Pro</b>\n'
                        '\n'
                        '<b>Ventajas de Pro:</b>\n'
                        '{lines}\n'
                        '\n'
                        '{status}\n'
                        '\n'
                        'Elige un plan 👇',
                'l_dl': '{e_dl} {n} descargas al día',
                'l_yt': '▶️ Descargas de YouTube',
                'l_hd': '{e_hd} Vídeo HD hasta {hd}p',
                'l_long': '⏱ Vídeos de hasta {mins} min (hasta {gb} GB)',
                'l_v2a': '🎞➝{e_audio} Vídeo a audio hasta {mb} MB',
                'l_vm': '{e_audio} Voz ⇄ MP3 hasta {mins} min',
                'l_vm_big': '{e_audio} Voz ⇄ MP3 hasta {mins} min y {mb} MB',
                'l_pdf': '{e_pdf} Foto ➝ PDF hasta {photos} fotos',
                'l_qr': '{e_tools} {n} códigos QR al día',
                'l_stk': '{e_tools} {n} foto ➝ sticker al día',
                'l_cut': '{e_tools} Recorte de audio ilimitado',
                'l_prio': '{e_bolt} Descargas rápidas prioritarias',
                'active': '{e_ok} <b>Eres Pro</b> — hasta el <b>{date}</b>',
                'free': '🆓 Estás en el plan gratuito.',
                'btn_star': '{days} días · {n} Stars',
                'btn_man': '{days} días · {n} ETB',
                'btn_back': '⬅️ Atrás',
                'btn_cancel': '❌ Cancelar',
                'inv_title': 'Pro — {days} días',
                'inv_desc': 'Límites diarios más altos, vídeo HD y audio más largo durante {days} días.',
                'man': '🏦 <b>Pago manual — {days} días ({n} ETB)</b>\n'
                       '\n'
                       '🏦 <b>Commercial Bank of Ethiopia (CBE)</b>\n'
                       '<code>{cbe}</code>\n'
                       '{name}\n'
                       '\n'
                       '📱 <b>Telebirr</b>\n'
                       '<code>{tele}</code>\n'
                       '\n'
                       '✅ Tras pagar, <b>envía aquí la captura del recibo.</b>\n'
                       'Pro se activa en cuanto lo confirmemos.',
                'man_wait': '✅ Recibo recibido. Lo confirmaremos pronto y activaremos Pro — recibirás un '
                            'mensaje.',
                'granted': '🎉 <b>¡Pro activado!</b> Disfrútalo hasta el <b>{date}</b>. Mira /status.',
                'rejected': '❌ No pudimos verificar tu pago. Si es un error, usa /help.',
                'cancelled': 'Cancelado.'},
        'pro_exp': ('⏳ <b>Tu Pro termina en {n} días ({date}).</b>\n'
                    '\n'
                    'Renueva ahora y los días se suman a tu fecha de fin actual.',
                    '⌛ <b>Tu Pro ha terminado.</b>\n'
                    '\n'
                    'Renueva abajo para recuperar la calidad HD y los límites más altos.'),
        'tools': {'svc_title': '{svc} <b>Otros servicios</b>\n\n<b>Elige un servicio:</b>',
                  'svc_pdf': 'Foto ➝ PDF',
                  'svc_vm': 'Voz ⇄ MP3',
                  'svc_qr': 'Creador de códigos QR',
                  'qr_title': '{qr_tv} <b>Creador de códigos QR</b>\n\n<b>Elige el tipo de QR:</b>',
                  'qr_t_link': '🔗 Enlace o texto',
                  'qr_t_wifi': '📶 Wi-Fi',
                  'qr_t_phone': '📞 Número de teléfono',
                  'qr_t_wa': '💬 WhatsApp',
                  'qr_t_tg': '✈️ Telegram',
                  'qr_ask_link': '{pen} <b>Envía un enlace o texto:</b>\n\n<b>Hasta {max} caracteres.</b>',
                  'qr_ask_wifi': '{pen} <b>Envía el nombre de la red Wi-Fi (SSID):</b>',
                  'qr_ask_pass': '{pen} <b>Envía la contraseña del Wi-Fi:</b>\n'
                                 '\n'
                                 '<b>Si la red es abierta, envía -</b>\n'
                                 '<b>🔒 La contraseña no se guarda y el bot elimina tu mensaje.</b>',
                  'qr_ask_phone': '{pen} <b>Envía el número de teléfono:</b>\n'
                                  '\n'
                                  '<b>Ejemplo: +251911234567</b>',
                  'qr_ask_wa': '{pen} <b>Envía el número de WhatsApp:</b>\n'
                               '\n'
                               '<b>Ejemplo: +251911234567 o 0911234567</b>',
                  'qr_ask_tg': '{pen} <b>Envía un @usuario de Telegram o un enlace t.me:</b>\n'
                               '\n'
                               '<b>Ejemplo: @mame_posts</b>',
                  'qr_long': '{cross} <b>Ese texto es demasiado largo. El máximo es de {max} caracteres.</b>',
                  'qr_bad_wifi': '{cross} <b>El nombre está vacío o tiene más de 32 caracteres.</b>',
                  'qr_bad_pass': '{cross} <b>La contraseña debe tener entre 8 y 63 caracteres (envía - si la '
                                 'red es abierta).</b>',
                  'qr_bad_phone': '{cross} <b>Ese número de teléfono no es válido. Inténtalo de nuevo.</b>',
                  'qr_bad_tg': '{cross} <b>Ese @usuario o enlace t.me no es válido. Inténtalo de nuevo.</b>',
                  'qr_color': '{art} <b>Elige el color del QR:</b>',
                  'qr_c_k': '⚫ Negro',
                  'qr_c_b': '🔵 Azul',
                  'qr_c_g': '🟢 Verde',
                  'qr_c_r': '🔴 Rojo',
                  'qr_making': '{wait} <b>Procesando...</b>',
                  'qr_done': '{done} <b>Tu código QR está listo</b> @{bot}\n'
                             '\n'
                             '<b>⚠️ Comprueba un enlace antes de escanearlo.</b>',
                  'qr_b_file': '📎 Como archivo (mantiene la calidad)',
                  'qr_b_again': 'Nuevo QR',
                  'qr_limit': '{cross} <b>Has usado el límite de hoy: {limit} códigos QR. Inténtalo '
                              'mañana.</b>',
                  'qr_fail': '{cross} <b>No se pudo crear el código QR. Inténtalo de nuevo.</b>',
                  'svc_stk': 'Foto ➝ Sticker',
                  'stk_intro': '{art} <b>Foto ➝ Sticker</b>\n'
                               '\n'
                               '<b>Envía una foto y la convierto en un sticker (WebP de 512 px).</b>\n'
                               '\n'
                               '<b>La foto debe pesar menos de 20 MB.</b>',
                  'stk_style': '{art} <b>Elige la forma del sticker:</b>',
                  'stk_s_full': '🖼 Foto completa',
                  'stk_s_square': '⬛ Cuadrado',
                  'stk_s_round': '⭕ Redondo',
                  'stk_making': '{wait} <b>Procesando...</b>',
                  'stk_done': '{done} <b>Tu sticker está listo</b> @{bot}\n'
                              '\n'
                              '<b>💡 Para añadirlo a tu propio paquete de stickers, pulsa «Como archivo» y '
                              'envíalo a @Stickers.</b>',
                  'stk_b_file': '📎 Como archivo (para @Stickers)',
                  'stk_b_again': 'Nuevo sticker',
                  'stk_big': '{cross} <b>Esa foto pesa más de 20 MB. Envía una más pequeña.</b>',
                  'stk_limit': '{cross} <b>Has usado el límite de hoy: {limit} stickers. Inténtalo '
                               'mañana.</b>',
                  'stk_fail': '{cross} <b>No se pudo crear el sticker. Prueba con otra foto.</b>',
                  'svc_cut': 'Recortador de audio 🎧',
                  'cut_intro': '{cut_tv} <b>Recortador de audio | Tono de llamada</b>\n'
                               '\n'
                               '<b>Envía un MP3, un archivo de audio o un mensaje de voz y recorto la parte '
                               'que quieras.</b>\n'
                               '\n'
                               '<b>Hasta {mb} MB y {mins} minutos.</b>',
                  'cut_len': ' (duración {t})',
                  'cut_ask': '{ok} <b>Archivo recibido{len}.</b>\n'
                             '\n'
                             '{pen} <b>Envía la parte que quieres recortar (de - a):</b>\n'
                             '<b>Ejemplo: 0:10-0:40 o 10-40</b>\n'
                             '<b>Un solo número (por ejemplo, 30) recorta los primeros 30 segundos.</b>',
                  'cut_bad': '{cross} <b>Eso no es válido. Escríbelo así: 0:10-0:40 o 10-40</b>',
                  'cut_order': '{cross} <b>El final debe ir después del inicio, al menos 1 segundo.</b>',
                  'cut_out': '{cross} <b>El final queda fuera de la duración del archivo ({t}). Inténtalo de '
                             'nuevo.</b>',
                  'cut_maxlen': '{cross} <b>La parte recortada puede durar como máximo {mins} minutos.</b>',
                  'cut_big': '{cross} <b>Ese archivo pesa más de {mb} MB. Envía uno más pequeño.</b>',
                  'cut_long': '{cross} <b>La duración máxima es de {mins} minutos.</b>',
                  'cut_making': '{wait} <b>Recortando...</b>',
                  'cut_done': '{done} <b>Tu recorte está listo</b> ({a} – {b}) @{bot}',
                  'cut_b_more': '✂️ Recortar otra parte',
                  'cut_b_ios': '📱 Tono de iPhone (.m4r)',
                  'cut_b_again': 'Nuevo archivo',
                  'cut_limit': '{cross} <b>Has usado el límite de hoy: {limit} recortes. Inténtalo '
                               'mañana.</b>',
                  'cut_fail': '{cross} <b>No se pudo recortar el audio. Envía el archivo de nuevo.</b>',
                  'faq_title': '{faq_tv} <b>Centro de ayuda (FAQ)</b>\n\n<b>Elige un tema:</b>',
                  'faq_try': '▶️ Probar',
                  'faq_list': '⬅ Volver a la lista',
                  'faq_l_dl': '📥 Descargas',
                  'faq_l_v2a': '🎬 Vídeo → MP3',
                  'faq_l_ads': '📢 Publicidad',
                  'faq_l_pdf': '🖼 Foto → PDF',
                  'faq_l_fancy': '✨ Texto decorado',
                  'faq_l_vm': '🎙 Voz ⇄ MP3',
                  'faq_l_cut': '✂️ Recortador de audio',
                  'faq_l_qr': '📺 Código QR',
                  'faq_l_stk': '🏷 Stickers',
                  'faq_l_gift': '🎁 Regalo y límite',
                  'faq_l_inv': '👥 Invitar amigos',
                  'faq_l_add': '➕ Añadir el bot',
                  'faq_l_help': '❗ Problemas',
                  'faq_a_dl': '{dl_ic} <b>¿Cómo descargo vídeos?</b>\n'
                              '\n'
                              '{n1} <b>Envía el enlace directamente al bot.</b>\n'
                              '{n2} <b>El bot lo descarga y te lo devuelve.</b>\n'
                              '\n'
                              '{ok} <b>Compatibles: TikTok, Instagram, YouTube (completos y Shorts), Twitter '
                              '(X), Facebook, Reddit, Twitch, Vimeo, SoundCloud, Threads y más.</b>\n'
                              '\n'
                              '{dl_ic} <b>{dl} descargas al día son gratis (el regalo diario añade '
                              'más).</b>\n'
                              '{warn} <b>Los archivos de más de 50 MB no se pueden enviar por el límite de '
                              'Telegram.</b>',
                  'faq_a_v2a': '{v2a_ic} <b>Vídeo a MP3</b>\n'
                               '\n'
                               '{n1} <b>Envía al bot cualquier vídeo de tu teléfono.</b>\n'
                               '{n2} <b>El bot lo convierte en un archivo de audio MP3 y te lo devuelve.</b>',
                  'faq_a_ads': '{ads_ic} <b>¿Cómo me anuncio?</b>\n'
                               '\n'
                               '{n1} <b>Pulsa «Publicidad y promoción» en el menú principal.</b>\n'
                               '{n2} <b>Envía la publicación que quieres anunciar.</b>\n'
                               '{n3} <b>Consulta los precios, dile al administrador qué opción quieres y '
                               'abre los métodos de pago.</b>\n'
                               '{n4} <b>Después de pagar, envía una captura del pago.</b>\n'
                               '\n'
                               '{clip} <b>«Mis anuncios» muestra el estado de tus anuncios.</b>',
                  'faq_a_pdf': '{photo} <b>Foto a PDF</b>\n'
                               '\n'
                               '{n1} <b>Pulsa «Foto ➝ PDF».</b>\n'
                               '{n2} <b>Envía tus fotos (hasta {pdf_photos}).</b>\n'
                               '{n3} <b>Cuando termines, elige la calidad:</b>\n'
                               '<b>• Calidad original: la foto tal cual (capturas de pantalla e imágenes en '
                               'color)</b>\n'
                               '<b>• Escaneo: blanco y negro limpio, como un escáner (fotos de documentos y '
                               'libros)</b>\n'
                               '\n'
                               '{cal} <b>Puedes crear {pdf_daily} PDF al día.</b>',
                  'faq_a_fancy': '{pen} <b>Texto decorado</b>\n'
                                 '\n'
                                 '{n1} <b>Pulsa «Texto decorado».</b>\n'
                                 '{n2} <b>Envía tu nombre o texto con letras del alfabeto inglés (hasta '
                                 '{fancy_max} caracteres).</b>\n'
                                 '{n3} <b>El bot lo decora en muchos estilos. Copia el que más te '
                                 'guste.</b>\n'
                                 '\n'
                                 '{bulb} <b>Útil para nombres, biografías y publicaciones de Telegram.</b>',
                  'faq_a_vm': '{mic1} <b>Voz ⇄ MP3</b>\n'
                              '\n'
                              '{hp} <b>Envía un MP3 o archivo de audio ➝ se convierte en mensaje de '
                              'voz.</b>\n'
                              '{mic1} <b>Envía un mensaje de voz ➝ se convierte en MP3; el bot te pide un '
                              'nombre (/rnd para un nombre aleatorio, /cancel para cancelar).</b>\n'
                              '\n'
                              '<b>Hasta {mb} MB y {mins} minutos, {vm_daily} conversiones al día.</b>',
                  'faq_a_cut': '{cut_btn} <b>Recortador de audio (tono de llamada)</b>\n'
                               '\n'
                               '{n1} <b>Envía un MP3, archivo de audio o mensaje de voz.</b>\n'
                               '{n2} <b>Escribe la parte que quieres recortar: 0:10-0:40 o 10-40 (un solo '
                               'número recorta desde el inicio).</b>\n'
                               '{n3} <b>Recibes la parte recortada, con un botón de tono de iPhone (.m4r) '
                               'para recortes de hasta 40 segundos.</b>\n'
                               '\n'
                               '<b>Hasta {mb} MB y {mins} minutos, {cut_daily} recortes al día.</b>',
                  'faq_a_qr': '{qr_tv} <b>Creador de códigos QR</b>\n'
                              '\n'
                              '{n1} <b>Elige el tipo: enlace o texto, Wi-Fi, número de teléfono, WhatsApp o '
                              'Telegram.</b>\n'
                              '{n2} <b>Envía el contenido y elige un color.</b>\n'
                              '{n3} <b>Recibes la imagen del QR; «Como archivo» mantiene la calidad '
                              'completa.</b>\n'
                              '\n'
                              '{lock} <b>Las contraseñas de Wi-Fi no se guardan.</b>\n'
                              '<b>Hasta {qr_max} caracteres, {qr_daily} códigos QR al día.</b>',
                  'faq_a_stk': '{art} <b>Foto a sticker</b>\n'
                               '\n'
                               '{n1} <b>Envía una foto.</b>\n'
                               '{n2} <b>Elige la forma: foto completa, cuadrado o redondo.</b>\n'
                               '{n3} <b>Recibes el sticker. Para añadirlo a tu propio paquete de stickers, '
                               'pulsa «Como archivo» y envíalo a @Stickers.</b>\n'
                               '\n'
                               '<b>Hasta {mb} MB, {stk_daily} stickers al día.</b>',
                  'faq_a_gift': '{gift} <b>Regalo diario y límite de descargas</b>\n'
                                '\n'
                                '{dl_ic} <b>{dl} descargas al día son gratis; el límite se renueva cada '
                                'día.</b>\n'
                                '{gift} <b>Pulsa «Regalo diario» todos los días: recibes +{gift_n} descargas '
                                'extra.</b>\n'
                                '{fire} <b>Púlsalo {days} días seguidos y recibes +{streak} más.</b>',
                  'faq_a_inv': '{inv_ic} <b>Invita amigos y gana</b>\n'
                               '\n'
                               '{n1} <b>Pulsa «Invitar amigos» y comparte tu enlace.</b>\n'
                               '{n2} <b>Los amigos que se unan con tu enlace se cuentan a tu favor.</b>\n'
                               '{n3} <b>Los 3 primeros invitadores de la semana ganan premios.</b>\n'
                               '\n'
                               '{wait} <b>El concurso termina el domingo a las 21:00 (hora de Etiopía) y '
                               'empieza una nueva semana.</b>',
                  'faq_a_add': '{add_ic} <b>Añadir el bot a un chat</b>\n'
                               '\n'
                               '<b>Pulsa «Añadir el bot al chat» en el menú principal y elige el grupo que '
                               'quieras.</b>',
                  'faq_a_help': '{faq_tv} <b>¿Algo no funciona?</b>\n'
                                '\n'
                                '{dl_ic} <b>Si falla una descarga:</b>\n'
                                '<b>• Comprueba que el enlace esté completo y sea correcto.</b>\n'
                                '<b>• Comprueba que el vídeo no sea privado ni esté eliminado.</b>\n'
                                '<b>• Comprueba que no hayas usado el límite gratuito de hoy ({dl}).</b>\n'
                                '<b>• Los archivos de más de 50 MB no se pueden enviar.</b>\n'
                                '<b>• Espera un poco e inténtalo de nuevo.</b>\n'
                                '\n'
                                '<b>💎 Ventajas de Pro:</b>\n'
                                '<b>• Descargas de YouTube</b>\n'
                                '<b>• Calidad de hasta 1080p (gratis: hasta 720p)</b>\n'
                                '<b>• Vídeo a MP3 (hasta 100 MB)</b>\n'
                                '<b>• Vídeos largos y archivos grandes</b>\n'
                                '<b>• Límites diarios más altos</b>\n'
                                '\n'
                                '<b>Para más detalles, lee el canal:</b>\n'
                                'https://t.me/Ads_poster1botChannel\n'
                                '\n'
                                '{chat} <b>¿Sigues atascado? Pulsa «Soporte y ayuda» y escribe al '
                                'administrador.</b>',
                  'vm_intro': '{mic1} <b>Voz ⇄ MP3</b> {hp} <b>| Voz</b> {mic2} <b>⇄ MP3</b>\n'
                              '\n'
                              '<b>Envía un archivo, el bot detecta el tipo:</b>\n'
                              '{mic1} <b>Mensaje de voz ➝ archivo MP3</b>\n'
                              '\n'
                              '<b>Hasta {mb} MB y {mins} minutos.</b>\n'
                              '\n'
                              '{hp} {again}{mic1}',
                  'vm_name': '{ok} <b>¡Tu mensaje de voz ha sido recibido!</b>\n'
                             '\n'
                             '{pen} <b>Escribe un nombre para el archivo MP3:</b>\n'
                             '<b>o pulsa «Nombre aleatorio».</b>',
                  'vm_making': '{wait} <b>Procesando...</b>',
                  'vm_done_mp3': '{done} <b>Tu archivo MP3 está listo</b> @{bot}\n\n{hp} {again}{mic1}',
                  'vm_done_voice': '{done} <b>Tu mensaje de voz está listo</b> @{bot}\n\n{hp} {again}{mic1}',
                  'vm_big': '{cross} <b>El archivo pesa más de {mb} MB.</b>',
                  'vm_long': '{cross} <b>Dura más de {mins} minutos.</b>',
                  'vm_resbig': '{cross} <b>Este audio es demasiado largo: el resultado pesaría más de 50 MB '
                               '(límite de Telegram).</b>',
                  'vm_notaudio': '<b>Envía un archivo MP3 / de audio o un mensaje de voz.</b>',
                  'vm_fail': '{cross} <b>No se pudo convertir. Prueba con otro archivo.</b>',
                  'vm_limit': '{cross} <b>Lo has usado {limit} veces hoy.</b>\n'
                              '\n'
                              '<b>Inténtalo mañana (después de medianoche, hora de Etiopía).</b>',
                  'vm_again': 'Nuevo archivo',
                  'vm_random': '🎲 Nombre aleatorio',
                  'vm_cancel': 'Cancelar',
                  'svc_fancy': 'Texto decorado',
                  'f_intro': '{pen} <b>Texto decorado</b>\n'
                             '\n'
                             '{art} <b>Haz que tu nombre luzca bonito:</b>\n'
                             '\n'
                             '<b>Escribe tu nombre o cualquier texto con letras del alfabeto inglés.</b>\n'
                             '<b>Ejemplo: Mame ➝ 𝓜𝓪𝓶𝓮 · 𝐌𝐚𝐦𝐞 · мαмє · ᴍᴀᴍᴇ y muchos más....</b>\n'
                             '<b>Pulsa el estilo que te guste para copiarlo.</b> {hundred}',
                  'f_result': '{art} <b>Aquí tienes:</b>',
                  'f_tap': '{hundred} <b>Pulsa el estilo que te guste para copiarlo.</b>',
                  'f_nolatin': '<b>Las letras amháricas no cambian; solo se les añaden decoraciones.</b>',
                  'f_long': '<b>Ese texto es demasiado largo. Mantenlo por debajo de {max} caracteres.</b>',
                  'f_again': 'Nuevo texto',
                  'f_back': 'Volver a Otros servicios',
                  'svc_gift': 'Regalo diario',
                  'intro': '{photo} <b>Foto ➝</b> {pdf} <b>PDF</b>\n'
                           '\n'
                           '<b>Envía tus fotos (hasta {max}).</b>\n'
                           '<b>Para obtener la mejor calidad, envíalas como archivo (documento).</b>\n'
                           '<b>Cuando termines, pulsa «Crear PDF».</b>',
                  'status': '{photo} <b>Fotos recibidas: {n} / {max}</b>\n'
                            '\n'
                            '<b>Puedes enviar más o pulsar «Crear PDF».</b>',
                  'choose': '{pdf} <b>Elige el tipo de PDF:</b>\n'
                            '\n'
                            '{photo} <b>Calidad original: las fotos tal cual</b>\n'
                            '{pdf} <b>Escaneo: blanco y negro, nítido y luminoso (para documentos)</b>',
                  'making': '{wait} <b>Se está creando tu PDF...</b>',
                  'ready': '{done} <b>Tu PDF está listo — {pages} páginas</b>\n\n<b>@{bot}</b>',
                  'skipped': '\n<b>⚠️ No se pudieron leer {k} archivo(s) (omitidos).</b>',
                  'cancelled': '{trash} <b>Cancelado.</b>',
                  'too_many': '<b>⚠️ El máximo es de {max} fotos.</b>',
                  'too_big': '<b>⚠️ Ese archivo pesa más de 20 MB. Envía uno más pequeño.</b>',
                  'only_photos': '<b>⚠️ Envía solo fotos.</b>',
                  'no_photos': 'Envía primero algunas fotos',
                  'expired': 'La sesión ha caducado, empieza de nuevo',
                  'limit': '<b>⛔ Has usado el límite de hoy: {limit} PDF.</b>\n'
                           '\n'
                           '<b>Inténtalo mañana (se reinicia a medianoche, hora de Etiopía).</b>',
                  'fail': '<b>💔 No se pudo crear el PDF. Envía las fotos de nuevo.</b>',
                  'b_done': 'Crear PDF',
                  'b_undo': 'Quitar la última',
                  'b_clear': 'Borrar todo',
                  'b_cancel': 'Cancelar',
                  'b_orig': 'Calidad original',
                  'b_scan': 'Escaneo (B/N)',
                  'b_new': 'Nuevo PDF',
                  'b_share': 'Compartir el bot 🚀',
                  'share_text': '🔥 ¡Convierte fotos en PDF y descarga vídeos gratis! Prueba este bot:',
                  'gift_new': '{gift} <b>Regalo diario</b>\n'
                              '\n'
                              '{ok} <b>¡Hoy has recibido +{amount} descargas extra!</b>\n'
                              '\n'
                              '<b>🔥 Racha: día {day} / {days}</b>\n'
                              '<b>Cada {days}.º día seguido recibes +{bonus} más.</b>\n'
                              '\n'
                              '<b>📥 Hoy: {used} / {limit}</b>\n'
                              '<b>¡Vuelve mañana!</b>',
                  'gift_again': '{gift} <b>Regalo diario</b>\n'
                                '\n'
                                '<b>Ya recogiste el regalo de hoy ✅</b>\n'
                                '\n'
                                '<b>🔥 Racha: día {day} / {days}</b>\n'
                                '<b>📥 Hoy: {used} / {limit}</b>\n'
                                '\n'
                                '<b>¡Vuelve mañana (después de medianoche, hora de Etiopía)!</b>'},
        'ads': {'intro': '[ad] <b>Para anunciarte en el canal @mame_posts</b>\n'
                         '\n'
                         '⏱ <b>¿Cuánto tiempo quieres que tu anuncio permanezca en el canal?</b>\n'
                         '\n'
                         '[down] Elige abajo',
                'pay_choose': '[card] <b>Elige un método de pago</b>\n'
                              '\n'
                              '⏱ Duración: <b>{hours} horas</b>\n'
                              '[money] Precio: <b>{price}</b>\n'
                              '\n'
                              '[down] Elige abajo',
                'pay_cbe': '[bank] <b>Commercial Bank of Ethiopia (CBE)</b>\n'
                           '<code>1000528274394</code>\n'
                           '\n'
                           'Mohammed Seid\n'
                           '\n'
                           '[money] Importe: <b>{price}</b>\n'
                           '\n'
                           '[cam] <b>Después de pagar, envía aquí la captura del pago.</b>',
                'pay_tele': '[tele] <b>TELEBIRR</b>\n'
                            '<code>+251963266849</code>\n'
                            '\n'
                            '[money] Importe: <b>{price}</b>\n'
                            '\n'
                            '[cam] <b>Después de pagar, envía aquí la captura del pago.</b>',
                'ask_post': '[ok] <b>¡Captura recibida!</b>\n'
                            '\n'
                            '[down] Ahora envía la <b>publicación</b> que quieres anunciar (texto, foto o '
                            'vídeo).',
                'ask_post_neg': '⏱ <b>12 horas — a negociar</b>\n'
                                '\n'
                                'Acordarás el precio con el administrador.\n'
                                '\n'
                                '[down] Envía la <b>publicación</b> que quieres anunciar (texto, foto o '
                                'vídeo).',
                'received': '[ok] <b>¡Pedido n.º {n} recibido!</b>\n'
                            '\n'
                            'Espera mientras el administrador revisa tu pago y tu publicación. Te avisaremos '
                            'del resultado aquí.',
                'received_neg': '[ok] <b>¡Pedido n.º {n} enviado al administrador!</b>\n'
                                '\n'
                                'El administrador te contactará para acordar el precio.',
                'scheduled': '[ok] <b>¡Tu anuncio fue aprobado!</b>\n'
                             '\n'
                             '🗓 Se publicará el: <b>{when}</b> (hora de Etiopía)\n'
                             '⏱ Duración: <b>{hours} horas</b>',
                'posted': '🎉 <b>¡Tu anuncio ya está activo en @mame_posts!</b>\n'
                          '\n'
                          '⏱ Duración: <b>{hours} horas</b>\n'
                          '🔗 {link}\n'
                          '\n'
                          '¡Gracias!',
                'rejected': '❌ <b>El pedido n.º {n} no fue aprobado.</b>\n'
                            '\n'
                            'Escribe aquí un mensaje para pedir detalles al administrador.',
                'expired': '⏰ <b>El tiempo de tu anuncio ha terminado</b> (pedido n.º {n})\n'
                           '\n'
                           '¡Gracias! Para anunciarte de nuevo, pulsa «Publicidad y promoción» en el menú.',
                'cancelled': '❎ <b>Cancelado.</b>',
                'bad_receipt': '❌ <b>Envía la captura del pago como foto o pulsa Cancelar.</b>',
                'session': '⌛ La sesión ha caducado. Pulsa de nuevo «Publicidad y promoción» en el menú.',
                'dur12': '12 horas — 400 ETB',
                'dur24': '24 horas — 500 ETB',
                'dur48': '48 horas — 700 ETB',
                'cbe': 'Commercial Bank (CBE)',
                'tele': 'TELEBIRR',
                'cancel': '❌ Cancelar',
                'back': '⬅️ Atrás',
                'txid_checking': '[wait] <b>Comprobando tu pago...</b>',
                'txid_wait': '⏳ <b>Espera, estamos comprobando tu pago.</b>',
                'scr_ok': '[ok] <b>¡Pago recibido!</b>\n'
                          '\n'
                          '[down] Ahora envía la <b>publicación</b> que quieres anunciar (texto, foto o '
                          'vídeo).',
                'scr_notreceipt': '❌ <b>Esto no parece un comprobante de pago.</b>\n'
                                  '\n'
                                  'Envía la captura del pago. (Intentos restantes: {left})',
                'scr_wrong': '❌ <b>El pago no parece haberse hecho a la cuenta correcta.</b>\n'
                             '\n'
                             'Paga a la cuenta indicada arriba y envía la captura. (Intentos restantes: '
                             '{left})',
                'scr_low': '❌ <b>El importe pagado es menor que el precio.</b>\n'
                           '\n'
                           'Paga el importe completo y envía la captura. (Intentos restantes: {left})',
                'scr_old': '❌ <b>Este comprobante es demasiado antiguo.</b>\n'
                           '\n'
                           'Envía la captura del pago que acabas de hacer. (Intentos restantes: {left})',
                'scr_dup': '❌ <b>Este comprobante ya se usó.</b>\n'
                           '\n'
                           'Si hiciste un pago nuevo, envía su captura. (Intentos restantes: {left})',
                'txid_blocked': '⛔ <b>No pudimos verificar tu pago.</b>\n'
                                '\n'
                                'Si realmente pagaste, envía aquí en el bot la captura de tu comprobante y '
                                'el administrador lo revisará.'},
        'x': {'share_btn': '🔗 Compartir bot 🚀',
              'share_text': '¡Prueba este genial bot de descargas!🔥',
              'max_video': '⚠️ <b>Tamaño máximo de vídeo: {mb} MB</b>',
              'join_alert': '❌ ¡Primero únete a los canales!',
              'join_fail': '⚠️ No se pudo verificar tu suscripción al canal.',
              'lang_na': 'Idioma no disponible.',
              'placeholder': 'Envía un enlace 🔗',
              'banned': '🚫 Estás bloqueado.',
              'none': 'ninguno',
              'st_title': 'Mi estado y estadísticas',
              'st_user': 'Usuario',
              'st_msgs': 'Tus mensajes',
              'st_total': 'Usuarios del bot',
              'st_active': 'Actividad: alta',
              'today': 'Hoy:',
              'audio_cap': 'Audio extraído (MP3)|Descargado con',
              'cmds': ['Iniciar el bot',
                       'Menú principal',
                       'Ver mi estado',
                       'Tarifas de publicidad',
                       'Métodos de pago',
                       'Invita amigos y gana',
                       'Ayuda y soporte',
                       'Centro de ayuda (FAQ)',
                       'Hazte Pro 💎']}},
 'fa': {'main': {'btn_add': 'افزودن ربات به گفتگو',
                 'btn_order': 'تبلیغات و معرفی',
                 'btn_price': 'قیمت\u200cها و تعرفه\u200cها',
                 'btn_payment': 'روش پرداخت',
                 'btn_status': 'وضعیت و آمار من',
                 'btn_lang': 'Language | ቋንቋ',
                 'btn_support': 'پشتیبانی و راهنما',
                 'btn_back': 'بازگشت به منو',
                 'done_msg': '✅ <b>انجام شد! زبان شما تنظیم شد.</b>',
                 'loading': '<tg-emoji emoji-id="5305254783542667121">⏳</tg-emoji> <b>در حال بارگذاری، لطفاً '
                            'صبر کنید...</b>',
                 'video_converted': '<tg-emoji emoji-id="5305534793935527938">🎵</tg-emoji> <b>صدای '
                                    'استخراج\u200cشده</b>\n'
                                    '\n'
                                    '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>تبدیل\u200cشده '
                                    'با</b> @{bot_username} & @mame_posts',
                 'video_downloaded': '🚀 <b>دانلود\u200cشده با</b> @{bot_username} & @mame_posts\n'
                                     '\n'
                                     '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>لذت '
                                     'ببرید!</b>',
                 'size_limit': '⚠️ <b>حجم فایل بیش از ۵۰ مگابایت است! محدودیت تلگرام رد شد.</b>',
                 'fail_download': '💔 <b>دانلود فایل ممکن نشد! لطفاً مطمئن شوید لینک عمومی است.</b>',
                 'photo_download': '📸 <b>عکس دانلود شد</b>\n'
                                   '\n'
                                   '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>دانلود\u200cشده '
                                   'با</b> @{bot_username}',
                 'welcome': '<b>خدمات ربات:</b> <tg-emoji emoji-id="5305739801314501775">ℹ️</tg-emoji>\n'
                            '\n'
                            '<tg-emoji emoji-id="5260726538302660868">✅</tg-emoji> <b>دانلود ویدیو از همه '
                            'شبکه\u200cهای اجتماعی بدون واترمارک،</b>\n'
                            '<tg-emoji emoji-id="5260726538302660868">✅</tg-emoji> <b>تبدیل ویدیو به '
                            'صدا،</b>\n'
                            '<tg-emoji emoji-id="5321004106494526877">🎤</tg-emoji> <b>صدا ⇄ MP3</b>\n'
                            '<tg-emoji emoji-id="5257974976094412956">🖼</tg-emoji> <b>عکس ➝ PDF</b>\n'
                            '<tg-emoji emoji-id="5884290437459480896">📸</tg-emoji> <b>ساخت کد QR</b>\n'
                            '<tg-emoji emoji-id="5305789043114549850">✍️</tg-emoji> <b>متن فانتزی</b>\n'
                            '<tg-emoji emoji-id="5039789890133296083">💰</tg-emoji> <b>مسابقات هفتگی و '
                            'جایزه،</b>\n'
                            '<tg-emoji emoji-id="5041975203853239332">🎁</tg-emoji> <b>هدیه روزانه.</b>\n'
                            '\n'
                            '<b>و بسیاری خدمات دیگر.</b> <tg-emoji '
                            'emoji-id="5199785165735367039">⚡️</tg-emoji>',
                 'price': '<tg-emoji emoji-id="5447458260200214425">💰</tg-emoji> <b>تعرفه تبلیغات</b>\n'
                          '\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> ۱۲ ساعت — <b>توافقی، '
                          'ETB</b>\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> ۲۴ ساعت — <b>۵۰۰ ETB</b>\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> ۴۸ ساعت — <b>۷۰۰ ETB</b>\n'
                          '\n'
                          'طرح خود را انتخاب کنید و به روش پرداخت بروید <tg-emoji '
                          'emoji-id="5463249828450424568">🤝</tg-emoji>',
                 'order': '<tg-emoji emoji-id="5197304993920616826">📢</tg-emoji> <b>تبلیغ در کانال '
                          '@mame_posts</b>\n'
                          '\n'
                          '<tg-emoji emoji-id="5305634553140912174">👇</tg-emoji> پست تبلیغاتی خود را در زیر '
                          'ارسال کنید و تعرفه\u200cها را ببینید <tg-emoji '
                          'emoji-id="5305739801314501775">ℹ️</tg-emoji>',
                 'payment': '<tg-emoji emoji-id="5186349709169525403">💳</tg-emoji> <b>روش پرداخت</b>\n'
                            '\n'
                            '<tg-emoji emoji-id="5961054379350955385">🏦</tg-emoji> <b>Commercial Bank of '
                            'Ethiopia (CBE)</b>\n'
                            '<code>1000528274394</code>\n'
                            '\n'
                            'Mohammed Seid\n'
                            '\n'
                            '<tg-emoji emoji-id="5960632377339285724">📱</tg-emoji> <b>TELEBIRR</b>\n'
                            '<code>+251963266849</code>\n'
                            '\n'
                            '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>پس از پرداخت، '
                            'اسکرین\u200cشات رسید را ارسال کنید!</b>',
                 'support': '<tg-emoji emoji-id="5305545479814161889">💬</tg-emoji> <b>پشتیبانی و راهنما</b>\n'
                            '\n'
                            '<tg-emoji emoji-id="5305655375142364109">📺</tg-emoji> <b>برای دانلود '
                            'ویدیو/عکس:</b> لینک\u200cهای تیک\u200cتاک، اینستاگرام، فیس\u200cبوک، ردیت، '
                            'توییچ، ویمئو، ساندکلاود، تردز و غیره را بفرستید.\n'
                            '\n'
                            '<tg-emoji emoji-id="5305289658677108341">📹</tg-emoji> <b>ویدیو به صدا:</b> هر '
                            'ویدیویی بفرستید تا به MP3 تبدیل شود.\n'
                            '\n'
                            '<tg-emoji emoji-id="5949327894567195412">👩\u200d💻</tg-emoji> می\u200cتوانید '
                            'اینجا پیام بنویسید تا به ادمین برسد.',
                 'msg_received': '✅ پیام دریافت شد. در صورت نیاز ادمین پاسخ می\u200cدهد.',
                 'joined_ok': '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>شما به کانال '
                              'پیوستید.</b>\n'
                              '\n'
                              'لطفاً لینک خود را دوباره بفرستید.',
                 'tg_limit': '⚠️ <b>ربات\u200cهای تلگرام نمی\u200cتوانند ویدیوهای بزرگ\u200cتر از ۲۰ مگابایت '
                             'را دانلود کنند.</b>',
                 'limit_reached': '⛔ <b>سهمیه امروز شما ({limit} دانلود/تبدیل) تمام شد.</b>\n'
                                  '\n'
                                  'فردا دوباره امتحان کنید (نیمه\u200cشب به وقت اتیوپی بازنشانی '
                                  'می\u200cشود).',
                 'btn_invite': 'دعوت از دوستان',
                 'btn_myads': '📋 تبلیغات من',
                 'btn_services': 'سایر خدمات',
                 'btn_gift': 'هدیه روزانه',
                 'btn_cancel': 'لغو',
                 'btn_pdf': 'عکس ➝ PDF',
                 'joined_pdf': '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>شما به کانال '
                               'پیوستید.</b>\n'
                               '\n'
                               '<b>دوباره «عکس ➝ PDF» را بزنید، یا اگر عکس\u200cها را فرستاده\u200cاید «ساخت '
                               'PDF» را بزنید.</b>',
                 'price_users': '👥 <b>بیش از {n} کاربر</b> از این ربات استفاده می\u200cکنند'},
        'force': ('<tg-emoji emoji-id="6034962180875490251">🔒</tg-emoji> <b>برای استفاده از ربات باید در '
                  'کانال\u200cهای زیر عضو شوید!</b>\n'
                  '\n'
                  '1️⃣ <tg-emoji emoji-id="5267442591548320083">📢</tg-emoji> <b>روی «عضویت در کانال» '
                  'بزنید:</b>\n'
                  '2️⃣ <tg-emoji emoji-id="5305749202997911340">✅</tg-emoji> <b>روی «عضو شدم» بزنید و لینک '
                  'خود را دوباره بفرستید!</b>',
                  'عضویت در کانال',
                  'عضو شدم'),
        'usage': ('مصرف امروز', '{n} روز باقی مانده', '💎 محدودیت بیشتر می\u200cخواهید؟ /pro'),
        'faq': 'مرکز راهنما',
        'yt': '▶️ <b>دانلود از YouTube فقط برای اعضای Pro است.</b>\n\n💎 برای ارتقا به Pro در زیر بزنید.',
        'long': '⏱ <b>این ویدیو بیش از {mins} دقیقه است.</b> لطفاً ویدیوی کوتاه\u200cتری امتحان کنید.',
        'unsup': '⚠️ <b>متأسفیم، این لینک پشتیبانی نمی\u200cشود.</b>\n'
                 '\n'
                 'ربات فقط ویدیوهای سایت\u200cهای پشتیبانی\u200cشده مانند TikTok، Instagram، YouTube، '
                 'Facebook، Twitter (X) و Vimeo را دانلود می\u200cکند.\n'
                 '\n'
                 '❓ برای راهنمایی بیشتر، مرکز راهنما را بزنید.',
        'dlx': {'checking': '🔎 <b>در حال بررسی لینک...</b>',
                'pick': '🎬 <b>{title}</b>\n'
                        '⏱ {dur}\n'
                        '\n'
                        '<b>کیفیت را انتخاب کنید 👇</b>\n'
                        '<i>اگر حجم فایل بیش از {cap} باشد، کیفیت خودکار کاهش می\u200cیابد.</i>',
                'yt_pro': '▶️ <b>دانلود از YouTube فقط برای اعضای Pro است.</b>\n'
                          '\n'
                          '💎 Pro: کیفیت HD، ویدیوهای طولانی و سهمیه روزانه بیشتر.',
                'yt_fail': '⚠️ <b>YouTube در حال حاضر در دسترس نیست.</b>\n'
                           '\n'
                           'لطفاً بعداً دوباره امتحان کنید. (چیزی از سهمیه روزانه شما کم نشد)',
                'live': '⚠️ <b>پخش زنده قابل دانلود نیست.</b>',
                'too_long': '⚠️ <b>این ویدیو بیش از {mins} دقیقه است و قابل دانلود نیست.</b>',
                'expired': '⏳ منقضی شد. لطفاً لینک را دوباره بفرستید.',
                'busy': '⏳ در حال انجام است، صبر کنید.',
                'lock': '🔒 کیفیت\u200cهای بالاتر از {h}p فقط برای اعضای Pro است.',
                'lock_msg': '💎 <b>کیفیت HD برای اعضای Pro است.</b>',
                'lock_btn': '🔒 {h}p · Pro',
                'down': 'ℹ️ <b>حجم فایل بیش از {cap} بود، بنابراین کیفیت به {h}p کاهش یافت.</b>',
                'too_big': '⚠️ <b>حجم فایل بیش از {cap} است و ارسال نمی\u200cشود.</b>\n'
                           '\n'
                           'کیفیت پایین\u200cتر یا MP3 را انتخاب کنید.',
                'no_subs': 'ℹ️ زیرنویسی برای این زبان یافت نشد.',
                'thumb_fail': '⚠️ دریافت تصویر بندانگشتی ممکن نشد.',
                'mp3': '🎵 MP3',
                'thumb': '🖼 تصویر بندانگشتی',
                'cancel': '❌ لغو',
                'auto': 'خودکار'},
        'growth': {'invite': '{gift} <b>دوستان را دعوت کنید — جایزه ببرید!</b>\n'
                             '\n'
                             '<b>با لینک خود دوستانتان را دعوت کنید. ۳ نفر برتر هفته برنده '
                             'می\u200cشوند:</b>\n'
                             '\n'
                             '{gold} <b>رتبه ۱ — {p1}</b>\n'
                             '{silver} <b>رتبه ۲ — {p2}</b>\n'
                             '{bronze} <b>رتبه ۳ — {p3}</b>\n'
                             '<b>رتبه ۴ و ۵ — ۱ روز 💎 Pro هدیه</b>\n'
                             '\n'
                             '💎 <a href="https://t.me/Ads_poster1botChannel/15">مزایای Pro</a>\n'
                             '\n'
                             '{linkp} <b>لینک شما:</b>\n'
                             '<code>{link}</code>\n'
                             '\n'
                             '{users} <b>دوستان دعوت\u200cشده: {total} (این هفته: {week})</b>\n'
                             '\n'
                             '{trophy} <b>{top} نفر برتر هفته</b>\n'
                             '\n'
                             '{board}\n'
                             '\n'
                             '{pin} <b>رتبه شما: {myrank}</b>\n'
                             '{hourglass} <b>پایان مسابقه: یکشنبه ساعت ۹ شب (زمان باقی\u200cمانده: '
                             '{left})</b>',
                   'empty': '<b>هنوز کسی کسی را دعوت نکرده — اولین نفر باشید! 🚀</b>',
                   'rank': '#{r}',
                   'people': '{n} دوست',
                   'left': '{d} روز و {h} ساعت',
                   'card': 'کارت {n} ETB',
                   'pro_gift': '+ {d} روز 💎 Pro',
                   'share_btn': '📤 اشتراک\u200cگذاری لینک من',
                   'share_text': '🔥 هر ویدیویی را رایگان دانلود کنید! این ربات را امتحان کنید:',
                   'joined': '🎉 <b>یک دوست جدید با لینک شما پیوست!</b>\n'
                             '<b>{who}</b>\n'
                             '\n'
                             '<b>👥 مجموع دعوت\u200cشده\u200cها: {total}</b>',
                   'ann_title': '{trophy} <b>برندگان این هفته!</b>',
                   'ann_new': '🚀 <b>هفته جدید شروع شد! دوستان را دعوت کنید و برنده شوید.</b>',
                   'invite_btn': '🎁 دعوت از دوستان',
                   'myads_title': '📋 <b>تبلیغات من</b>',
                   'myads_none': '<b>هنوز تبلیغی ندارید.</b>',
                   'again': '🔄 سفارش دوباره',
                   'st': {'pending': '⏳ در انتظار ادمین',
                          'scheduled': '🗓 زمان\u200cبندی\u200cشده: {t}',
                          'posted': '🟢 فعال تا {t}',
                          'expired': '✔️ پایان یافته',
                          'removed': '✔️ پایان یافته',
                          'rejected': '❌ رد شد',
                          'cancelled': '❌ لغو شد'},
                   'hours': 'ساعت'},
        'pro_support': '🆘 <b>پشتیبانی پرداخت</b>\n'
                       '\n'
                       'اگر مشکلی پیش آمد یا آنچه پرداخت کرده\u200cاید را دریافت نکردید، این موارد را برای '
                       'ادمین بفرستید:\n'
                       '• مقدار Stars و تاریخ\n'
                       '• شناسه تلگرام شما: <code>{uid}</code>\n'
                       '\n'
                       'مشکل را حل می\u200cکنیم یا پول را برمی\u200cگردانیم.',
        'pro_refund': '↩️ <b>پرداخت شما بازگردانده شد.</b> Pro لغو شد.',
        'pro': {'info': '{e_gem} <b>ارتقا به Pro</b>\n'
                        '\n'
                        '<b>مزایای Pro:</b>\n'
                        '{lines}\n'
                        '\n'
                        '{status}\n'
                        '\n'
                        'یک طرح انتخاب کنید 👇',
                'l_dl': '{e_dl} {n} دانلود در روز',
                'l_yt': '▶️ دانلود از YouTube',
                'l_hd': '{e_hd} ویدیوی HD تا {hd}p',
                'l_long': '⏱ ویدیو تا {mins} دقیقه (تا {gb} گیگابایت)',
                'l_v2a': '🎞➝{e_audio} ویدیو به صدا تا {mb} مگابایت',
                'l_vm': '{e_audio} صدا ⇄ MP3 تا {mins} دقیقه',
                'l_vm_big': '{e_audio} صدا ⇄ MP3 تا {mins} دقیقه و {mb} مگابایت',
                'l_pdf': '{e_pdf} عکس ➝ PDF تا {photos} عکس',
                'l_qr': '{e_tools} {n} کد QR در روز',
                'l_stk': '{e_tools} {n} عکس ➝ استیکر در روز',
                'l_cut': '{e_tools} برش نامحدود صدا',
                'l_prio': '{e_bolt} دانلود سریع با اولویت',
                'active': '{e_ok} <b>شما Pro هستید</b> — تا <b>{date}</b>',
                'free': '🆓 شما در طرح رایگان هستید.',
                'btn_star': '{days} روز · {n} Stars',
                'btn_man': '{days} روز · {n} ETB',
                'btn_back': '⬅️ بازگشت',
                'btn_cancel': '❌ لغو',
                'inv_title': 'Pro — {days} روز',
                'inv_desc': 'سهمیه روزانه بیشتر، ویدیوی HD و صدای طولانی\u200cتر برای {days} روز.',
                'man': '🏦 <b>پرداخت دستی — {days} روز ({n} ETB)</b>\n'
                       '\n'
                       '🏦 <b>Commercial Bank of Ethiopia (CBE)</b>\n'
                       '<code>{cbe}</code>\n'
                       '{name}\n'
                       '\n'
                       '📱 <b>Telebirr</b>\n'
                       '<code>{tele}</code>\n'
                       '\n'
                       '✅ پس از پرداخت، <b>اسکرین\u200cشات رسید را اینجا بفرستید.</b>\n'
                       'به محض تأیید، Pro فعال می\u200cشود.',
                'man_wait': '✅ رسید دریافت شد. به\u200cزودی تأیید و Pro را فعال می\u200cکنیم — پیامی دریافت '
                            'خواهید کرد.',
                'granted': '🎉 <b>Pro فعال شد!</b> تا <b>{date}</b> لذت ببرید. /status را ببینید.',
                'rejected': '❌ نتوانستیم پرداخت شما را تأیید کنیم. اگر اشتباه است، از /help استفاده کنید.',
                'cancelled': 'لغو شد.'},
        'pro_exp': ('⏳ <b>Pro شما تا {n} روز دیگر تمام می\u200cشود ({date}).</b>\n'
                    '\n'
                    'همین حالا تمدید کنید؛ روزها به تاریخ پایان فعلی اضافه می\u200cشوند.',
                    '⌛ <b>Pro شما تمام شد.</b>\n'
                    '\n'
                    'برای بازگشت کیفیت HD و محدودیت\u200cهای بیشتر، در زیر تمدید کنید.'),
        'tools': {'svc_title': '{svc} <b>سایر خدمات</b>\n\n<b>یک خدمت را انتخاب کنید:</b>',
                  'svc_pdf': 'عکس ➝ PDF',
                  'svc_vm': 'صدا ⇄ MP3',
                  'svc_qr': 'ساخت کد QR',
                  'qr_title': '{qr_tv} <b>ساخت کد QR</b>\n\n<b>نوع QR را انتخاب کنید:</b>',
                  'qr_t_link': '🔗 لینک یا متن',
                  'qr_t_wifi': '📶 Wi-Fi',
                  'qr_t_phone': '📞 شماره تلفن',
                  'qr_t_wa': '💬 WhatsApp',
                  'qr_t_tg': '✈️ Telegram',
                  'qr_ask_link': '{pen} <b>یک لینک یا متن بفرستید:</b>\n\n<b>حداکثر {max} نویسه.</b>',
                  'qr_ask_wifi': '{pen} <b>نام Wi-Fi (SSID) را بفرستید:</b>',
                  'qr_ask_pass': '{pen} <b>گذرواژهٔ Wi-Fi را بفرستید:</b>\n'
                                 '\n'
                                 '<b>برای شبکهٔ بدون رمز - بفرستید</b>\n'
                                 '<b>🔒 گذرواژه ذخیره نمی\u200cشود و ربات پیام شما را پاک می\u200cکند.</b>',
                  'qr_ask_phone': '{pen} <b>شماره تلفن را بفرستید:</b>\n\n<b>مثال: +251911234567</b>',
                  'qr_ask_wa': '{pen} <b>شمارهٔ WhatsApp را بفرستید:</b>\n'
                               '\n'
                               '<b>مثال: +251911234567 یا 0911234567</b>',
                  'qr_ask_tg': '{pen} <b>یک @username یا لینک t.me تلگرام بفرستید:</b>\n'
                               '\n'
                               '<b>مثال: @mame_posts</b>',
                  'qr_long': '{cross} <b>این متن بیش از حد طولانی است. حداکثر {max} نویسه مجاز است.</b>',
                  'qr_bad_wifi': '{cross} <b>نام خالی است یا بیش از 32 نویسه دارد.</b>',
                  'qr_bad_pass': '{cross} <b>گذرواژه باید بین 8 تا 63 نویسه باشد (برای شبکهٔ بدون رمز - '
                                 'بفرستید).</b>',
                  'qr_bad_phone': '{cross} <b>این شماره تلفن معتبر نیست. دوباره امتحان کنید.</b>',
                  'qr_bad_tg': '{cross} <b>این @username یا لینک t.me معتبر نیست. دوباره امتحان کنید.</b>',
                  'qr_color': '{art} <b>رنگ QR را انتخاب کنید:</b>',
                  'qr_c_k': '⚫ مشکی',
                  'qr_c_b': '🔵 آبی',
                  'qr_c_g': '🟢 سبز',
                  'qr_c_r': '🔴 قرمز',
                  'qr_making': '{wait} <b>در حال انجام...</b>',
                  'qr_done': '{done} <b>کد QR شما آماده است</b> @{bot}\n'
                             '\n'
                             '<b>⚠️ قبل از اسکن، لینک را بررسی کنید.</b>',
                  'qr_b_file': '📎 به\u200cصورت فایل (با حفظ کیفیت)',
                  'qr_b_again': 'QR جدید',
                  'qr_limit': '{cross} <b>سهمیهٔ امروز شما ({limit} کد QR) تمام شد. فردا دوباره امتحان '
                              'کنید.</b>',
                  'qr_fail': '{cross} <b>ساخت کد QR ممکن نشد. لطفاً دوباره امتحان کنید.</b>',
                  'svc_stk': 'عکس ➝ استیکر',
                  'stk_intro': '{art} <b>عکس ➝ استیکر</b>\n'
                               '\n'
                               '<b>یک عکس بفرستید تا آن را به استیکر (WebP با اندازهٔ 512 پیکسل) تبدیل '
                               'کنم.</b>\n'
                               '\n'
                               '<b>حجم عکس باید کمتر از 20 مگابایت باشد.</b>',
                  'stk_style': '{art} <b>شکل استیکر را انتخاب کنید:</b>',
                  'stk_s_full': '🖼 کل عکس',
                  'stk_s_square': '⬛ مربع',
                  'stk_s_round': '⭕ گرد',
                  'stk_making': '{wait} <b>در حال انجام...</b>',
                  'stk_done': '{done} <b>استیکر شما آماده است</b> @{bot}\n'
                              '\n'
                              '<b>💡 برای افزودن آن به بستهٔ استیکر خودتان، «به\u200cصورت فایل» را بزنید و آن '
                              'را به @Stickers بفرستید.</b>',
                  'stk_b_file': '📎 به\u200cصورت فایل (برای @Stickers)',
                  'stk_b_again': 'استیکر جدید',
                  'stk_big': '{cross} <b>حجم این عکس بیش از 20 مگابایت است. لطفاً عکس کم\u200cحجم\u200cتری '
                             'بفرستید.</b>',
                  'stk_limit': '{cross} <b>سهمیهٔ امروز شما ({limit} استیکر) تمام شد. فردا دوباره امتحان '
                               'کنید.</b>',
                  'stk_fail': '{cross} <b>ساخت استیکر ممکن نشد. عکس دیگری امتحان کنید.</b>',
                  'svc_cut': 'برش صدا 🎧',
                  'cut_intro': '{cut_tv} <b>برش صدا | زنگ تماس</b>\n'
                               '\n'
                               '<b>یک فایل MP3، فایل صوتی یا پیام صوتی بفرستید تا بخش موردنظرتان را '
                               'ببرم.</b>\n'
                               '\n'
                               '<b>حداکثر {mb} مگابایت و {mins} دقیقه.</b>',
                  'cut_len': ' (مدت {t})',
                  'cut_ask': '{ok} <b>فایل شما دریافت شد{len}.</b>\n'
                             '\n'
                             '{pen} <b>بخشی را که باید برش داده شود بفرستید (از - تا):</b>\n'
                             '<b>مثال: 0:10-0:40 یا 10-40</b>\n'
                             '<b>یک عدد تنها (مثلاً 30) ۳۰ ثانیهٔ اول را برش می\u200cدهد.</b>',
                  'cut_bad': '{cross} <b>این معتبر نیست. به این شکل بنویسید: 0:10-0:40 یا 10-40</b>',
                  'cut_order': '{cross} <b>پایان باید بعد از شروع باشد، دست\u200cکم 1 ثانیه.</b>',
                  'cut_out': '{cross} <b>پایان از مدت فایل ({t}) بیشتر است. دوباره امتحان کنید.</b>',
                  'cut_maxlen': '{cross} <b>بخش برش\u200cخورده حداکثر می\u200cتواند {mins} دقیقه باشد.</b>',
                  'cut_big': '{cross} <b>حجم این فایل بیش از {mb} مگابایت است. لطفاً فایل '
                             'کم\u200cحجم\u200cتری بفرستید.</b>',
                  'cut_long': '{cross} <b>حداکثر مدت مجاز {mins} دقیقه است.</b>',
                  'cut_making': '{wait} <b>در حال برش...</b>',
                  'cut_done': '{done} <b>برش شما آماده است</b> ({a} – {b}) @{bot}',
                  'cut_b_more': '✂️ برش بخش دیگر',
                  'cut_b_ios': '📱 زنگ آیفون (.m4r)',
                  'cut_b_again': 'فایل جدید',
                  'cut_limit': '{cross} <b>سهمیهٔ امروز شما ({limit} برش) تمام شد. فردا دوباره امتحان '
                               'کنید.</b>',
                  'cut_fail': '{cross} <b>برش صدا ممکن نشد. لطفاً فایل را دوباره بفرستید.</b>',
                  'faq_title': '{faq_tv} <b>مرکز راهنما (سؤالات متداول)</b>\n'
                               '\n'
                               '<b>یک موضوع را انتخاب کنید:</b>',
                  'faq_try': '▶️ امتحان کنید',
                  'faq_list': '⬅ بازگشت به فهرست',
                  'faq_l_dl': '📥 دانلودها',
                  'faq_l_v2a': '🎬 ویدیو → MP3',
                  'faq_l_ads': '📢 تبلیغات',
                  'faq_l_pdf': '🖼 عکس → PDF',
                  'faq_l_fancy': '✨ متن فانتزی',
                  'faq_l_vm': '🎙 صدا ⇄ MP3',
                  'faq_l_cut': '✂️ برش صدا',
                  'faq_l_qr': '📺 کد QR',
                  'faq_l_stk': '🏷 استیکر',
                  'faq_l_gift': '🎁 هدیه و سهمیه',
                  'faq_l_inv': '👥 دعوت از دوستان',
                  'faq_l_add': '➕ افزودن ربات',
                  'faq_l_help': '❗ مشکلات',
                  'faq_a_dl': '{dl_ic} <b>چطور ویدیو دانلود کنم؟</b>\n'
                              '\n'
                              '{n1} <b>لینک را مستقیم برای ربات بفرستید.</b>\n'
                              '{n2} <b>ربات آن را دانلود می\u200cکند و برایتان می\u200cفرستد.</b>\n'
                              '\n'
                              '{ok} <b>پشتیبانی\u200cشده: TikTok، Instagram، YouTube (کامل و Shorts)، '
                              'Twitter (X)، Facebook، Reddit، Twitch، Vimeo، SoundCloud، Threads و '
                              'بیشتر.</b>\n'
                              '\n'
                              '{dl_ic} <b>روزانه {dl} دانلود رایگان است (هدیهٔ روزانه تعداد بیشتری اضافه '
                              'می\u200cکند).</b>\n'
                              '{warn} <b>فایل\u200cهای بیش از 50 مگابایت به\u200cدلیل محدودیت تلگرام ارسال '
                              'نمی\u200cشوند.</b>',
                  'faq_a_v2a': '{v2a_ic} <b>ویدیو به MP3</b>\n'
                               '\n'
                               '{n1} <b>هر ویدیویی را از گوشی خود برای ربات بفرستید.</b>\n'
                               '{n2} <b>ربات آن را به فایل صوتی MP3 تبدیل می\u200cکند و برایتان '
                               'می\u200cفرستد.</b>',
                  'faq_a_ads': '{ads_ic} <b>چطور تبلیغ کنم؟</b>\n'
                               '\n'
                               '{n1} <b>در منوی اصلی «تبلیغات و معرفی» را بزنید.</b>\n'
                               '{n2} <b>پستی را که می\u200cخواهید تبلیغ شود بفرستید.</b>\n'
                               '{n3} <b>قیمت\u200cها را ببینید، گزینهٔ موردنظر را به ادمین بگویید و '
                               'روش\u200cهای پرداخت را باز کنید.</b>\n'
                               '{n4} <b>پس از پرداخت، اسکرین\u200cشات پرداخت را بفرستید.</b>\n'
                               '\n'
                               '{clip} <b>«تبلیغات من» وضعیت تبلیغات شما را نشان می\u200cدهد.</b>',
                  'faq_a_pdf': '{photo} <b>عکس به PDF</b>\n'
                               '\n'
                               '{n1} <b>«عکس ➝ PDF» را بزنید.</b>\n'
                               '{n2} <b>عکس\u200cهای خود را بفرستید (حداکثر {pdf_photos}).</b>\n'
                               '{n3} <b>پس از پایان، کیفیت را انتخاب کنید:</b>\n'
                               '<b>• کیفیت اصلی: عکس همان\u200cطور که هست (اسکرین\u200cشات و تصاویر '
                               'رنگی)</b>\n'
                               '<b>• اسکن: سیاه\u200cوسفید تمیز مثل اسکنر (عکس اسناد و کتاب\u200cها)</b>\n'
                               '\n'
                               '{cal} <b>روزانه می\u200cتوانید {pdf_daily} فایل PDF بسازید.</b>',
                  'faq_a_fancy': '{pen} <b>متن فانتزی</b>\n'
                                 '\n'
                                 '{n1} <b>«متن فانتزی» را بزنید.</b>\n'
                                 '{n2} <b>نام یا متن خود را با حروف انگلیسی بفرستید (حداکثر {fancy_max} '
                                 'نویسه).</b>\n'
                                 '{n3} <b>ربات آن را با سبک\u200cهای متنوع تزئین می\u200cکند. هر کدام را که '
                                 'دوست دارید کپی کنید.</b>\n'
                                 '\n'
                                 '{bulb} <b>برای نام، بیو و پست\u200cهای تلگرام کاربردی است.</b>',
                  'faq_a_vm': '{mic1} <b>صدا ⇄ MP3</b>\n'
                              '\n'
                              '{hp} <b>یک فایل MP3 یا صوتی بفرستید ➝ به پیام صوتی تبدیل می\u200cشود.</b>\n'
                              '{mic1} <b>یک پیام صوتی بفرستید ➝ به MP3 تبدیل می\u200cشود؛ ربات یک نام '
                              'می\u200cپرسد (/rnd برای نام تصادفی، /cancel برای لغو).</b>\n'
                              '\n'
                              '<b>حداکثر {mb} مگابایت و {mins} دقیقه، روزانه {vm_daily} تبدیل.</b>',
                  'faq_a_cut': '{cut_btn} <b>برش صدا (زنگ تماس)</b>\n'
                               '\n'
                               '{n1} <b>یک فایل MP3، فایل صوتی یا پیام صوتی بفرستید.</b>\n'
                               '{n2} <b>بخشی را که باید برش داده شود بنویسید: 0:10-0:40 یا 10-40 (یک عدد '
                               'تنها از ابتدا برش می\u200cدهد).</b>\n'
                               '{n3} <b>بخش برش\u200cخورده را دریافت می\u200cکنید و برای برش\u200cهای تا 40 '
                               'ثانیه دکمهٔ زنگ آیفون (.m4r) هم هست.</b>\n'
                               '\n'
                               '<b>حداکثر {mb} مگابایت و {mins} دقیقه، روزانه {cut_daily} برش.</b>',
                  'faq_a_qr': '{qr_tv} <b>ساخت کد QR</b>\n'
                              '\n'
                              '{n1} <b>نوع را انتخاب کنید: لینک یا متن، Wi-Fi، شماره تلفن، WhatsApp یا '
                              'Telegram.</b>\n'
                              '{n2} <b>محتوا را بفرستید و یک رنگ انتخاب کنید.</b>\n'
                              '{n3} <b>تصویر QR را دریافت می\u200cکنید؛ «به\u200cصورت فایل» کیفیت کامل را '
                              'حفظ می\u200cکند.</b>\n'
                              '\n'
                              '{lock} <b>گذرواژه\u200cهای Wi-Fi ذخیره نمی\u200cشوند.</b>\n'
                              '<b>حداکثر {qr_max} نویسه، روزانه {qr_daily} کد QR.</b>',
                  'faq_a_stk': '{art} <b>عکس به استیکر</b>\n'
                               '\n'
                               '{n1} <b>یک عکس بفرستید.</b>\n'
                               '{n2} <b>شکل را انتخاب کنید: کل عکس، مربع یا گرد.</b>\n'
                               '{n3} <b>استیکر را دریافت می\u200cکنید. برای افزودن آن به بستهٔ استیکر '
                               'خودتان، «به\u200cصورت فایل» را بزنید و آن را به @Stickers بفرستید.</b>\n'
                               '\n'
                               '<b>حداکثر {mb} مگابایت، روزانه {stk_daily} استیکر.</b>',
                  'faq_a_gift': '{gift} <b>هدیهٔ روزانه و سهمیهٔ دانلود</b>\n'
                                '\n'
                                '{dl_ic} <b>روزانه {dl} دانلود رایگان است؛ سهمیه هر روز تجدید '
                                'می\u200cشود.</b>\n'
                                '{gift} <b>هر روز «هدیه روزانه» را بزنید: +{gift_n} دانلود اضافه '
                                'می\u200cگیرید.</b>\n'
                                '{fire} <b>{days} روز پشت\u200cسرهم بزنید تا +{streak} دانلود دیگر '
                                'بگیرید.</b>',
                  'faq_a_inv': '{inv_ic} <b>دوستان را دعوت کنید و برنده شوید</b>\n'
                               '\n'
                               '{n1} <b>«دعوت از دوستان» را بزنید و لینک خود را به اشتراک بگذارید.</b>\n'
                               '{n2} <b>دوستانی که با لینک شما بپیوندند به نام شما ثبت می\u200cشوند.</b>\n'
                               '{n3} <b>3 نفر برتر دعوت\u200cکننده در هفته جایزه می\u200cبرند.</b>\n'
                               '\n'
                               '{wait} <b>مسابقه یکشنبه ساعت 21:00 (به وقت اتیوپی) پایان می\u200cیابد و '
                               'هفتهٔ جدید آغاز می\u200cشود.</b>',
                  'faq_a_add': '{add_ic} <b>افزودن ربات به گفتگو</b>\n'
                               '\n'
                               '<b>در منوی اصلی «افزودن ربات به گفتگو» را بزنید و سپس گروه موردنظر را انتخاب '
                               'کنید.</b>',
                  'faq_a_help': '{faq_tv} <b>چیزی کار نمی\u200cکند؟</b>\n'
                                '\n'
                                '{dl_ic} <b>اگر دانلود ناموفق بود:</b>\n'
                                '<b>• مطمئن شوید لینک کامل و درست است.</b>\n'
                                '<b>• مطمئن شوید ویدیو خصوصی یا حذف\u200cشده نیست.</b>\n'
                                '<b>• مطمئن شوید سهمیهٔ رایگان امروز ({dl}) را مصرف نکرده\u200cاید.</b>\n'
                                '<b>• فایل\u200cهای بیش از 50 مگابایت ارسال نمی\u200cشوند.</b>\n'
                                '<b>• کمی صبر کنید و دوباره امتحان کنید.</b>\n'
                                '\n'
                                '<b>💎 مزایای Pro:</b>\n'
                                '<b>• دانلود از YouTube</b>\n'
                                '<b>• کیفیت تا 1080p (رایگان: تا 720p)</b>\n'
                                '<b>• ویدیو به MP3 (تا 100 مگابایت)</b>\n'
                                '<b>• ویدیوهای طولانی و فایل\u200cهای حجیم</b>\n'
                                '<b>• سهمیهٔ روزانهٔ بیشتر</b>\n'
                                '\n'
                                '<b>برای جزئیات کامل، کانال را بخوانید:</b>\n'
                                'https://t.me/Ads_poster1botChannel\n'
                                '\n'
                                '{chat} <b>هنوز مشکل دارید؟ «پشتیبانی و راهنما» را بزنید و برای ادمین '
                                'بنویسید.</b>',
                  'vm_intro': '{mic1} <b>صدا ⇄ MP3</b> {hp} <b>| صدا</b> {mic2} <b>⇄ MP3</b>\n'
                              '\n'
                              '<b>یک فایل بفرستید، ربات نوع آن را تشخیص می\u200cدهد:</b>\n'
                              '{mic1} <b>پیام صوتی ➝ فایل MP3</b>\n'
                              '\n'
                              '<b>حداکثر {mb} مگابایت و {mins} دقیقه.</b>\n'
                              '\n'
                              '{hp} {again}{mic1}',
                  'vm_name': '{ok} <b>پیام صوتی شما دریافت شد!</b>\n'
                             '\n'
                             '{pen} <b>یک نام برای فایل MP3 بنویسید:</b>\n'
                             '<b>یا «نام تصادفی» را بزنید.</b>',
                  'vm_making': '{wait} <b>در حال انجام...</b>',
                  'vm_done_mp3': '{done} <b>فایل MP3 شما آماده است</b> @{bot}\n\n{hp} {again}{mic1}',
                  'vm_done_voice': '{done} <b>پیام صوتی شما آماده است</b> @{bot}\n\n{hp} {again}{mic1}',
                  'vm_big': '{cross} <b>حجم فایل بیش از {mb} مگابایت است.</b>',
                  'vm_long': '{cross} <b>مدت آن بیش از {mins} دقیقه است.</b>',
                  'vm_resbig': '{cross} <b>این صدا بیش از حد طولانی است: حجم نتیجه از 50 مگابایت (محدودیت '
                               'تلگرام) بیشتر می\u200cشود.</b>',
                  'vm_notaudio': '<b>لطفاً یک فایل MP3 / صوتی یا پیام صوتی بفرستید.</b>',
                  'vm_fail': '{cross} <b>تبدیل ممکن نشد. لطفاً فایل دیگری امتحان کنید.</b>',
                  'vm_limit': '{cross} <b>امروز {limit} بار از آن استفاده کرده\u200cاید.</b>\n'
                              '\n'
                              '<b>فردا دوباره امتحان کنید (بعد از نیمه\u200cشب به وقت اتیوپی).</b>',
                  'vm_again': 'فایل جدید',
                  'vm_random': '🎲 نام تصادفی',
                  'vm_cancel': 'لغو',
                  'svc_fancy': 'متن فانتزی',
                  'f_intro': '{pen} <b>متن فانتزی</b>\n'
                             '\n'
                             '{art} <b>نام خود را زیبا کنید:</b>\n'
                             '\n'
                             '<b>نام یا هر متنی را با حروف انگلیسی بنویسید.</b>\n'
                             '<b>مثال: Mame ➝ 𝓜𝓪𝓶𝓮 · 𝐌𝐚𝐦𝐞 · мαмє · ᴍᴀᴍᴇ و بسیاری دیگر....</b>\n'
                             '<b>روی سبکی که دوست دارید بزنید تا کپی شود.</b> {hundred}',
                  'f_result': '{art} <b>بفرمایید:</b>',
                  'f_tap': '{hundred} <b>روی سبکی که دوست دارید بزنید تا کپی شود.</b>',
                  'f_nolatin': '<b>حروف امهری تغییر نمی\u200cکنند؛ برای آن\u200cها فقط تزئینات ارائه '
                               'می\u200cشود.</b>',
                  'f_long': '<b>این متن بیش از حد طولانی است. لطفاً کمتر از {max} نویسه بنویسید.</b>',
                  'f_again': 'متن جدید',
                  'f_back': 'بازگشت به سایر خدمات',
                  'svc_gift': 'هدیه روزانه',
                  'intro': '{photo} <b>عکس ➝</b> {pdf} <b>PDF</b>\n'
                           '\n'
                           '<b>عکس\u200cهای خود را بفرستید (حداکثر {max}).</b>\n'
                           '<b>برای بهترین کیفیت آن\u200cها را به\u200cصورت فایل (Document) بفرستید.</b>\n'
                           '<b>پس از پایان، «ساخت PDF» را بزنید.</b>',
                  'status': '{photo} <b>عکس\u200cهای دریافت\u200cشده: {n} / {max}</b>\n'
                            '\n'
                            '<b>می\u200cتوانید عکس بیشتری بفرستید یا «ساخت PDF» را بزنید.</b>',
                  'choose': '{pdf} <b>نوع PDF را انتخاب کنید:</b>\n'
                            '\n'
                            '{photo} <b>کیفیت اصلی — عکس\u200cها همان\u200cطور که هستند</b>\n'
                            '{pdf} <b>اسکن — سیاه\u200cوسفید، روشن و واضح (برای اسناد)</b>',
                  'making': '{wait} <b>PDF شما در حال ساخت است...</b>',
                  'ready': '{done} <b>PDF شما آماده است — {pages} صفحه</b>\n\n<b>@{bot}</b>',
                  'skipped': '\n<b>⚠️ خواندن {k} فایل ممکن نشد (رد شد).</b>',
                  'cancelled': '{trash} <b>لغو شد.</b>',
                  'too_many': '<b>⚠️ حداکثر {max} عکس مجاز است.</b>',
                  'too_big': '<b>⚠️ حجم این فایل بیش از 20 مگابایت است. لطفاً فایل کم\u200cحجم\u200cتری '
                             'بفرستید.</b>',
                  'only_photos': '<b>⚠️ لطفاً فقط عکس بفرستید.</b>',
                  'no_photos': 'ابتدا چند عکس بفرستید',
                  'expired': 'نشست منقضی شد، لطفاً دوباره شروع کنید',
                  'limit': '<b>⛔ سهمیهٔ امروز شما ({limit} فایل PDF) تمام شد.</b>\n'
                           '\n'
                           '<b>فردا دوباره امتحان کنید (نیمه\u200cشب به وقت اتیوپی بازنشانی '
                           'می\u200cشود).</b>',
                  'fail': '<b>💔 ساخت PDF ممکن نشد. لطفاً عکس\u200cها را دوباره بفرستید.</b>',
                  'b_done': 'ساخت PDF',
                  'b_undo': 'حذف آخرین',
                  'b_clear': 'پاک کردن همه',
                  'b_cancel': 'لغو',
                  'b_orig': 'کیفیت اصلی',
                  'b_scan': 'اسکن (سیاه\u200cوسفید)',
                  'b_new': 'PDF جدید',
                  'b_share': 'اشتراک ربات 🚀',
                  'share_text': '🔥 عکس\u200cها را به PDF تبدیل کنید و ویدیو را رایگان دانلود کنید! این ربات '
                                'را امتحان کنید:',
                  'gift_new': '{gift} <b>هدیه روزانه</b>\n'
                              '\n'
                              '{ok} <b>امروز +{amount} دانلود اضافه گرفتید!</b>\n'
                              '\n'
                              '<b>🔥 پیاپی: روز {day} / {days}</b>\n'
                              '<b>در هر {days}امین روز پشت\u200cسرهم +{bonus} دانلود دیگر '
                              'می\u200cگیرید.</b>\n'
                              '\n'
                              '<b>📥 امروز: {used} / {limit}</b>\n'
                              '<b>فردا دوباره بیایید!</b>',
                  'gift_again': '{gift} <b>هدیه روزانه</b>\n'
                                '\n'
                                '<b>هدیهٔ امروز را قبلاً گرفته\u200cاید ✅</b>\n'
                                '\n'
                                '<b>🔥 پیاپی: روز {day} / {days}</b>\n'
                                '<b>📥 امروز: {used} / {limit}</b>\n'
                                '\n'
                                '<b>فردا دوباره بیایید (بعد از نیمه\u200cشب به وقت اتیوپی)!</b>'},
        'ads': {'intro': '[ad] <b>برای تبلیغ در کانال @mame_posts</b>\n'
                         '\n'
                         '⏱ <b>تبلیغ شما چه مدت در کانال بماند؟</b>\n'
                         '\n'
                         '[down] از گزینه\u200cهای زیر انتخاب کنید',
                'pay_choose': '[card] <b>روش پرداخت را انتخاب کنید</b>\n'
                              '\n'
                              '⏱ مدت: <b>{hours} ساعت</b>\n'
                              '[money] قیمت: <b>{price}</b>\n'
                              '\n'
                              '[down] از گزینه\u200cهای زیر انتخاب کنید',
                'pay_cbe': '[bank] <b>Commercial Bank of Ethiopia (CBE)</b>\n'
                           '<code>1000528274394</code>\n'
                           '\n'
                           'Mohammed Seid\n'
                           '\n'
                           '[money] مبلغ: <b>{price}</b>\n'
                           '\n'
                           '[cam] <b>پس از پرداخت، اسکرین\u200cشات پرداخت را همین\u200cجا بفرستید.</b>',
                'pay_tele': '[tele] <b>TELEBIRR</b>\n'
                            '<code>+251963266849</code>\n'
                            '\n'
                            '[money] مبلغ: <b>{price}</b>\n'
                            '\n'
                            '[cam] <b>پس از پرداخت، اسکرین\u200cشات پرداخت را همین\u200cجا بفرستید.</b>',
                'ask_post': '[ok] <b>اسکرین\u200cشات دریافت شد!</b>\n'
                            '\n'
                            '[down] حالا <b>پستی</b> را که می\u200cخواهید تبلیغ شود بفرستید (متن، عکس یا '
                            'ویدیو).',
                'ask_post_neg': '⏱ <b>12 ساعت — توافقی</b>\n'
                                '\n'
                                'قیمت را با ادمین توافق می\u200cکنید.\n'
                                '\n'
                                '[down] <b>پستی</b> را که می\u200cخواهید تبلیغ شود بفرستید (متن، عکس یا '
                                'ویدیو).',
                'received': '[ok] <b>سفارش #{n} دریافت شد!</b>\n'
                            '\n'
                            'لطفاً صبر کنید تا ادمین پرداخت و پست شما را بررسی کند. نتیجه را همین\u200cجا به '
                            'شما اعلام می\u200cکنیم.',
                'received_neg': '[ok] <b>سفارش #{n} برای ادمین ارسال شد!</b>\n'
                                '\n'
                                'ادمین برای توافق بر سر قیمت با شما تماس می\u200cگیرد.',
                'scheduled': '[ok] <b>تبلیغ شما تأیید شد!</b>\n'
                             '\n'
                             '🗓 زمان انتشار: <b>{when}</b> (به وقت اتیوپی)\n'
                             '⏱ مدت: <b>{hours} ساعت</b>',
                'posted': '🎉 <b>تبلیغ شما اکنون در @mame_posts منتشر شد!</b>\n'
                          '\n'
                          '⏱ مدت: <b>{hours} ساعت</b>\n'
                          '🔗 {link}\n'
                          '\n'
                          'سپاسگزاریم!',
                'rejected': '❌ <b>سفارش #{n} تأیید نشد.</b>\n'
                            '\n'
                            'برای پرسیدن جزئیات از ادمین، اینجا پیام بنویسید.',
                'expired': '⏰ <b>زمان تبلیغ شما به پایان رسید</b> (سفارش #{n})\n'
                           '\n'
                           'سپاسگزاریم! برای تبلیغ دوباره، در منو «تبلیغات و معرفی» را بزنید.',
                'cancelled': '❎ <b>لغو شد.</b>',
                'bad_receipt': '❌ <b>لطفاً اسکرین\u200cشات پرداخت را به\u200cصورت عکس بفرستید یا «لغو» را '
                               'بزنید.</b>',
                'session': '⌛ نشست منقضی شد. لطفاً دوباره در منو «تبلیغات و معرفی» را بزنید.',
                'dur12': '12 ساعت — 400 ETB',
                'dur24': '24 ساعت — 500 ETB',
                'dur48': '48 ساعت — 700 ETB',
                'cbe': 'بانک تجاری (CBE)',
                'tele': 'TELEBIRR',
                'cancel': '❌ لغو',
                'back': '⬅️ بازگشت',
                'txid_checking': '[wait] <b>در حال بررسی پرداخت شما...</b>',
                'txid_wait': '⏳ <b>لطفاً صبر کنید، پرداخت شما در حال بررسی است.</b>',
                'scr_ok': '[ok] <b>پرداخت دریافت شد!</b>\n'
                          '\n'
                          '[down] حالا <b>پستی</b> را که می\u200cخواهید تبلیغ شود بفرستید (متن، عکس یا '
                          'ویدیو).',
                'scr_notreceipt': '❌ <b>این شبیه رسید پرداخت نیست.</b>\n'
                                  '\n'
                                  'لطفاً اسکرین\u200cشات پرداخت را بفرستید. (تلاش\u200cهای باقی\u200cمانده: '
                                  '{left})',
                'scr_wrong': '❌ <b>به نظر می\u200cرسد پرداخت به حساب درست انجام نشده است.</b>\n'
                             '\n'
                             'به حساب نشان\u200cداده\u200cشده در بالا پرداخت کنید و اسکرین\u200cشات را '
                             'بفرستید. (تلاش\u200cهای باقی\u200cمانده: {left})',
                'scr_low': '❌ <b>مبلغ پرداخت\u200cشده کمتر از قیمت است.</b>\n'
                           '\n'
                           'کل مبلغ را پرداخت کنید و اسکرین\u200cشات را بفرستید. (تلاش\u200cهای '
                           'باقی\u200cمانده: {left})',
                'scr_old': '❌ <b>این رسید خیلی قدیمی است.</b>\n'
                           '\n'
                           'اسکرین\u200cشات پرداختی را که همین الان انجام داده\u200cاید بفرستید. '
                           '(تلاش\u200cهای باقی\u200cمانده: {left})',
                'scr_dup': '❌ <b>این رسید قبلاً استفاده شده است.</b>\n'
                           '\n'
                           'اگر پرداخت جدیدی انجام داده\u200cاید، اسکرین\u200cشات آن را بفرستید. '
                           '(تلاش\u200cهای باقی\u200cمانده: {left})',
                'txid_blocked': '⛔ <b>نتوانستیم پرداخت شما را تأیید کنیم.</b>\n'
                                '\n'
                                'اگر واقعاً پرداخت کرده\u200cاید، اسکرین\u200cشات رسید خود را همین\u200cجا '
                                'در ربات بفرستید تا ادمین آن را بررسی کند.'},
        'x': {'share_btn': '🔗 اشتراک\u200cگذاری ربات 🚀',
              'share_text': 'این ربات دانلودر فوق\u200cالعاده را امتحان کنید!🔥',
              'max_video': '⚠️ <b>حداکثر حجم ویدیو: {mb} مگابایت</b>',
              'join_alert': '❌ لطفاً ابتدا در کانال\u200cها عضو شوید!',
              'join_fail': '⚠️ بررسی عضویت در کانال ممکن نشد.',
              'lang_na': 'این زبان در دسترس نیست.',
              'placeholder': 'لینک بفرستید 🔗',
              'banned': '🚫 شما مسدود شده\u200cاید.',
              'none': 'ندارد',
              'st_title': 'وضعیت و آمار من',
              'st_user': 'نام کاربری',
              'st_msgs': 'پیام\u200cهای شما',
              'st_total': 'کاربران ربات',
              'st_active': 'فعالیت: بالا',
              'today': 'امروز:',
              'audio_cap': 'صدای استخراج\u200cشده (MP3)|دانلود\u200cشده با',
              'cmds': ['شروع ربات',
                       'منوی اصلی',
                       'وضعیت من',
                       'تعرفه تبلیغات',
                       'روش\u200cهای پرداخت',
                       'دعوت از دوستان و جایزه',
                       'راهنما و پشتیبانی',
                       'مرکز راهنما (FAQ)',
                       'ارتقا به Pro 💎']}},
 'fr': {'main': {'btn_add': 'Ajouter le bot à un chat',
                 'btn_order': 'Publicité et promotion',
                 'btn_price': 'Tarifs',
                 'btn_payment': 'Moyen de paiement',
                 'btn_status': 'Mon statut et mes stats',
                 'btn_lang': 'Language | ቋንቋ',
                 'btn_support': 'Support et aide',
                 'btn_back': 'Retour au menu',
                 'done_msg': '✅ <b>Terminé ! Votre langue est définie.</b>',
                 'loading': '<tg-emoji emoji-id="5305254783542667121">⏳</tg-emoji> <b>Chargement, veuillez '
                            'patienter...</b>',
                 'video_converted': '<tg-emoji emoji-id="5305534793935527938">🎵</tg-emoji> <b>Audio '
                                    'extrait</b>\n'
                                    '\n'
                                    '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Converti '
                                    'avec</b> @{bot_username} & @mame_posts',
                 'video_downloaded': '🚀 <b>Téléchargé avec</b> @{bot_username} & @mame_posts\n'
                                     '\n'
                                     '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Bon '
                                     'visionnage !</b>',
                 'size_limit': '⚠️ <b>Le fichier dépasse 50 Mo ! Limite de Telegram dépassée.</b>',
                 'fail_download': '💔 <b>Impossible de télécharger le fichier ! Vérifiez que le lien est '
                                  'public.</b>',
                 'photo_download': '📸 <b>Photo téléchargée</b>\n'
                                   '\n'
                                   '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Téléchargé '
                                   'avec</b> @{bot_username}',
                 'welcome': '<b>Services du bot :</b> <tg-emoji '
                            'emoji-id="5305739801314501775">ℹ️</tg-emoji>\n'
                            '\n'
                            '<tg-emoji emoji-id="5260726538302660868">✅</tg-emoji> <b>Téléchargez des vidéos '
                            'de tous les réseaux sociaux sans filigrane,</b>\n'
                            '<tg-emoji emoji-id="5260726538302660868">✅</tg-emoji> <b>Convertissez une vidéo '
                            'en audio,</b>\n'
                            '<tg-emoji emoji-id="5321004106494526877">🎤</tg-emoji> <b>Voix ⇄ MP3</b>\n'
                            '<tg-emoji emoji-id="5257974976094412956">🖼</tg-emoji> <b>Photo ➝ PDF</b>\n'
                            '<tg-emoji emoji-id="5884290437459480896">📸</tg-emoji> <b>Générateur de QR '
                            'code</b>\n'
                            '<tg-emoji emoji-id="5305789043114549850">✍️</tg-emoji> <b>Texte stylisé</b>\n'
                            '<tg-emoji emoji-id="5039789890133296083">💰</tg-emoji> <b>Concours hebdomadaires '
                            'et prix,</b>\n'
                            '<tg-emoji emoji-id="5041975203853239332">🎁</tg-emoji> <b>Cadeaux '
                            'quotidiens.</b>\n'
                            '\n'
                            "<b>Et bien d'autres services.</b> <tg-emoji "
                            'emoji-id="5199785165735367039">⚡️</tg-emoji>',
                 'price': '<tg-emoji emoji-id="5447458260200214425">💰</tg-emoji> <b>Tarifs '
                          'publicitaires</b>\n'
                          '\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 12 heures — <b>prix à '
                          'négocier, ETB</b>\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 24 heures — <b>500 ETB</b>\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 48 heures — <b>700 ETB</b>\n'
                          '\n'
                          'Choisissez votre offre puis passez au moyen de paiement <tg-emoji '
                          'emoji-id="5463249828450424568">🤝</tg-emoji>',
                 'order': '<tg-emoji emoji-id="5197304993920616826">📢</tg-emoji> <b>Faire de la publicité '
                          'sur la chaîne @mame_posts</b>\n'
                          '\n'
                          '<tg-emoji emoji-id="5305634553140912174">👇</tg-emoji> Envoyez votre publication '
                          'ci-dessous et consultez nos tarifs <tg-emoji '
                          'emoji-id="5305739801314501775">ℹ️</tg-emoji>',
                 'payment': '<tg-emoji emoji-id="5186349709169525403">💳</tg-emoji> <b>Moyen de paiement</b>\n'
                            '\n'
                            '<tg-emoji emoji-id="5961054379350955385">🏦</tg-emoji> <b>Commercial Bank of '
                            'Ethiopia (CBE)</b>\n'
                            '<code>1000528274394</code>\n'
                            '\n'
                            'Mohammed Seid\n'
                            '\n'
                            '<tg-emoji emoji-id="5960632377339285724">📱</tg-emoji> <b>TELEBIRR</b>\n'
                            '<code>+251963266849</code>\n'
                            '\n'
                            '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Envoyez la capture '
                            "d'écran du reçu après le paiement !</b>",
                 'support': '<tg-emoji emoji-id="5305545479814161889">💬</tg-emoji> <b>Support et aide</b>\n'
                            '\n'
                            '<tg-emoji emoji-id="5305655375142364109">📺</tg-emoji> <b>Pour télécharger une '
                            'vidéo/photo :</b> envoyez un lien TikTok, Instagram, Facebook, Reddit, Twitch, '
                            'Vimeo, SoundCloud, Threads, etc.\n'
                            '\n'
                            '<tg-emoji emoji-id="5305289658677108341">📹</tg-emoji> <b>Vidéo en audio :</b> '
                            'envoyez une vidéo pour obtenir un MP3.\n'
                            '\n'
                            '<tg-emoji emoji-id="5949327894567195412">👩\u200d💻</tg-emoji> Vous pouvez écrire '
                            "ici pour contacter l'administrateur.",
                 'msg_received': "✅ Message reçu. L'administrateur répondra si nécessaire.",
                 'joined_ok': '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Vous avez rejoint la '
                              'chaîne.</b>\n'
                              '\n'
                              'Renvoyez votre lien.',
                 'tg_limit': '⚠️ <b>Les bots Telegram ne peuvent pas télécharger de vidéos de plus de 20 '
                             'Mo.</b>',
                 'limit_reached': '⛔ <b>Vous avez atteint la limite du jour : {limit} '
                                  'téléchargements/conversions.</b>\n'
                                  '\n'
                                  "Réessayez demain (réinitialisation à minuit, heure d'Éthiopie).",
                 'btn_invite': 'Inviter des amis',
                 'btn_myads': '📋 Mes annonces',
                 'btn_services': 'Autres services',
                 'btn_gift': 'Cadeau du jour',
                 'btn_cancel': 'Annuler',
                 'btn_pdf': 'Photo ➝ PDF',
                 'joined_pdf': '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Vous avez rejoint '
                               'la chaîne.</b>\n'
                               '\n'
                               '<b>Appuyez de nouveau sur Photo ➝ PDF, ou sur « Créer le PDF » si vous avez '
                               'déjà envoyé vos photos.</b>',
                 'price_users': '👥 <b>{n}+ utilisateurs</b> utilisent déjà ce bot'},
        'force': ('<tg-emoji emoji-id="6034962180875490251">🔒</tg-emoji> <b>Vous devez rejoindre les chaînes '
                  'ci-dessous pour utiliser le bot !</b>\n'
                  '\n'
                  '1️⃣ <tg-emoji emoji-id="5267442591548320083">📢</tg-emoji> <b>Appuyez sur Rejoindre :</b>\n'
                  '2️⃣ <tg-emoji emoji-id="5305749202997911340">✅</tg-emoji> <b>Appuyez sur « J\'ai rejoint '
                  '» puis renvoyez votre lien !</b>',
                  'Rejoindre',
                  "J'ai rejoint"),
        'usage': ('Utilisation du jour', '{n} jours restants', '💎 Plus de limites ? /pro'),
        'faq': "Centre d'aide",
        'yt': '▶️ <b>Les téléchargements YouTube sont réservés aux membres Pro.</b>\n'
              '\n'
              '💎 Appuyez ci-dessous pour passer Pro.',
        'long': '⏱ <b>Cette vidéo dépasse {mins} minutes.</b> Essayez-en une plus courte.',
        'unsup': "⚠️ <b>Désolé, ce lien n'est pas pris en charge.</b>\n"
                 '\n'
                 'Le bot ne télécharge que les vidéos de sites compatibles : TikTok, Instagram, YouTube, '
                 'Facebook, Twitter (X) et Vimeo.\n'
                 '\n'
                 "❓ Pour plus d'aide, ouvrez le Centre d'aide.",
        'dlx': {'checking': '🔎 <b>Vérification du lien...</b>',
                'pick': '🎬 <b>{title}</b>\n'
                        '⏱ {dur}\n'
                        '\n'
                        '<b>Choisissez la qualité 👇</b>\n'
                        '<i>Si le fichier dépasse {cap}, la qualité est réduite automatiquement.</i>',
                'yt_pro': '▶️ <b>Les téléchargements YouTube sont réservés aux membres Pro.</b>\n'
                          '\n'
                          '💎 Pro : qualité HD, vidéos longues et limites quotidiennes plus élevées.',
                'yt_fail': '⚠️ <b>YouTube est inaccessible pour le moment.</b>\n'
                           '\n'
                           "Réessayez plus tard. (Rien n'a été retiré de votre limite quotidienne)",
                'live': '⚠️ <b>Les diffusions en direct ne peuvent pas être téléchargées.</b>',
                'too_long': '⚠️ <b>Cette vidéo dépasse {mins} minutes et ne peut pas être téléchargée.</b>',
                'expired': '⏳ Expiré. Renvoyez le lien.',
                'busy': '⏳ Déjà en cours, patientez.',
                'lock': '🔒 Les qualités supérieures à {h}p sont réservées aux membres Pro.',
                'lock_msg': '💎 <b>La qualité HD est réservée aux membres Pro.</b>',
                'lock_btn': '🔒 {h}p · Pro',
                'down': 'ℹ️ <b>Le fichier dépasse {cap}, la qualité a donc été réduite à {h}p.</b>',
                'too_big': '⚠️ <b>Le fichier dépasse {cap} et ne peut pas être envoyé.</b>\n'
                           '\n'
                           'Choisissez une qualité inférieure ou MP3.',
                'no_subs': 'ℹ️ Aucun sous-titre trouvé pour cette langue.',
                'thumb_fail': "⚠️ Impossible d'obtenir la miniature.",
                'mp3': '🎵 MP3',
                'thumb': '🖼 Miniature',
                'cancel': '❌ Annuler',
                'auto': 'auto'},
        'growth': {'invite': '{gift} <b>Invitez des amis — gagnez des prix !</b>\n'
                             '\n'
                             '<b>Invitez vos amis avec votre lien. Le top 3 de la semaine gagne :</b>\n'
                             '\n'
                             '{gold} <b>1er — {p1}</b>\n'
                             '{silver} <b>2e — {p2}</b>\n'
                             '{bronze} <b>3e — {p3}</b>\n'
                             '<b>4e et 5e — 1 jour 💎 Pro offert</b>\n'
                             '\n'
                             '💎 <a href="https://t.me/Ads_poster1botChannel/15">Avantages Pro</a>\n'
                             '\n'
                             '{linkp} <b>Votre lien :</b>\n'
                             '<code>{link}</code>\n'
                             '\n'
                             '{users} <b>Amis invités : {total} (cette semaine : {week})</b>\n'
                             '\n'
                             '{trophy} <b>Top {top} de la semaine</b>\n'
                             '\n'
                             '{board}\n'
                             '\n'
                             '{pin} <b>Votre rang : {myrank}</b>\n'
                             '{hourglass} <b>Fin du concours : dimanche 21h00 (temps restant : {left})</b>',
                   'empty': "<b>Personne n'a encore invité d'amis — soyez le premier ! 🚀</b>",
                   'rank': '#{r}',
                   'people': '{n} ami(s)',
                   'left': '{d} j {h} h',
                   'card': 'carte de {n} ETB',
                   'pro_gift': '+ {d} j 💎 Pro',
                   'share_btn': '📤 Partager mon lien',
                   'share_text': "🔥 Téléchargez n'importe quelle vidéo gratuitement ! Essayez ce bot :",
                   'joined': '🎉 <b>Un nouvel ami a rejoint avec votre lien !</b>\n'
                             '<b>{who}</b>\n'
                             '\n'
                             '<b>👥 Total invités : {total}</b>',
                   'ann_title': '{trophy} <b>Les gagnants de la semaine !</b>',
                   'ann_new': '🚀 <b>Une nouvelle semaine commence ! Invitez des amis et gagnez.</b>',
                   'invite_btn': '🎁 Inviter des amis',
                   'myads_title': '📋 <b>Mes annonces</b>',
                   'myads_none': "<b>Vous n'avez pas encore d'annonce.</b>",
                   'again': '🔄 Commander à nouveau',
                   'st': {'pending': "⏳ En attente de l'administrateur",
                          'scheduled': '🗓 Programmé : {t}',
                          'posted': "🟢 En ligne jusqu'au {t}",
                          'expired': '✔️ Terminé',
                          'removed': '✔️ Terminé',
                          'rejected': '❌ Refusé',
                          'cancelled': '❌ Annulé'},
                   'hours': 'h'},
        'pro_support': '🆘 <b>Assistance paiement</b>\n'
                       '\n'
                       "Si un problème est survenu ou si vous n'avez pas reçu ce que vous avez payé, envoyez "
                       "à l'administrateur :\n"
                       '• Le montant en Stars et la date\n'
                       '• Votre identifiant Telegram : <code>{uid}</code>\n'
                       '\n'
                       'Nous corrigerons le problème ou vous rembourserons.',
        'pro_refund': '↩️ <b>Votre paiement a été remboursé.</b> Pro a été retiré.',
        'pro': {'info': '{e_gem} <b>Passer Pro</b>\n'
                        '\n'
                        '<b>Avantages Pro :</b>\n'
                        '{lines}\n'
                        '\n'
                        '{status}\n'
                        '\n'
                        'Choisissez une offre 👇',
                'l_dl': '{e_dl} {n} téléchargements par jour',
                'l_yt': '▶️ Téléchargements YouTube',
                'l_hd': "{e_hd} Vidéo HD jusqu'à {hd}p",
                'l_long': "⏱ Vidéos jusqu'à {mins} min (jusqu'à {gb} Go)",
                'l_v2a': "🎞➝{e_audio} Vidéo en audio jusqu'à {mb} Mo",
                'l_vm': "{e_audio} Voix ⇄ MP3 jusqu'à {mins} min",
                'l_vm_big': "{e_audio} Voix ⇄ MP3 jusqu'à {mins} min et {mb} Mo",
                'l_pdf': "{e_pdf} Photo ➝ PDF jusqu'à {photos} photos",
                'l_qr': '{e_tools} {n} QR codes par jour',
                'l_stk': '{e_tools} {n} photo ➝ sticker par jour',
                'l_cut': '{e_tools} Découpe audio illimitée',
                'l_prio': '{e_bolt} Téléchargements rapides prioritaires',
                'active': "{e_ok} <b>Vous êtes Pro</b> — jusqu'au <b>{date}</b>",
                'free': "🆓 Vous êtes sur l'offre gratuite.",
                'btn_star': '{days} jours · {n} Stars',
                'btn_man': '{days} jours · {n} ETB',
                'btn_back': '⬅️ Retour',
                'btn_cancel': '❌ Annuler',
                'inv_title': 'Pro — {days} jours',
                'inv_desc': 'Limites quotidiennes plus élevées, vidéo HD et audio plus long pendant {days} '
                            'jours.',
                'man': '🏦 <b>Paiement manuel — {days} jours ({n} ETB)</b>\n'
                       '\n'
                       '🏦 <b>Commercial Bank of Ethiopia (CBE)</b>\n'
                       '<code>{cbe}</code>\n'
                       '{name}\n'
                       '\n'
                       '📱 <b>Telebirr</b>\n'
                       '<code>{tele}</code>\n'
                       '\n'
                       "✅ Après le paiement, <b>envoyez ici la capture d'écran du reçu.</b>\n"
                       'Pro est activé dès que nous le confirmons.',
                'man_wait': '✅ Reçu reçu. Nous confirmons rapidement et activons Pro — vous recevrez un '
                            'message.',
                'granted': "🎉 <b>Pro activé !</b> Profitez-en jusqu'au <b>{date}</b>. Voir /status.",
                'rejected': "❌ Nous n'avons pas pu vérifier votre paiement. En cas d'erreur, utilisez /help.",
                'cancelled': 'Annulé.'},
        'pro_exp': ('⏳ <b>Votre Pro se termine dans {n} jours ({date}).</b>\n'
                    '\n'
                    "Renouvelez maintenant : les jours s'ajoutent à votre date de fin actuelle.",
                    '⌛ <b>Votre Pro est terminé.</b>\n'
                    '\n'
                    'Renouvelez ci-dessous pour retrouver la qualité HD et des limites plus élevées.'),
        'tools': {'svc_title': '{svc} <b>Autres services</b>\n\n<b>Choisissez un service :</b>',
                  'svc_pdf': 'Photo ➝ PDF',
                  'svc_vm': 'Voix ⇄ MP3',
                  'svc_qr': 'Générateur de QR code',
                  'qr_title': '{qr_tv} <b>Générateur de QR code</b>\n'
                              '\n'
                              '<b>Choisissez le type de QR code :</b>',
                  'qr_t_link': '🔗 Lien ou texte',
                  'qr_t_wifi': '📶 Wi-Fi',
                  'qr_t_phone': '📞 Numéro de téléphone',
                  'qr_t_wa': '💬 WhatsApp',
                  'qr_t_tg': '✈️ Telegram',
                  'qr_ask_link': '{pen} <b>Envoyez un lien ou un texte :</b>\n'
                                 '\n'
                                 "<b>Jusqu'à {max} caractères.</b>",
                  'qr_ask_wifi': '{pen} <b>Envoyez le nom du Wi-Fi (SSID) :</b>',
                  'qr_ask_pass': '{pen} <b>Envoyez le mot de passe du Wi-Fi :</b>\n'
                                 '\n'
                                 '<b>Pour un réseau ouvert, envoyez -</b>\n'
                                 "<b>🔒 Le mot de passe n'est pas enregistré et le bot supprime votre "
                                 'message.</b>',
                  'qr_ask_phone': '{pen} <b>Envoyez le numéro de téléphone :</b>\n'
                                  '\n'
                                  '<b>Exemple : +251911234567</b>',
                  'qr_ask_wa': '{pen} <b>Envoyez le numéro WhatsApp :</b>\n'
                               '\n'
                               '<b>Exemple : +251911234567 ou 0911234567</b>',
                  'qr_ask_tg': "{pen} <b>Envoyez un @nom_d'utilisateur Telegram ou un lien t.me :</b>\n"
                               '\n'
                               '<b>Exemple : @mame_posts</b>',
                  'qr_long': '{cross} <b>Ce texte est trop long. Le maximum est de {max} caractères.</b>',
                  'qr_bad_wifi': '{cross} <b>Le nom est vide ou dépasse 32 caractères.</b>',
                  'qr_bad_pass': '{cross} <b>Le mot de passe doit comporter de 8 à 63 caractères (envoyez - '
                                 'pour un réseau ouvert).</b>',
                  'qr_bad_phone': "{cross} <b>Ce numéro de téléphone n'est pas valide. Réessayez.</b>",
                  'qr_bad_tg': "{cross} <b>Ce @nom_d'utilisateur ou ce lien t.me n'est pas valide. "
                               'Réessayez.</b>',
                  'qr_color': '{art} <b>Choisissez la couleur du QR code :</b>',
                  'qr_c_k': '⚫ Noir',
                  'qr_c_b': '🔵 Bleu',
                  'qr_c_g': '🟢 Vert',
                  'qr_c_r': '🔴 Rouge',
                  'qr_making': '{wait} <b>Traitement en cours...</b>',
                  'qr_done': '{done} <b>Votre QR code est prêt</b> @{bot}\n'
                             '\n'
                             '<b>⚠️ Vérifiez un lien avant de le scanner.</b>',
                  'qr_b_file': '📎 En fichier (qualité conservée)',
                  'qr_b_again': 'Nouveau QR',
                  'qr_limit': '{cross} <b>Vous avez atteint la limite du jour : {limit} QR codes. Réessayez '
                              'demain.</b>',
                  'qr_fail': '{cross} <b>Impossible de créer le QR code. Veuillez réessayer.</b>',
                  'svc_stk': 'Photo ➝ Sticker',
                  'stk_intro': '{art} <b>Photo ➝ Sticker</b>\n'
                               '\n'
                               '<b>Envoyez une photo et je la transforme en sticker (WebP 512 px).</b>\n'
                               '\n'
                               '<b>La photo doit faire moins de 20 Mo.</b>',
                  'stk_style': '{art} <b>Choisissez la forme du sticker :</b>',
                  'stk_s_full': '🖼 Photo entière',
                  'stk_s_square': '⬛ Carré',
                  'stk_s_round': '⭕ Rond',
                  'stk_making': '{wait} <b>Traitement en cours...</b>',
                  'stk_done': '{done} <b>Votre sticker est prêt</b> @{bot}\n'
                              '\n'
                              "<b>💡 Pour l'ajouter à votre propre pack de stickers, appuyez sur « En fichier "
                              '» et envoyez-le à @Stickers.</b>',
                  'stk_b_file': '📎 En fichier (pour @Stickers)',
                  'stk_b_again': 'Nouveau sticker',
                  'stk_big': '{cross} <b>Cette photo dépasse 20 Mo. Veuillez en envoyer une plus légère.</b>',
                  'stk_limit': '{cross} <b>Vous avez atteint la limite du jour : {limit} stickers. Réessayez '
                               'demain.</b>',
                  'stk_fail': '{cross} <b>Impossible de créer le sticker. Essayez une autre photo.</b>',
                  'svc_cut': 'Découpe audio 🎧',
                  'cut_intro': '{cut_tv} <b>Découpe audio | Sonnerie</b>\n'
                               '\n'
                               '<b>Envoyez un MP3, un fichier audio ou un message vocal et je découpe la '
                               'partie de votre choix.</b>\n'
                               '\n'
                               "<b>Jusqu'à {mb} Mo et {mins} minutes.</b>",
                  'cut_len': ' (durée {t})',
                  'cut_ask': '{ok} <b>Fichier reçu{len}.</b>\n'
                             '\n'
                             '{pen} <b>Envoyez la partie à découper (de - à) :</b>\n'
                             '<b>Exemple : 0:10-0:40 ou 10-40</b>\n'
                             '<b>Un seul nombre (par exemple 30) découpe les 30 premières secondes.</b>',
                  'cut_bad': '{cross} <b>Format non valide. Écrivez par exemple : 0:10-0:40 ou 10-40</b>',
                  'cut_order': "{cross} <b>La fin doit être après le début, d'au moins 1 seconde.</b>",
                  'cut_out': '{cross} <b>La fin dépasse la durée du fichier ({t}). Réessayez.</b>',
                  'cut_maxlen': '{cross} <b>La partie découpée ne peut pas dépasser {mins} minutes.</b>',
                  'cut_big': '{cross} <b>Ce fichier dépasse {mb} Mo. Veuillez en envoyer un plus léger.</b>',
                  'cut_long': '{cross} <b>La durée maximale est de {mins} minutes.</b>',
                  'cut_making': '{wait} <b>Découpe en cours...</b>',
                  'cut_done': '{done} <b>Votre extrait est prêt</b> ({a} – {b}) @{bot}',
                  'cut_b_more': '✂️ Découper une autre partie',
                  'cut_b_ios': '📱 Sonnerie iPhone (.m4r)',
                  'cut_b_again': 'Nouveau fichier',
                  'cut_limit': '{cross} <b>Vous avez atteint la limite du jour : {limit} découpes. Réessayez '
                               'demain.</b>',
                  'cut_fail': "{cross} <b>Impossible de découper l'audio. Veuillez renvoyer le fichier.</b>",
                  'faq_title': "{faq_tv} <b>Centre d'aide (FAQ)</b>\n\n<b>Choisissez un sujet :</b>",
                  'faq_try': '▶️ Essayer',
                  'faq_list': '⬅ Retour à la liste',
                  'faq_l_dl': '📥 Téléchargements',
                  'faq_l_v2a': '🎬 Vidéo → MP3',
                  'faq_l_ads': '📢 Publicité',
                  'faq_l_pdf': '🖼 Photo → PDF',
                  'faq_l_fancy': '✨ Texte stylisé',
                  'faq_l_vm': '🎙 Voix ⇄ MP3',
                  'faq_l_cut': '✂️ Découpe audio',
                  'faq_l_qr': '📺 QR code',
                  'faq_l_stk': '🏷 Stickers',
                  'faq_l_gift': '🎁 Cadeau et limite',
                  'faq_l_inv': '👥 Inviter des amis',
                  'faq_l_add': '➕ Ajouter le bot',
                  'faq_l_help': '❗ Problèmes',
                  'faq_a_dl': '{dl_ic} <b>Comment télécharger des vidéos ?</b>\n'
                              '\n'
                              '{n1} <b>Envoyez directement le lien au bot.</b>\n'
                              '{n2} <b>Le bot le télécharge et vous le renvoie.</b>\n'
                              '\n'
                              '{ok} <b>Pris en charge : TikTok, Instagram, YouTube (vidéos classiques et '
                              'Shorts), Twitter (X), Facebook, Reddit, Twitch, Vimeo, SoundCloud, Threads et '
                              "bien d'autres.</b>\n"
                              '\n'
                              '{dl_ic} <b>{dl} téléchargements par jour sont gratuits (le cadeau du jour en '
                              "ajoute d'autres).</b>\n"
                              '{warn} <b>Les fichiers de plus de 50 Mo ne peuvent pas être envoyés à cause '
                              'de la limite de Telegram.</b>',
                  'faq_a_v2a': '{v2a_ic} <b>Vidéo en MP3</b>\n'
                               '\n'
                               "{n1} <b>Envoyez n'importe quelle vidéo de votre téléphone au bot.</b>\n"
                               '{n2} <b>Le bot la convertit en fichier audio MP3 et vous le renvoie.</b>',
                  'faq_a_ads': '{ads_ic} <b>Comment faire de la publicité ?</b>\n'
                               '\n'
                               '{n1} <b>Appuyez sur « Publicité et promotion » dans le menu principal.</b>\n'
                               '{n2} <b>Envoyez la publication que vous souhaitez promouvoir.</b>\n'
                               "{n3} <b>Consultez les tarifs, indiquez à l'administrateur l'offre souhaitée "
                               'et ouvrez les moyens de paiement.</b>\n'
                               "{n4} <b>Après le paiement, envoyez une capture d'écran du paiement.</b>\n"
                               '\n'
                               '{clip} <b>« Mes annonces » affiche le statut de vos annonces.</b>',
                  'faq_a_pdf': '{photo} <b>Photo en PDF</b>\n'
                               '\n'
                               '{n1} <b>Appuyez sur « Photo ➝ PDF ».</b>\n'
                               "{n2} <b>Envoyez vos photos (jusqu'à {pdf_photos}).</b>\n"
                               '{n3} <b>Une fois terminé, choisissez la qualité :</b>\n'
                               "<b>• Qualité originale : la photo telle quelle (captures d'écran et images "
                               'en couleur)</b>\n'
                               '<b>• Scan : noir et blanc net comme avec un scanner (photos de documents et '
                               'de livres)</b>\n'
                               '\n'
                               '{cal} <b>Vous pouvez créer {pdf_daily} PDF par jour.</b>',
                  'faq_a_fancy': '{pen} <b>Texte stylisé</b>\n'
                                 '\n'
                                 '{n1} <b>Appuyez sur « Texte stylisé ».</b>\n'
                                 "{n2} <b>Envoyez votre nom ou votre texte en lettres latines (jusqu'à "
                                 '{fancy_max} caractères).</b>\n'
                                 '{n3} <b>Le bot le décore dans de nombreux styles. Copiez celui que vous '
                                 'aimez.</b>\n'
                                 '\n'
                                 '{bulb} <b>Pratique pour les noms, les bios et les publications '
                                 'Telegram.</b>',
                  'faq_a_vm': '{mic1} <b>Voix ⇄ MP3</b>\n'
                              '\n'
                              '{hp} <b>Envoyez un MP3 ou un fichier audio ➝ il devient un message '
                              'vocal.</b>\n'
                              '{mic1} <b>Envoyez un message vocal ➝ il devient un MP3 ; le bot demande un '
                              'nom (/rnd pour un nom aléatoire, /cancel pour annuler).</b>\n'
                              '\n'
                              "<b>Jusqu'à {mb} Mo et {mins} minutes, {vm_daily} conversions par jour.</b>",
                  'faq_a_cut': '{cut_btn} <b>Découpe audio (sonnerie)</b>\n'
                               '\n'
                               '{n1} <b>Envoyez un MP3, un fichier audio ou un message vocal.</b>\n'
                               '{n2} <b>Écrivez la partie à découper : 0:10-0:40 ou 10-40 (un seul nombre '
                               'découpe depuis le début).</b>\n'
                               '{n3} <b>Vous recevez la partie découpée, avec un bouton sonnerie iPhone '
                               "(.m4r) pour les extraits allant jusqu'à 40 secondes.</b>\n"
                               '\n'
                               "<b>Jusqu'à {mb} Mo et {mins} minutes, {cut_daily} découpes par jour.</b>",
                  'faq_a_qr': '{qr_tv} <b>Générateur de QR code</b>\n'
                              '\n'
                              '{n1} <b>Choisissez le type : lien ou texte, Wi-Fi, numéro de téléphone, '
                              'WhatsApp ou Telegram.</b>\n'
                              '{n2} <b>Envoyez le contenu et choisissez une couleur.</b>\n'
                              "{n3} <b>Vous recevez l'image du QR code ; « En fichier » conserve la qualité "
                              'maximale.</b>\n'
                              '\n'
                              '{lock} <b>Les mots de passe Wi-Fi ne sont pas enregistrés.</b>\n'
                              "<b>Jusqu'à {qr_max} caractères, {qr_daily} QR codes par jour.</b>",
                  'faq_a_stk': '{art} <b>Photo en sticker</b>\n'
                               '\n'
                               '{n1} <b>Envoyez une photo.</b>\n'
                               '{n2} <b>Choisissez la forme : photo entière, carré ou rond.</b>\n'
                               "{n3} <b>Vous recevez le sticker. Pour l'ajouter à votre propre pack de "
                               'stickers, appuyez sur « En fichier » et envoyez-le à @Stickers.</b>\n'
                               '\n'
                               "<b>Jusqu'à {mb} Mo, {stk_daily} stickers par jour.</b>",
                  'faq_a_gift': '{gift} <b>Cadeau du jour et limite de téléchargements</b>\n'
                                '\n'
                                '{dl_ic} <b>{dl} téléchargements par jour sont gratuits ; la limite se '
                                'renouvelle chaque jour.</b>\n'
                                '{gift} <b>Appuyez sur « Cadeau du jour » chaque jour : vous recevez '
                                '+{gift_n} téléchargements supplémentaires.</b>\n'
                                '{fire} <b>Appuyez dessus {days} jours de suite et vous recevez +{streak} de '
                                'plus.</b>',
                  'faq_a_inv': '{inv_ic} <b>Invitez des amis et gagnez</b>\n'
                               '\n'
                               '{n1} <b>Appuyez sur « Inviter des amis » et partagez votre lien.</b>\n'
                               '{n2} <b>Les amis qui rejoignent avec votre lien sont comptés pour vous.</b>\n'
                               '{n3} <b>Les 3 meilleurs parrains de la semaine gagnent des prix.</b>\n'
                               '\n'
                               "{wait} <b>Le concours se termine le dimanche à 21h00 (heure d'Éthiopie), "
                               'puis une nouvelle semaine commence.</b>',
                  'faq_a_add': '{add_ic} <b>Ajouter le bot à un chat</b>\n'
                               '\n'
                               '<b>Appuyez sur « Ajouter le bot à un chat » dans le menu principal, puis '
                               'choisissez le groupe de votre choix.</b>',
                  'faq_a_help': '{faq_tv} <b>Quelque chose ne fonctionne pas ?</b>\n'
                                '\n'
                                '{dl_ic} <b>Si un téléchargement échoue :</b>\n'
                                '<b>• Vérifiez que le lien est complet et correct.</b>\n'
                                "<b>• Vérifiez que la vidéo n'est ni privée ni supprimée.</b>\n"
                                "<b>• Vérifiez que vous n'avez pas atteint la limite gratuite du jour "
                                '({dl}).</b>\n'
                                '<b>• Les fichiers de plus de 50 Mo ne peuvent pas être envoyés.</b>\n'
                                '<b>• Patientez un peu et réessayez.</b>\n'
                                '\n'
                                '<b>💎 Avantages Pro :</b>\n'
                                '<b>• Téléchargements YouTube</b>\n'
                                "<b>• Qualité jusqu'à 1080p (gratuit : jusqu'à 720p)</b>\n"
                                "<b>• Vidéo en MP3 (jusqu'à 100 Mo)</b>\n"
                                '<b>• Vidéos longues et fichiers volumineux</b>\n'
                                '<b>• Limites quotidiennes plus élevées</b>\n'
                                '\n'
                                '<b>Pour tous les détails, consultez la chaîne :</b>\n'
                                'https://t.me/Ads_poster1botChannel\n'
                                '\n'
                                '{chat} <b>Toujours bloqué ? Appuyez sur « Support et aide » et écrivez à '
                                "l'administrateur.</b>",
                  'vm_intro': '{mic1} <b>Voix ⇄ MP3</b> {hp} <b>| Voix</b> {mic2} <b>⇄ MP3</b>\n'
                              '\n'
                              '<b>Envoyez un fichier, le bot détecte le type :</b>\n'
                              '{mic1} <b>Message vocal ➝ fichier MP3</b>\n'
                              '\n'
                              "<b>Jusqu'à {mb} Mo et {mins} minutes.</b>\n"
                              '\n'
                              '{hp} {again}{mic1}',
                  'vm_name': '{ok} <b>Votre message vocal est reçu !</b>\n'
                             '\n'
                             '{pen} <b>Saisissez un nom pour le fichier MP3 :</b>\n'
                             '<b>ou appuyez sur « Nom aléatoire ».</b>',
                  'vm_making': '{wait} <b>Traitement en cours...</b>',
                  'vm_done_mp3': '{done} <b>Votre fichier MP3 est prêt</b> @{bot}\n\n{hp} {again}{mic1}',
                  'vm_done_voice': '{done} <b>Votre message vocal est prêt</b> @{bot}\n\n{hp} {again}{mic1}',
                  'vm_big': '{cross} <b>Le fichier dépasse {mb} Mo.</b>',
                  'vm_long': '{cross} <b>Il dure plus de {mins} minutes.</b>',
                  'vm_resbig': '{cross} <b>Cet audio est trop long : le résultat dépasserait 50 Mo (limite '
                               'de Telegram).</b>',
                  'vm_notaudio': '<b>Veuillez envoyer un fichier MP3 / audio ou un message vocal.</b>',
                  'vm_fail': '{cross} <b>Conversion impossible. Veuillez essayer un autre fichier.</b>',
                  'vm_limit': "{cross} <b>Vous l'avez utilisé {limit} fois aujourd'hui.</b>\n"
                              '\n'
                              "<b>Réessayez demain (après minuit, heure d'Éthiopie).</b>",
                  'vm_again': 'Nouveau fichier',
                  'vm_random': '🎲 Nom aléatoire',
                  'vm_cancel': 'Annuler',
                  'svc_fancy': 'Texte stylisé',
                  'f_intro': '{pen} <b>Texte stylisé</b>\n'
                             '\n'
                             '{art} <b>Embellissez votre nom :</b>\n'
                             '\n'
                             "<b>Saisissez votre nom ou n'importe quel texte en lettres latines.</b>\n"
                             "<b>Exemple : Mame ➝ 𝓜𝓪𝓶𝓮 · 𝐌𝐚𝐦𝐞 · мαмє · ᴍᴀᴍᴇ et bien d'autres....</b>\n"
                             '<b>Appuyez sur le style qui vous plaît pour le copier.</b> {hundred}',
                  'f_result': '{art} <b>Voici le résultat :</b>',
                  'f_tap': '{hundred} <b>Appuyez sur le style qui vous plaît pour le copier.</b>',
                  'f_nolatin': '<b>Les lettres amhariques ne changent pas ; seules des décorations sont '
                               'proposées pour elles.</b>',
                  'f_long': '<b>Ce texte est trop long. Veuillez rester sous {max} caractères.</b>',
                  'f_again': 'Nouveau texte',
                  'f_back': 'Retour aux autres services',
                  'svc_gift': 'Cadeau du jour',
                  'intro': '{photo} <b>Photo ➝</b> {pdf} <b>PDF</b>\n'
                           '\n'
                           "<b>Envoyez vos photos (jusqu'à {max}).</b>\n"
                           '<b>Pour une qualité optimale, envoyez-les en tant que fichier (document).</b>\n'
                           '<b>Une fois terminé, appuyez sur « Créer le PDF ».</b>',
                  'status': '{photo} <b>Photos reçues : {n} / {max}</b>\n'
                            '\n'
                            "<b>Vous pouvez en envoyer d'autres ou appuyer sur « Créer le PDF ».</b>",
                  'choose': '{pdf} <b>Choisissez le type de PDF :</b>\n'
                            '\n'
                            '{photo} <b>Qualité originale — les photos telles quelles</b>\n'
                            '{pdf} <b>Scan — noir et blanc, lumineux et net (pour les documents)</b>',
                  'making': '{wait} <b>Votre PDF est en cours de création...</b>',
                  'ready': '{done} <b>Votre PDF est prêt — {pages} pages</b>\n\n<b>@{bot}</b>',
                  'skipped': "\n<b>⚠️ {k} fichier(s) n'ont pas pu être lus (ignorés).</b>",
                  'cancelled': '{trash} <b>Annulé.</b>',
                  'too_many': '<b>⚠️ Le maximum est de {max} photos.</b>',
                  'too_big': '<b>⚠️ Ce fichier dépasse 20 Mo. Veuillez en envoyer un plus léger.</b>',
                  'only_photos': '<b>⚠️ Veuillez envoyer uniquement des photos.</b>',
                  'no_photos': "Envoyez d'abord quelques photos",
                  'expired': 'Session expirée, veuillez recommencer',
                  'limit': '<b>⛔ Vous avez atteint la limite du jour : {limit} PDF.</b>\n'
                           '\n'
                           "<b>Réessayez demain (réinitialisation à minuit, heure d'Éthiopie).</b>",
                  'fail': '<b>💔 Impossible de créer le PDF. Veuillez renvoyer les photos.</b>',
                  'b_done': 'Créer le PDF',
                  'b_undo': 'Retirer la dernière',
                  'b_clear': 'Tout effacer',
                  'b_cancel': 'Annuler',
                  'b_orig': 'Qualité originale',
                  'b_scan': 'Scan (N&B)',
                  'b_new': 'Nouveau PDF',
                  'b_share': 'Partager le bot 🚀',
                  'share_text': '🔥 Transformez vos photos en PDF et téléchargez des vidéos gratuitement ! '
                                'Essayez ce bot :',
                  'gift_new': '{gift} <b>Cadeau du jour</b>\n'
                              '\n'
                              "{ok} <b>Vous avez reçu +{amount} téléchargements supplémentaires aujourd'hui "
                              '!</b>\n'
                              '\n'
                              '<b>🔥 Série : jour {day} / {days}</b>\n'
                              '<b>Tous les {days} jours consécutifs, vous recevez +{bonus} de plus.</b>\n'
                              '\n'
                              "<b>📥 Aujourd'hui : {used} / {limit}</b>\n"
                              '<b>Revenez demain !</b>',
                  'gift_again': '{gift} <b>Cadeau du jour</b>\n'
                                '\n'
                                '<b>Vous avez déjà récupéré le cadeau du jour ✅</b>\n'
                                '\n'
                                '<b>🔥 Série : jour {day} / {days}</b>\n'
                                "<b>📥 Aujourd'hui : {used} / {limit}</b>\n"
                                '\n'
                                "<b>Revenez demain (après minuit, heure d'Éthiopie) !</b>"},
        'ads': {'intro': '[ad] <b>Faire de la publicité sur la chaîne @mame_posts</b>\n'
                         '\n'
                         '⏱ <b>Combien de temps votre annonce doit-elle rester sur la chaîne ?</b>\n'
                         '\n'
                         '[down] Choisissez ci-dessous',
                'pay_choose': '[card] <b>Choisissez un moyen de paiement</b>\n'
                              '\n'
                              '⏱ Durée : <b>{hours} heures</b>\n'
                              '[money] Prix : <b>{price}</b>\n'
                              '\n'
                              '[down] Choisissez ci-dessous',
                'pay_cbe': '[bank] <b>Commercial Bank of Ethiopia (CBE)</b>\n'
                           '<code>1000528274394</code>\n'
                           '\n'
                           'Mohammed Seid\n'
                           '\n'
                           '[money] Montant : <b>{price}</b>\n'
                           '\n'
                           "[cam] <b>Après le paiement, envoyez ici la capture d'écran du paiement.</b>",
                'pay_tele': '[tele] <b>TELEBIRR</b>\n'
                            '<code>+251963266849</code>\n'
                            '\n'
                            '[money] Montant : <b>{price}</b>\n'
                            '\n'
                            "[cam] <b>Après le paiement, envoyez ici la capture d'écran du paiement.</b>",
                'ask_post': "[ok] <b>Capture d'écran reçue !</b>\n"
                            '\n'
                            '[down] Envoyez maintenant la <b>publication</b> que vous souhaitez promouvoir '
                            '(texte, photo ou vidéo).',
                'ask_post_neg': '⏱ <b>12 heures — À négocier</b>\n'
                                '\n'
                                "Vous conviendrez du prix avec l'administrateur.\n"
                                '\n'
                                '[down] Envoyez la <b>publication</b> que vous souhaitez promouvoir (texte, '
                                'photo ou vidéo).',
                'received': '[ok] <b>Commande n° {n} reçue !</b>\n'
                            '\n'
                            "Veuillez patienter pendant que l'administrateur vérifie votre paiement et votre "
                            'publication. Nous vous communiquerons le résultat ici.',
                'received_neg': "[ok] <b>Commande n° {n} envoyée à l'administrateur !</b>\n"
                                '\n'
                                "L'administrateur vous contactera pour convenir du prix.",
                'scheduled': '[ok] <b>Votre annonce a été approuvée !</b>\n'
                             '\n'
                             "🗓 Elle sera publiée le : <b>{when}</b> (heure d'Éthiopie)\n"
                             '⏱ Durée : <b>{hours} heures</b>',
                'posted': '🎉 <b>Votre annonce est maintenant en ligne sur @mame_posts !</b>\n'
                          '\n'
                          '⏱ Durée : <b>{hours} heures</b>\n'
                          '🔗 {link}\n'
                          '\n'
                          'Merci !',
                'rejected': "❌ <b>La commande n° {n} n'a pas été approuvée.</b>\n"
                            '\n'
                            "Écrivez un message ici pour demander des précisions à l'administrateur.",
                'expired': '⏰ <b>La durée de votre annonce est terminée</b> (commande n° {n})\n'
                           '\n'
                           'Merci ! Pour refaire de la publicité, appuyez sur « Publicité et promotion » '
                           'dans le menu.',
                'cancelled': '❎ <b>Annulé.</b>',
                'bad_receipt': "❌ <b>Veuillez envoyer la capture d'écran du paiement sous forme de photo, ou "
                               'appuyez sur Annuler.</b>',
                'session': '⌛ Session expirée. Veuillez appuyer de nouveau sur « Publicité et promotion » '
                           'dans le menu.',
                'dur12': '12 heures — 400 ETB',
                'dur24': '24 heures — 500 ETB',
                'dur48': '48 heures — 700 ETB',
                'cbe': 'Commercial Bank (CBE)',
                'tele': 'TELEBIRR',
                'cancel': '❌ Annuler',
                'back': '⬅️ Retour',
                'txid_checking': '[wait] <b>Vérification de votre paiement...</b>',
                'txid_wait': '⏳ <b>Veuillez patienter, votre paiement est en cours de vérification.</b>',
                'scr_ok': '[ok] <b>Paiement reçu !</b>\n'
                          '\n'
                          '[down] Envoyez maintenant la <b>publication</b> que vous souhaitez promouvoir '
                          '(texte, photo ou vidéo).',
                'scr_notreceipt': '❌ <b>Ceci ne ressemble pas à un reçu de paiement.</b>\n'
                                  '\n'
                                  "Veuillez envoyer la capture d'écran du paiement. (Essais restants : "
                                  '{left})',
                'scr_wrong': '❌ <b>Le paiement ne semble pas avoir été effectué sur le bon compte.</b>\n'
                             '\n'
                             "Payez sur le compte indiqué ci-dessus et envoyez la capture d'écran. (Essais "
                             'restants : {left})',
                'scr_low': '❌ <b>Le montant payé est inférieur au prix.</b>\n'
                           '\n'
                           "Payez le montant total et envoyez la capture d'écran. (Essais restants : {left})",
                'scr_old': '❌ <b>Ce reçu est trop ancien.</b>\n'
                           '\n'
                           "Envoyez la capture d'écran du paiement que vous venez d'effectuer. (Essais "
                           'restants : {left})',
                'scr_dup': '❌ <b>Ce reçu a déjà été utilisé.</b>\n'
                           '\n'
                           "Si vous avez effectué un nouveau paiement, envoyez sa capture d'écran. (Essais "
                           'restants : {left})',
                'txid_blocked': "⛔ <b>Nous n'avons pas pu vérifier votre paiement.</b>\n"
                                '\n'
                                "Si vous avez bien payé, envoyez ici, dans le bot, la capture d'écran de "
                                "votre reçu et l'administrateur la vérifiera."},
        'x': {'share_btn': '🔗 Partager le bot 🚀',
              'share_text': 'Essayez ce super bot de téléchargement !🔥',
              'max_video': '⚠️ <b>Taille maximale de la vidéo : {mb} Mo</b>',
              'join_alert': "❌ Rejoignez d'abord les chaînes !",
              'join_fail': '⚠️ Impossible de vérifier votre abonnement à la chaîne.',
              'lang_na': 'Langue indisponible.',
              'placeholder': 'Envoyez un lien 🔗',
              'banned': '🚫 Vous êtes banni.',
              'none': 'aucun',
              'st_title': 'Mon statut et mes stats',
              'st_user': "Nom d'utilisateur",
              'st_msgs': 'Vos messages',
              'st_total': 'Utilisateurs du bot',
              'st_active': 'Activité : élevée',
              'today': "Aujourd'hui :",
              'audio_cap': 'Audio extrait (MP3)|Téléchargé avec',
              'cmds': ['Démarrer le bot',
                       'Menu principal',
                       'Voir mon statut',
                       'Tarifs publicitaires',
                       'Moyens de paiement',
                       'Inviter des amis et gagner',
                       'Aide et support',
                       "Centre d'aide (FAQ)",
                       'Passer Pro 💎']}},
 'hi': {'main': {'btn_add': 'बॉट को चैट में जोड़ें',
                 'btn_order': 'विज्ञापन और प्रचार',
                 'btn_price': 'कीमत और दरें',
                 'btn_payment': 'भुगतान का तरीका',
                 'btn_status': 'मेरी स्थिति और आँकड़े',
                 'btn_lang': 'Language | ቋንቋ',
                 'btn_support': 'सहायता और सपोर्ट',
                 'btn_back': 'मेनू पर वापस',
                 'done_msg': '✅ <b>हो गया! आपकी भाषा सेट हो गई।</b>',
                 'loading': '<tg-emoji emoji-id="5305254783542667121">⏳</tg-emoji> <b>लोड हो रहा है, कृपया '
                            'प्रतीक्षा करें...</b>',
                 'video_converted': '<tg-emoji emoji-id="5305534793935527938">🎵</tg-emoji> <b>निकाला गया '
                                    'ऑडियो</b>\n'
                                    '\n'
                                    '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>इसके द्वारा '
                                    'बदला गया:</b> @{bot_username} & @mame_posts',
                 'video_downloaded': '🚀 <b>इसके द्वारा डाउनलोड किया गया:</b> @{bot_username} & @mame_posts\n'
                                     '\n'
                                     '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>आनंद लें!</b>',
                 'size_limit': '⚠️ <b>फ़ाइल 50MB से बड़ी है! टेलीग्राम की सीमा पार हो गई।</b>',
                 'fail_download': '💔 <b>फ़ाइल डाउनलोड नहीं हो सकी! कृपया जाँचें कि लिंक सार्वजनिक है।</b>',
                 'photo_download': '📸 <b>फ़ोटो डाउनलोड हो गई</b>\n'
                                   '\n'
                                   '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>इसके द्वारा '
                                   'डाउनलोड किया गया:</b> @{bot_username}',
                 'welcome': '<b>बॉट की सेवाएँ:</b> <tg-emoji emoji-id="5305739801314501775">ℹ️</tg-emoji>\n'
                            '\n'
                            '<tg-emoji emoji-id="5260726538302660868">✅</tg-emoji> <b>सभी सोशल मीडिया से '
                            'बिना वॉटरमार्क वीडियो डाउनलोड करें,</b>\n'
                            '<tg-emoji emoji-id="5260726538302660868">✅</tg-emoji> <b>वीडियो को ऑडियो में '
                            'बदलें,</b>\n'
                            '<tg-emoji emoji-id="5321004106494526877">🎤</tg-emoji> <b>वॉइस ⇄ MP3</b>\n'
                            '<tg-emoji emoji-id="5257974976094412956">🖼</tg-emoji> <b>फ़ोटो ➝ PDF</b>\n'
                            '<tg-emoji emoji-id="5884290437459480896">📸</tg-emoji> <b>QR कोड बनाएँ</b>\n'
                            '<tg-emoji emoji-id="5305789043114549850">✍️</tg-emoji> <b>फैंसी टेक्स्ट</b>\n'
                            '<tg-emoji emoji-id="5039789890133296083">💰</tg-emoji> <b>साप्ताहिक '
                            'प्रतियोगिताएँ और इनाम,</b>\n'
                            '<tg-emoji emoji-id="5041975203853239332">🎁</tg-emoji> <b>रोज़ के उपहार।</b>\n'
                            '\n'
                            '<b>और भी कई सेवाएँ।</b> <tg-emoji emoji-id="5199785165735367039">⚡️</tg-emoji>',
                 'price': '<tg-emoji emoji-id="5447458260200214425">💰</tg-emoji> <b>विज्ञापन की दरें</b>\n'
                          '\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 12 घंटे — <b>बातचीत से तय, '
                          'ETB</b>\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 24 घंटे — <b>500 ETB</b>\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 48 घंटे — <b>700 ETB</b>\n'
                          '\n'
                          'अपना प्लान चुनें और भुगतान के तरीके पर जाएँ <tg-emoji '
                          'emoji-id="5463249828450424568">🤝</tg-emoji>',
                 'order': '<tg-emoji emoji-id="5197304993920616826">📢</tg-emoji> <b>@mame_posts चैनल पर '
                          'विज्ञापन देने के लिए</b>\n'
                          '\n'
                          '<tg-emoji emoji-id="5305634553140912174">👇</tg-emoji> नीचे अपना प्रचार पोस्ट '
                          'भेजें और हमारी दरें देखें <tg-emoji emoji-id="5305739801314501775">ℹ️</tg-emoji>',
                 'payment': '<tg-emoji emoji-id="5186349709169525403">💳</tg-emoji> <b>भुगतान का तरीका</b>\n'
                            '\n'
                            '<tg-emoji emoji-id="5961054379350955385">🏦</tg-emoji> <b>Commercial Bank of '
                            'Ethiopia (CBE)</b>\n'
                            '<code>1000528274394</code>\n'
                            '\n'
                            'Mohammed Seid\n'
                            '\n'
                            '<tg-emoji emoji-id="5960632377339285724">📱</tg-emoji> <b>TELEBIRR</b>\n'
                            '<code>+251963266849</code>\n'
                            '\n'
                            '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>भुगतान के बाद रसीद का '
                            'स्क्रीनशॉट भेजें!</b>',
                 'support': '<tg-emoji emoji-id="5305545479814161889">💬</tg-emoji> <b>सहायता और डाउनलोडर '
                            'मदद</b>\n'
                            '\n'
                            '<tg-emoji emoji-id="5305655375142364109">📺</tg-emoji> <b>वीडियो/फ़ोटो डाउनलोड '
                            'करने के लिए:</b> TikTok, Instagram, Facebook, Reddit, Twitch, Vimeo, '
                            'SoundCloud, Threads आदि के लिंक भेजें।\n'
                            '\n'
                            '<tg-emoji emoji-id="5305289658677108341">📹</tg-emoji> <b>वीडियो से ऑडियो:</b> '
                            'MP3 पाने के लिए कोई भी वीडियो भेजें।\n'
                            '\n'
                            '<tg-emoji emoji-id="5949327894567195412">👩\u200d💻</tg-emoji> एडमिन तक पहुँचने '
                            'के लिए आप यहाँ संदेश लिख सकते हैं।',
                 'msg_received': '✅ संदेश मिल गया। ज़रूरत हुई तो एडमिन जवाब देगा।',
                 'joined_ok': '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>आप चैनल से जुड़ गए '
                              'हैं।</b>\n'
                              '\n'
                              'कृपया अपना लिंक फिर से भेजें।',
                 'tg_limit': '⚠️ <b>टेलीग्राम बॉट 20MB से बड़े वीडियो डाउनलोड नहीं कर सकते।</b>',
                 'limit_reached': '⛔ <b>आपने आज की सीमा ({limit} डाउनलोड/रूपांतरण) पूरी कर ली है।</b>\n'
                                  '\n'
                                  'कल फिर कोशिश करें (इथियोपिया के समय के अनुसार आधी रात को रीसेट होती है)।',
                 'btn_invite': 'दोस्तों को बुलाएँ',
                 'btn_myads': '📋 मेरे विज्ञापन',
                 'btn_services': 'अन्य सेवाएँ',
                 'btn_gift': 'रोज़ का उपहार',
                 'btn_cancel': 'रद्द करें',
                 'btn_pdf': 'फ़ोटो ➝ PDF',
                 'joined_pdf': '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>आप चैनल से जुड़ गए '
                               'हैं।</b>\n'
                               '\n'
                               '<b>फ़ोटो ➝ PDF फिर से दबाएँ, या यदि फ़ोटो भेज चुके हैं तो «PDF बनाएँ» '
                               'दबाएँ।</b>',
                 'price_users': '👥 <b>{n}+ उपयोगकर्ता</b> पहले से इस बॉट का उपयोग कर रहे हैं'},
        'force': ('<tg-emoji emoji-id="6034962180875490251">🔒</tg-emoji> <b>बॉट का उपयोग करने के लिए नीचे '
                  'दिए चैनलों से जुड़ना ज़रूरी है!</b>\n'
                  '\n'
                  '1️⃣ <tg-emoji emoji-id="5267442591548320083">📢</tg-emoji> <b>«चैनल जॉइन करें» दबाएँ:</b>\n'
                  '2️⃣ <tg-emoji emoji-id="5305749202997911340">✅</tg-emoji> <b>«मैंने जॉइन कर लिया» दबाएँ '
                  'और अपना लिंक फिर से भेजें!</b>',
                  'चैनल जॉइन करें',
                  'मैंने जॉइन कर लिया'),
        'usage': ('आज का उपयोग', '{n} दिन बाकी', '💎 ज़्यादा सीमा चाहिए? /pro'),
        'faq': 'सहायता केंद्र',
        'yt': '▶️ <b>YouTube डाउनलोड केवल Pro सदस्यों के लिए हैं।</b>\n\n💎 Pro बनने के लिए नीचे दबाएँ।',
        'long': '⏱ <b>यह वीडियो {mins} मिनट से लंबा है।</b> कृपया छोटा वीडियो आज़माएँ।',
        'unsup': '⚠️ <b>क्षमा करें, यह लिंक समर्थित नहीं है।</b>\n'
                 '\n'
                 'बॉट केवल समर्थित साइटों जैसे TikTok, Instagram, YouTube, Facebook, Twitter (X) और Vimeo के '
                 'वीडियो डाउनलोड करता है।\n'
                 '\n'
                 '❓ अधिक मदद के लिए सहायता केंद्र दबाएँ।',
        'dlx': {'checking': '🔎 <b>लिंक जाँचा जा रहा है...</b>',
                'pick': '🎬 <b>{title}</b>\n'
                        '⏱ {dur}\n'
                        '\n'
                        '<b>क्वालिटी चुनें 👇</b>\n'
                        '<i>अगर फ़ाइल {cap} से बड़ी हुई तो क्वालिटी अपने आप घटा दी जाएगी।</i>',
                'yt_pro': '▶️ <b>YouTube डाउनलोड केवल Pro सदस्यों के लिए हैं।</b>\n'
                          '\n'
                          '💎 Pro: HD क्वालिटी, लंबे वीडियो और ज़्यादा दैनिक सीमा।',
                'yt_fail': '⚠️ <b>YouTube अभी उपलब्ध नहीं है।</b>\n'
                           '\n'
                           'कृपया बाद में फिर कोशिश करें। (आपकी दैनिक सीमा से कुछ नहीं घटा)',
                'live': '⚠️ <b>लाइव स्ट्रीम डाउनलोड नहीं हो सकती।</b>',
                'too_long': '⚠️ <b>यह वीडियो {mins} मिनट से लंबा है और डाउनलोड नहीं हो सकता।</b>',
                'expired': '⏳ समय समाप्त। कृपया लिंक फिर से भेजें।',
                'busy': '⏳ पहले से चल रहा है, कृपया प्रतीक्षा करें।',
                'lock': '🔒 {h}p से ऊपर की क्वालिटी केवल Pro सदस्यों के लिए है।',
                'lock_msg': '💎 <b>HD क्वालिटी Pro सदस्यों के लिए है।</b>',
                'lock_btn': '🔒 {h}p · Pro',
                'down': 'ℹ️ <b>फ़ाइल {cap} से बड़ी थी, इसलिए क्वालिटी घटाकर {h}p कर दी गई।</b>',
                'too_big': '⚠️ <b>फ़ाइल {cap} से बड़ी है और भेजी नहीं जा सकती।</b>\n'
                           '\n'
                           'कम क्वालिटी या MP3 चुनें।',
                'no_subs': 'ℹ️ इस भाषा के लिए सबटाइटल नहीं मिले।',
                'thumb_fail': '⚠️ थंबनेल नहीं मिल सका।',
                'mp3': '🎵 MP3',
                'thumb': '🖼 थंबनेल',
                'cancel': '❌ रद्द करें',
                'auto': 'ऑटो'},
        'growth': {'invite': '{gift} <b>दोस्तों को बुलाएँ — इनाम जीतें!</b>\n'
                             '\n'
                             '<b>अपने लिंक से दोस्तों को बुलाएँ। हफ़्ते के शीर्ष 3 लोग जीतते हैं:</b>\n'
                             '\n'
                             '{gold} <b>पहला — {p1}</b>\n'
                             '{silver} <b>दूसरा — {p2}</b>\n'
                             '{bronze} <b>तीसरा — {p3}</b>\n'
                             '<b>चौथा और पाँचवाँ — 1 दिन का 💎 Pro उपहार</b>\n'
                             '\n'
                             '💎 <a href="https://t.me/Ads_poster1botChannel/15">Pro के फ़ायदे</a>\n'
                             '\n'
                             '{linkp} <b>आपका लिंक:</b>\n'
                             '<code>{link}</code>\n'
                             '\n'
                             '{users} <b>बुलाए गए दोस्त: {total} (इस हफ़्ते: {week})</b>\n'
                             '\n'
                             '{trophy} <b>इस हफ़्ते के शीर्ष {top}</b>\n'
                             '\n'
                             '{board}\n'
                             '\n'
                             '{pin} <b>आपकी रैंक: {myrank}</b>\n'
                             '{hourglass} <b>प्रतियोगिता रविवार रात 9:00 बजे खत्म होगी (बचा समय: {left})</b>',
                   'empty': '<b>अभी तक किसी ने किसी को नहीं बुलाया — पहले आप बनें! 🚀</b>',
                   'rank': '#{r}',
                   'people': '{n} दोस्त',
                   'left': '{d} दिन {h} घं',
                   'card': '{n} ETB कार्ड',
                   'pro_gift': '+ {d} दिन 💎 Pro',
                   'share_btn': '📤 मेरा लिंक शेयर करें',
                   'share_text': '🔥 कोई भी वीडियो मुफ़्त डाउनलोड करें! यह बॉट आज़माएँ:',
                   'joined': '🎉 <b>आपके लिंक से एक नया दोस्त जुड़ा!</b>\n'
                             '<b>{who}</b>\n'
                             '\n'
                             '<b>👥 कुल बुलाए गए: {total}</b>',
                   'ann_title': '{trophy} <b>इस हफ़्ते के विजेता!</b>',
                   'ann_new': '🚀 <b>नया हफ़्ता शुरू हो गया! दोस्तों को बुलाएँ और जीतें।</b>',
                   'invite_btn': '🎁 दोस्तों को बुलाएँ',
                   'myads_title': '📋 <b>मेरे विज्ञापन</b>',
                   'myads_none': '<b>आपके कोई विज्ञापन नहीं हैं।</b>',
                   'again': '🔄 फिर से ऑर्डर करें',
                   'st': {'pending': '⏳ एडमिन की प्रतीक्षा',
                          'scheduled': '🗓 निर्धारित: {t}',
                          'posted': '🟢 {t} तक लाइव',
                          'expired': '✔️ समाप्त',
                          'removed': '✔️ समाप्त',
                          'rejected': '❌ अस्वीकृत',
                          'cancelled': '❌ रद्द'},
                   'hours': 'घं'},
        'pro_support': '🆘 <b>भुगतान सहायता</b>\n'
                       '\n'
                       'अगर कुछ गड़बड़ हुई या आपने जिसके लिए भुगतान किया वह नहीं मिला, तो एडमिन को यह '
                       'भेजें:\n'
                       '• Stars की मात्रा और तारीख\n'
                       '• आपकी Telegram ID: <code>{uid}</code>\n'
                       '\n'
                       'हम समस्या ठीक करेंगे या पैसे वापस करेंगे।',
        'pro_refund': '↩️ <b>आपका भुगतान वापस कर दिया गया।</b> Pro हटा दिया गया।',
        'pro': {'info': '{e_gem} <b>Pro लें</b>\n'
                        '\n'
                        '<b>Pro के फ़ायदे:</b>\n'
                        '{lines}\n'
                        '\n'
                        '{status}\n'
                        '\n'
                        'एक प्लान चुनें 👇',
                'l_dl': '{e_dl} रोज़ {n} डाउनलोड',
                'l_yt': '▶️ YouTube डाउनलोड',
                'l_hd': '{e_hd} {hd}p तक HD वीडियो',
                'l_long': '⏱ {mins} मिनट तक के वीडियो ({gb} GB तक)',
                'l_v2a': '🎞➝{e_audio} {mb}MB तक वीडियो से ऑडियो',
                'l_vm': '{e_audio} {mins} मिनट तक वॉइस ⇄ MP3',
                'l_vm_big': '{e_audio} {mins} मिनट और {mb}MB तक वॉइस ⇄ MP3',
                'l_pdf': '{e_pdf} {photos} फ़ोटो तक फ़ोटो ➝ PDF',
                'l_qr': '{e_tools} रोज़ {n} QR कोड',
                'l_stk': '{e_tools} रोज़ {n} फ़ोटो ➝ स्टिकर',
                'l_cut': '{e_tools} असीमित ऑडियो कटिंग',
                'l_prio': '{e_bolt} प्राथमिकता वाले तेज़ डाउनलोड',
                'active': '{e_ok} <b>आप Pro हैं</b> — <b>{date}</b> तक',
                'free': '🆓 आप मुफ़्त प्लान पर हैं।',
                'btn_star': '{days} दिन · {n} Stars',
                'btn_man': '{days} दिन · {n} ETB',
                'btn_back': '⬅️ वापस',
                'btn_cancel': '❌ रद्द करें',
                'inv_title': 'Pro — {days} दिन',
                'inv_desc': '{days} दिन के लिए ज़्यादा दैनिक सीमा, HD वीडियो और लंबा ऑडियो।',
                'man': '🏦 <b>मैन्युअल भुगतान — {days} दिन ({n} ETB)</b>\n'
                       '\n'
                       '🏦 <b>Commercial Bank of Ethiopia (CBE)</b>\n'
                       '<code>{cbe}</code>\n'
                       '{name}\n'
                       '\n'
                       '📱 <b>Telebirr</b>\n'
                       '<code>{tele}</code>\n'
                       '\n'
                       '✅ भुगतान के बाद <b>रसीद का स्क्रीनशॉट यहाँ भेजें।</b>\n'
                       'पुष्टि होते ही Pro चालू हो जाएगा।',
                'man_wait': '✅ रसीद मिल गई। हम जल्द पुष्टि करके Pro चालू करेंगे — आपको संदेश मिलेगा।',
                'granted': '🎉 <b>Pro चालू हो गया!</b> <b>{date}</b> तक आनंद लें। /status देखें।',
                'rejected': '❌ हम आपके भुगतान की पुष्टि नहीं कर सके। अगर यह गलती है तो /help का उपयोग करें।',
                'cancelled': 'रद्द किया गया।'},
        'pro_exp': ('⏳ <b>आपका Pro {n} दिन में ({date}) खत्म हो रहा है।</b>\n'
                    '\n'
                    'अभी नवीनीकरण करें — दिन आपकी मौजूदा अंतिम तारीख में जुड़ जाएँगे।',
                    '⌛ <b>आपका Pro खत्म हो गया है।</b>\n'
                    '\n'
                    'HD क्वालिटी और ज़्यादा सीमा फिर पाने के लिए नीचे नवीनीकरण करें।'),
        'tools': {'svc_title': '{svc} <b>अन्य सेवाएँ</b>\n\n<b>एक सेवा चुनें:</b>',
                  'svc_pdf': 'फ़ोटो ➝ PDF',
                  'svc_vm': 'वॉइस ⇄ MP3',
                  'svc_qr': 'QR कोड मेकर',
                  'qr_title': '{qr_tv} <b>QR कोड मेकर</b>\n\n<b>QR का प्रकार चुनें:</b>',
                  'qr_t_link': '🔗 लिंक या टेक्स्ट',
                  'qr_t_wifi': '📶 Wi-Fi',
                  'qr_t_phone': '📞 फ़ोन नंबर',
                  'qr_t_wa': '💬 WhatsApp',
                  'qr_t_tg': '✈️ Telegram',
                  'qr_ask_link': '{pen} <b>कोई लिंक या टेक्स्ट भेजें:</b>\n\n<b>अधिकतम {max} अक्षर।</b>',
                  'qr_ask_wifi': '{pen} <b>Wi-Fi का नाम (SSID) भेजें:</b>',
                  'qr_ask_pass': '{pen} <b>Wi-Fi का पासवर्ड भेजें:</b>\n'
                                 '\n'
                                 '<b>खुले नेटवर्क के लिए - भेजें</b>\n'
                                 '<b>🔒 पासवर्ड सेव नहीं किया जाता, और बॉट आपका संदेश हटा देता है।</b>',
                  'qr_ask_phone': '{pen} <b>फ़ोन नंबर भेजें:</b>\n\n<b>उदाहरण: +251911234567</b>',
                  'qr_ask_wa': '{pen} <b>WhatsApp नंबर भेजें:</b>\n'
                               '\n'
                               '<b>उदाहरण: +251911234567 या 0911234567</b>',
                  'qr_ask_tg': '{pen} <b>Telegram @username या t.me लिंक भेजें:</b>\n'
                               '\n'
                               '<b>उदाहरण: @mame_posts</b>',
                  'qr_long': '{cross} <b>यह टेक्स्ट बहुत लंबा है। अधिकतम {max} अक्षर हो सकते हैं।</b>',
                  'qr_bad_wifi': '{cross} <b>नाम खाली है या 32 अक्षरों से लंबा है।</b>',
                  'qr_bad_pass': '{cross} <b>पासवर्ड 8 से 63 अक्षरों का होना चाहिए (खुले नेटवर्क के लिए - '
                                 'भेजें)।</b>',
                  'qr_bad_phone': '{cross} <b>यह मान्य फ़ोन नंबर नहीं है। फिर से कोशिश करें।</b>',
                  'qr_bad_tg': '{cross} <b>यह मान्य @username या t.me लिंक नहीं है। फिर से कोशिश करें।</b>',
                  'qr_color': '{art} <b>QR का रंग चुनें:</b>',
                  'qr_c_k': '⚫ काला',
                  'qr_c_b': '🔵 नीला',
                  'qr_c_g': '🟢 हरा',
                  'qr_c_r': '🔴 लाल',
                  'qr_making': '{wait} <b>काम हो रहा है...</b>',
                  'qr_done': '{done} <b>आपका QR कोड तैयार है</b> @{bot}\n'
                             '\n'
                             '<b>⚠️ स्कैन करने से पहले लिंक जाँच लें।</b>',
                  'qr_b_file': '📎 फ़ाइल के रूप में (क्वालिटी बनी रहती है)',
                  'qr_b_again': 'नया QR',
                  'qr_limit': '{cross} <b>आप आज की {limit} QR कोड की सीमा पूरी कर चुके हैं। कल फिर कोशिश '
                              'करें।</b>',
                  'qr_fail': '{cross} <b>QR कोड नहीं बन सका। कृपया फिर से कोशिश करें।</b>',
                  'svc_stk': 'फ़ोटो ➝ स्टिकर',
                  'stk_intro': '{art} <b>फ़ोटो ➝ स्टिकर</b>\n'
                               '\n'
                               '<b>एक फ़ोटो भेजें, मैं उसे स्टिकर (512px WebP) बना दूँगा।</b>\n'
                               '\n'
                               '<b>फ़ोटो 20MB से छोटी होनी चाहिए।</b>',
                  'stk_style': '{art} <b>स्टिकर का आकार चुनें:</b>',
                  'stk_s_full': '🖼 पूरी फ़ोटो',
                  'stk_s_square': '⬛ चौकोर',
                  'stk_s_round': '⭕ गोल',
                  'stk_making': '{wait} <b>काम हो रहा है...</b>',
                  'stk_done': '{done} <b>आपका स्टिकर तैयार है</b> @{bot}\n'
                              '\n'
                              '<b>💡 इसे अपने स्टिकर पैक में जोड़ने के लिए “फ़ाइल के रूप में” दबाएँ और इसे '
                              '@Stickers को भेजें।</b>',
                  'stk_b_file': '📎 फ़ाइल के रूप में (@Stickers के लिए)',
                  'stk_b_again': 'नया स्टिकर',
                  'stk_big': '{cross} <b>यह फ़ोटो 20MB से बड़ी है। कृपया छोटी फ़ोटो भेजें।</b>',
                  'stk_limit': '{cross} <b>आप आज की {limit} स्टिकर की सीमा पूरी कर चुके हैं। कल फिर कोशिश '
                               'करें।</b>',
                  'stk_fail': '{cross} <b>स्टिकर नहीं बन सका। कोई दूसरी फ़ोटो आज़माएँ।</b>',
                  'svc_cut': 'ऑडियो कटर 🎧',
                  'cut_intro': '{cut_tv} <b>ऑडियो कटर | रिंगटोन</b>\n'
                               '\n'
                               '<b>MP3, ऑडियो फ़ाइल या वॉइस संदेश भेजें, मैं आपका चुना हुआ हिस्सा काट '
                               'दूँगा।</b>\n'
                               '\n'
                               '<b>अधिकतम {mb}MB और {mins} मिनट।</b>',
                  'cut_len': ' (अवधि {t})',
                  'cut_ask': '{ok} <b>आपकी फ़ाइल मिल गई{len}।</b>\n'
                             '\n'
                             '{pen} <b>काटने वाला हिस्सा भेजें (शुरू - अंत):</b>\n'
                             '<b>उदाहरण: 0:10-0:40 या 10-40</b>\n'
                             '<b>सिर्फ़ एक संख्या (जैसे 30) लिखने पर पहले 30 सेकंड कटते हैं।</b>',
                  'cut_bad': '{cross} <b>यह मान्य नहीं है। इस तरह लिखें: 0:10-0:40 या 10-40</b>',
                  'cut_order': '{cross} <b>अंत का समय शुरू के बाद होना चाहिए, कम से कम 1 सेकंड।</b>',
                  'cut_out': '{cross} <b>अंत का समय फ़ाइल की अवधि ({t}) से बाहर है। फिर से कोशिश करें।</b>',
                  'cut_maxlen': '{cross} <b>काटा गया हिस्सा अधिकतम {mins} मिनट का हो सकता है।</b>',
                  'cut_big': '{cross} <b>यह फ़ाइल {mb}MB से बड़ी है। कृपया छोटी फ़ाइल भेजें।</b>',
                  'cut_long': '{cross} <b>अधिकतम अवधि {mins} मिनट है।</b>',
                  'cut_making': '{wait} <b>काटा जा रहा है...</b>',
                  'cut_done': '{done} <b>आपका कटा हुआ हिस्सा तैयार है</b> ({a} – {b}) @{bot}',
                  'cut_b_more': '✂️ एक और हिस्सा काटें',
                  'cut_b_ios': '📱 iPhone रिंगटोन (.m4r)',
                  'cut_b_again': 'नई फ़ाइल',
                  'cut_limit': '{cross} <b>आप आज की {limit} कटिंग की सीमा पूरी कर चुके हैं। कल फिर कोशिश '
                               'करें।</b>',
                  'cut_fail': '{cross} <b>ऑडियो नहीं कट सका। कृपया फ़ाइल फिर से भेजें।</b>',
                  'faq_title': '{faq_tv} <b>सहायता केंद्र (FAQ)</b>\n\n<b>कोई विषय चुनें:</b>',
                  'faq_try': '▶️ आज़माएँ',
                  'faq_list': '⬅ सूची पर वापस',
                  'faq_l_dl': '📥 डाउनलोड',
                  'faq_l_v2a': '🎬 वीडियो → MP3',
                  'faq_l_ads': '📢 विज्ञापन',
                  'faq_l_pdf': '🖼 फ़ोटो → PDF',
                  'faq_l_fancy': '✨ फैंसी टेक्स्ट',
                  'faq_l_vm': '🎙 वॉइस ⇄ MP3',
                  'faq_l_cut': '✂️ ऑडियो कटर',
                  'faq_l_qr': '📺 QR कोड',
                  'faq_l_stk': '🏷 स्टिकर',
                  'faq_l_gift': '🎁 उपहार और सीमा',
                  'faq_l_inv': '👥 दोस्तों को बुलाएँ',
                  'faq_l_add': '➕ बॉट जोड़ें',
                  'faq_l_help': '❗ समस्याएँ',
                  'faq_a_dl': '{dl_ic} <b>वीडियो कैसे डाउनलोड करें?</b>\n'
                              '\n'
                              '{n1} <b>लिंक सीधे बॉट को भेजें।</b>\n'
                              '{n2} <b>बॉट उसे डाउनलोड करके आपको वापस भेज देगा।</b>\n'
                              '\n'
                              '{ok} <b>समर्थित: TikTok, Instagram, YouTube (Full और Shorts), Twitter (X), '
                              'Facebook, Reddit, Twitch, Vimeo, SoundCloud, Threads और अन्य।</b>\n'
                              '\n'
                              '{dl_ic} <b>रोज़ {dl} डाउनलोड मुफ़्त हैं (रोज़ का उपहार इनसे ज़्यादा जोड़ता '
                              'है)।</b>\n'
                              '{warn} <b>Telegram की सीमा के कारण 50MB से बड़ी फ़ाइलें नहीं भेजी जा '
                              'सकतीं।</b>',
                  'faq_a_v2a': '{v2a_ic} <b>वीडियो से MP3</b>\n'
                               '\n'
                               '{n1} <b>अपने फ़ोन से कोई भी वीडियो बॉट को भेजें।</b>\n'
                               '{n2} <b>बॉट उसे MP3 ऑडियो फ़ाइल में बदलकर आपको वापस भेज देगा।</b>',
                  'faq_a_ads': '{ads_ic} <b>विज्ञापन कैसे दें?</b>\n'
                               '\n'
                               '{n1} <b>मुख्य मेनू में “विज्ञापन और प्रचार” दबाएँ।</b>\n'
                               '{n2} <b>वह पोस्ट भेजें जिसका आप विज्ञापन करना चाहते हैं।</b>\n'
                               '{n3} <b>कीमतें देखें, एडमिन को बताएँ कि आपको कौन-सा विकल्प चाहिए, और भुगतान '
                               'के तरीके खोलें।</b>\n'
                               '{n4} <b>भुगतान करने के बाद भुगतान का स्क्रीनशॉट भेजें।</b>\n'
                               '\n'
                               '{clip} <b>“मेरे विज्ञापन” में आपके विज्ञापनों की स्थिति दिखती है।</b>',
                  'faq_a_pdf': '{photo} <b>फ़ोटो से PDF</b>\n'
                               '\n'
                               '{n1} <b>“फ़ोटो ➝ PDF” दबाएँ।</b>\n'
                               '{n2} <b>अपनी फ़ोटो भेजें (अधिकतम {pdf_photos})।</b>\n'
                               '{n3} <b>काम पूरा होने पर क्वालिटी चुनें:</b>\n'
                               '<b>• मूल क्वालिटी: फ़ोटो जैसी है वैसी (स्क्रीनशॉट और रंगीन तस्वीरें)</b>\n'
                               '<b>• स्कैन: स्कैनर जैसा साफ़ काला-सफ़ेद (दस्तावेज़ों और किताबों की '
                               'फ़ोटो)</b>\n'
                               '\n'
                               '{cal} <b>आप रोज़ {pdf_daily} PDF बना सकते हैं।</b>',
                  'faq_a_fancy': '{pen} <b>फैंसी टेक्स्ट</b>\n'
                                 '\n'
                                 '{n1} <b>“फैंसी टेक्स्ट” दबाएँ।</b>\n'
                                 '{n2} <b>अपना नाम या टेक्स्ट अंग्रेज़ी अक्षरों में भेजें (अधिकतम '
                                 '{fancy_max} अक्षर)।</b>\n'
                                 '{n3} <b>बॉट उसे कई स्टाइल में सजा देगा। जो पसंद आए उसे कॉपी करें।</b>\n'
                                 '\n'
                                 '{bulb} <b>Telegram के नाम, बायो और पोस्ट के लिए उपयोगी।</b>',
                  'faq_a_vm': '{mic1} <b>वॉइस ⇄ MP3</b>\n'
                              '\n'
                              '{hp} <b>MP3 या ऑडियो फ़ाइल भेजें ➝ वह वॉइस संदेश बन जाती है।</b>\n'
                              '{mic1} <b>वॉइस संदेश भेजें ➝ वह MP3 बन जाता है; बॉट नाम पूछता है (रैंडम नाम '
                              'के लिए /rnd, रद्द करने के लिए /cancel)।</b>\n'
                              '\n'
                              '<b>अधिकतम {mb}MB और {mins} मिनट, रोज़ {vm_daily} रूपांतरण।</b>',
                  'faq_a_cut': '{cut_btn} <b>ऑडियो कटर (रिंगटोन)</b>\n'
                               '\n'
                               '{n1} <b>MP3, ऑडियो फ़ाइल या वॉइस संदेश भेजें।</b>\n'
                               '{n2} <b>काटने वाला हिस्सा लिखें: 0:10-0:40 या 10-40 (सिर्फ़ एक संख्या लिखने '
                               'पर शुरुआत से कटता है)।</b>\n'
                               '{n3} <b>आपको कटा हुआ हिस्सा मिलता है, और 40 सेकंड तक की कटिंग के लिए iPhone '
                               'रिंगटोन (.m4r) बटन भी मिलता है।</b>\n'
                               '\n'
                               '<b>अधिकतम {mb}MB और {mins} मिनट, रोज़ {cut_daily} कटिंग।</b>',
                  'faq_a_qr': '{qr_tv} <b>QR कोड मेकर</b>\n'
                              '\n'
                              '{n1} <b>प्रकार चुनें: लिंक या टेक्स्ट, Wi-Fi, फ़ोन नंबर, WhatsApp या '
                              'Telegram।</b>\n'
                              '{n2} <b>जानकारी भेजें और रंग चुनें।</b>\n'
                              '{n3} <b>आपको QR की इमेज मिलती है; “फ़ाइल के रूप में” पूरी क्वालिटी बनाए रखता '
                              'है।</b>\n'
                              '\n'
                              '{lock} <b>Wi-Fi पासवर्ड सेव नहीं किए जाते।</b>\n'
                              '<b>अधिकतम {qr_max} अक्षर, रोज़ {qr_daily} QR कोड।</b>',
                  'faq_a_stk': '{art} <b>फ़ोटो से स्टिकर</b>\n'
                               '\n'
                               '{n1} <b>एक फ़ोटो भेजें।</b>\n'
                               '{n2} <b>आकार चुनें: पूरी फ़ोटो, चौकोर या गोल।</b>\n'
                               '{n3} <b>आपको स्टिकर मिल जाता है। इसे अपने स्टिकर पैक में जोड़ने के लिए '
                               '“फ़ाइल के रूप में” दबाएँ और इसे @Stickers को भेजें।</b>\n'
                               '\n'
                               '<b>अधिकतम {mb}MB, रोज़ {stk_daily} स्टिकर।</b>',
                  'faq_a_gift': '{gift} <b>रोज़ का उपहार और डाउनलोड सीमा</b>\n'
                                '\n'
                                '{dl_ic} <b>रोज़ {dl} डाउनलोड मुफ़्त हैं; सीमा हर दिन नई हो जाती है।</b>\n'
                                '{gift} <b>हर दिन “रोज़ का उपहार” दबाएँ: आपको +{gift_n} अतिरिक्त डाउनलोड '
                                'मिलते हैं।</b>\n'
                                '{fire} <b>लगातार {days} दिन दबाने पर आपको +{streak} और मिलते हैं।</b>',
                  'faq_a_inv': '{inv_ic} <b>दोस्तों को बुलाएँ और जीतें</b>\n'
                               '\n'
                               '{n1} <b>“दोस्तों को बुलाएँ” दबाएँ और अपना लिंक शेयर करें।</b>\n'
                               '{n2} <b>जो दोस्त आपके लिंक से जुड़ते हैं, वे आपके खाते में गिने जाते '
                               'हैं।</b>\n'
                               '{n3} <b>हफ़्ते के शीर्ष 3 आमंत्रणकर्ता इनाम जीतते हैं।</b>\n'
                               '\n'
                               '{wait} <b>प्रतियोगिता रविवार रात 9:00 बजे (इथियोपिया समय) खत्म होती है और '
                               'नया हफ़्ता शुरू होता है।</b>',
                  'faq_a_add': '{add_ic} <b>बॉट को चैट में जोड़ें</b>\n'
                               '\n'
                               '<b>मुख्य मेनू में “बॉट को चैट में जोड़ें” दबाएँ, फिर वह ग्रुप चुनें जो आप '
                               'चाहते हैं।</b>',
                  'faq_a_help': '{faq_tv} <b>कुछ काम नहीं कर रहा?</b>\n'
                                '\n'
                                '{dl_ic} <b>अगर डाउनलोड नहीं हो रहा:</b>\n'
                                '<b>• जाँचें कि लिंक पूरा और सही है।</b>\n'
                                '<b>• जाँचें कि वीडियो प्राइवेट या हटाया हुआ नहीं है।</b>\n'
                                '<b>• जाँचें कि आपने आज की मुफ़्त सीमा ({dl}) पूरी न कर ली हो।</b>\n'
                                '<b>• 50MB से बड़ी फ़ाइलें नहीं भेजी जा सकतीं।</b>\n'
                                '<b>• थोड़ा इंतज़ार करके फिर कोशिश करें।</b>\n'
                                '\n'
                                '<b>💎 Pro के फ़ायदे:</b>\n'
                                '<b>• YouTube डाउनलोड</b>\n'
                                '<b>• 1080p तक की क्वालिटी (मुफ़्त: 720p तक)</b>\n'
                                '<b>• वीडियो से MP3 (100MB तक)</b>\n'
                                '<b>• लंबे वीडियो और बड़ी फ़ाइलें</b>\n'
                                '<b>• ज़्यादा दैनिक सीमा</b>\n'
                                '\n'
                                '<b>पूरी जानकारी के लिए चैनल पढ़ें:</b>\n'
                                'https://t.me/Ads_poster1botChannel\n'
                                '\n'
                                '{chat} <b>अब भी दिक्कत है? “सहायता और सपोर्ट” दबाएँ और एडमिन को लिखें।</b>',
                  'vm_intro': '{mic1} <b>वॉइस ⇄ MP3</b> {hp} <b>| Voice</b> {mic2} <b>⇄ MP3</b>\n'
                              '\n'
                              '<b>कोई फ़ाइल भेजें, बॉट उसका प्रकार पहचान लेता है:</b>\n'
                              '{mic1} <b>वॉइस संदेश ➝ MP3 फ़ाइल</b>\n'
                              '\n'
                              '<b>अधिकतम {mb}MB और {mins} मिनट।</b>\n'
                              '\n'
                              '{hp} {again}{mic1}',
                  'vm_name': '{ok} <b>आपका वॉइस संदेश मिल गया!</b>\n'
                             '\n'
                             '{pen} <b>MP3 फ़ाइल के लिए कोई नाम लिखें:</b>\n'
                             '<b>या «रैंडम नाम» दबाएँ।</b>',
                  'vm_making': '{wait} <b>काम हो रहा है...</b>',
                  'vm_done_mp3': '{done} <b>आपकी MP3 फ़ाइल तैयार है</b> @{bot}\n\n{hp} {again}{mic1}',
                  'vm_done_voice': '{done} <b>आपका वॉइस संदेश तैयार है</b> @{bot}\n\n{hp} {again}{mic1}',
                  'vm_big': '{cross} <b>फ़ाइल {mb}MB से बड़ी है।</b>',
                  'vm_long': '{cross} <b>यह {mins} मिनट से लंबी है।</b>',
                  'vm_resbig': '{cross} <b>यह ऑडियो बहुत लंबा है: नतीजा 50MB (Telegram की सीमा) से बड़ा हो '
                               'जाएगा।</b>',
                  'vm_notaudio': '<b>कृपया MP3 / ऑडियो फ़ाइल या वॉइस संदेश भेजें।</b>',
                  'vm_fail': '{cross} <b>बदला नहीं जा सका। कृपया कोई दूसरी फ़ाइल आज़माएँ।</b>',
                  'vm_limit': '{cross} <b>आपने आज इसे {limit} बार उपयोग कर लिया है।</b>\n'
                              '\n'
                              '<b>कल फिर कोशिश करें (इथियोपिया के समय के अनुसार आधी रात के बाद)।</b>',
                  'vm_again': 'नई फ़ाइल',
                  'vm_random': '🎲 रैंडम नाम',
                  'vm_cancel': 'रद्द करें',
                  'svc_fancy': 'फैंसी टेक्स्ट',
                  'f_intro': '{pen} <b>फैंसी टेक्स्ट</b>\n'
                             '\n'
                             '{art} <b>अपने नाम को खूबसूरत बनाएँ:</b>\n'
                             '\n'
                             '<b>अपना नाम या कोई भी टेक्स्ट अंग्रेज़ी अक्षरों में लिखें।</b>\n'
                             '<b>उदाहरण: Mame ➝ 𝓜𝓪𝓶𝓮 · 𝐌𝐚𝐦𝐞 · мαмє · ᴍᴀᴍᴇ और भी कई....</b>\n'
                             '<b>जो स्टाइल पसंद आए, उसे कॉपी करने के लिए दबाएँ।</b> {hundred}',
                  'f_result': '{art} <b>ये रहा आपका टेक्स्ट:</b>',
                  'f_tap': '{hundred} <b>जो स्टाइल पसंद आए, उसे कॉपी करने के लिए दबाएँ।</b>',
                  'f_nolatin': '<b>अम्हारिक अक्षर नहीं बदलते; उनके लिए केवल सजावट दी जाती है।</b>',
                  'f_long': '<b>यह टेक्स्ट बहुत लंबा है। कृपया इसे {max} अक्षरों से कम रखें।</b>',
                  'f_again': 'नया टेक्स्ट',
                  'f_back': 'अन्य सेवाओं पर वापस',
                  'svc_gift': 'रोज़ का उपहार',
                  'intro': '{photo} <b>फ़ोटो ➝</b> {pdf} <b>PDF</b>\n'
                           '\n'
                           '<b>अपनी फ़ोटो भेजें (अधिकतम {max})।</b>\n'
                           '<b>सबसे अच्छी क्वालिटी के लिए उन्हें फ़ाइल (Document) के रूप में भेजें।</b>\n'
                           '<b>काम पूरा होने पर “PDF बनाएँ” दबाएँ।</b>',
                  'status': '{photo} <b>मिली हुई फ़ोटो: {n} / {max}</b>\n'
                            '\n'
                            '<b>आप और भेज सकते हैं, या “PDF बनाएँ” दबाएँ।</b>',
                  'choose': '{pdf} <b>PDF का प्रकार चुनें:</b>\n'
                            '\n'
                            '{photo} <b>मूल क्वालिटी — फ़ोटो जैसी हैं वैसी</b>\n'
                            '{pdf} <b>स्कैन — काला-सफ़ेद, चमकदार और साफ़ (दस्तावेज़ों के लिए)</b>',
                  'making': '{wait} <b>आपकी PDF बन रही है...</b>',
                  'ready': '{done} <b>आपकी PDF तैयार है — {pages} पेज</b>\n\n<b>@{bot}</b>',
                  'skipped': '\n<b>⚠️ {k} फ़ाइल पढ़ी नहीं जा सकीं (छोड़ दी गईं)।</b>',
                  'cancelled': '{trash} <b>रद्द किया गया।</b>',
                  'too_many': '<b>⚠️ अधिकतम {max} फ़ोटो हो सकती हैं।</b>',
                  'too_big': '<b>⚠️ यह फ़ाइल 20MB से बड़ी है। कृपया छोटी फ़ाइल भेजें।</b>',
                  'only_photos': '<b>⚠️ कृपया केवल फ़ोटो भेजें।</b>',
                  'no_photos': 'पहले कुछ फ़ोटो भेजें',
                  'expired': 'सत्र समाप्त हो गया, कृपया फिर से शुरू करें',
                  'limit': '<b>⛔ आप आज की {limit} PDF की सीमा पूरी कर चुके हैं।</b>\n'
                           '\n'
                           '<b>कल फिर कोशिश करें (इथियोपिया के समय के अनुसार आधी रात को रीसेट होती है)।</b>',
                  'fail': '<b>💔 PDF नहीं बन सकी। कृपया फ़ोटो फिर से भेजें।</b>',
                  'b_done': 'PDF बनाएँ',
                  'b_undo': 'आखिरी हटाएँ',
                  'b_clear': 'सब हटाएँ',
                  'b_cancel': 'रद्द करें',
                  'b_orig': 'मूल क्वालिटी',
                  'b_scan': 'स्कैन (काला-सफ़ेद)',
                  'b_new': 'नई PDF',
                  'b_share': 'बॉट शेयर करें 🚀',
                  'share_text': '🔥 फ़ोटो को PDF में बदलें और वीडियो मुफ़्त डाउनलोड करें! यह बॉट आज़माएँ:',
                  'gift_new': '{gift} <b>रोज़ का उपहार</b>\n'
                              '\n'
                              '{ok} <b>आज आपको +{amount} अतिरिक्त डाउनलोड मिले!</b>\n'
                              '\n'
                              '<b>🔥 लगातार दिन: दिन {day} / {days}</b>\n'
                              '<b>लगातार हर {days}वें दिन आपको +{bonus} और मिलते हैं।</b>\n'
                              '\n'
                              '<b>📥 आज: {used} / {limit}</b>\n'
                              '<b>कल फिर आइए!</b>',
                  'gift_again': '{gift} <b>रोज़ का उपहार</b>\n'
                                '\n'
                                '<b>आप आज का उपहार ले चुके हैं ✅</b>\n'
                                '\n'
                                '<b>🔥 लगातार दिन: दिन {day} / {days}</b>\n'
                                '<b>📥 आज: {used} / {limit}</b>\n'
                                '\n'
                                '<b>कल फिर आइए (इथियोपिया के समय के अनुसार आधी रात के बाद)!</b>'},
        'ads': {'intro': '[ad] <b>@mame_posts चैनल पर विज्ञापन देने के लिए</b>\n'
                         '\n'
                         '⏱ <b>आपका विज्ञापन चैनल पर कितनी देर रहना चाहिए?</b>\n'
                         '\n'
                         '[down] नीचे चुनें',
                'pay_choose': '[card] <b>भुगतान का तरीका चुनें</b>\n'
                              '\n'
                              '⏱ अवधि: <b>{hours} घंटे</b>\n'
                              '[money] कीमत: <b>{price}</b>\n'
                              '\n'
                              '[down] नीचे चुनें',
                'pay_cbe': '[bank] <b>Commercial Bank of Ethiopia (CBE)</b>\n'
                           '<code>1000528274394</code>\n'
                           '\n'
                           'Mohammed Seid\n'
                           '\n'
                           '[money] राशि: <b>{price}</b>\n'
                           '\n'
                           '[cam] <b>भुगतान के बाद भुगतान का स्क्रीनशॉट यहाँ भेजें।</b>',
                'pay_tele': '[tele] <b>TELEBIRR</b>\n'
                            '<code>+251963266849</code>\n'
                            '\n'
                            '[money] राशि: <b>{price}</b>\n'
                            '\n'
                            '[cam] <b>भुगतान के बाद भुगतान का स्क्रीनशॉट यहाँ भेजें।</b>',
                'ask_post': '[ok] <b>स्क्रीनशॉट मिल गया!</b>\n'
                            '\n'
                            '[down] अब वह <b>पोस्ट</b> भेजें जिसका आप विज्ञापन करना चाहते हैं (टेक्स्ट, '
                            'फ़ोटो या वीडियो)।',
                'ask_post_neg': '⏱ <b>12 घंटे — बातचीत से तय</b>\n'
                                '\n'
                                'कीमत आप एडमिन के साथ तय करेंगे।\n'
                                '\n'
                                '[down] वह <b>पोस्ट</b> भेजें जिसका आप विज्ञापन करना चाहते हैं (टेक्स्ट, '
                                'फ़ोटो या वीडियो)।',
                'received': '[ok] <b>ऑर्डर #{n} मिल गया!</b>\n'
                            '\n'
                            'कृपया प्रतीक्षा करें, एडमिन आपका भुगतान और पोस्ट जाँच रहा है। नतीजा हम आपको '
                            'यहीं बताएँगे।',
                'received_neg': '[ok] <b>ऑर्डर #{n} एडमिन को भेज दिया गया!</b>\n'
                                '\n'
                                'कीमत तय करने के लिए एडमिन आपसे संपर्क करेगा।',
                'scheduled': '[ok] <b>आपका विज्ञापन स्वीकृत हो गया!</b>\n'
                             '\n'
                             '🗓 यह इस समय प्रकाशित होगा: <b>{when}</b> (इथियोपिया का समय)\n'
                             '⏱ अवधि: <b>{hours} घंटे</b>',
                'posted': '🎉 <b>आपका विज्ञापन अब @mame_posts पर लाइव है!</b>\n'
                          '\n'
                          '⏱ अवधि: <b>{hours} घंटे</b>\n'
                          '🔗 {link}\n'
                          '\n'
                          'धन्यवाद!',
                'rejected': '❌ <b>ऑर्डर #{n} स्वीकृत नहीं हुआ।</b>\n'
                            '\n'
                            'एडमिन से जानकारी पूछने के लिए यहाँ संदेश लिखें।',
                'expired': '⏰ <b>आपके विज्ञापन का समय खत्म हो गया है</b> (ऑर्डर #{n})\n'
                           '\n'
                           'धन्यवाद! फिर से विज्ञापन देने के लिए मेनू में “विज्ञापन और प्रचार” दबाएँ।',
                'cancelled': '❎ <b>रद्द किया गया।</b>',
                'bad_receipt': '❌ <b>कृपया भुगतान का स्क्रीनशॉट फ़ोटो के रूप में भेजें, या रद्द करें '
                               'दबाएँ।</b>',
                'session': '⌛ सत्र समाप्त हो गया। कृपया मेनू में फिर से “विज्ञापन और प्रचार” दबाएँ।',
                'dur12': '12 घंटे — 400 ETB',
                'dur24': '24 घंटे — 500 ETB',
                'dur48': '48 घंटे — 700 ETB',
                'cbe': 'Commercial Bank (CBE)',
                'tele': 'TELEBIRR',
                'cancel': '❌ रद्द करें',
                'back': '⬅️ वापस',
                'txid_checking': '[wait] <b>आपका भुगतान जाँचा जा रहा है...</b>',
                'txid_wait': '⏳ <b>कृपया प्रतीक्षा करें, आपका भुगतान जाँचा जा रहा है।</b>',
                'scr_ok': '[ok] <b>भुगतान मिल गया!</b>\n'
                          '\n'
                          '[down] अब वह <b>पोस्ट</b> भेजें जिसका आप विज्ञापन करना चाहते हैं (टेक्स्ट, फ़ोटो '
                          'या वीडियो)।',
                'scr_notreceipt': '❌ <b>यह भुगतान की रसीद जैसी नहीं लग रही।</b>\n'
                                  '\n'
                                  'कृपया भुगतान का स्क्रीनशॉट भेजें। (बचे प्रयास: {left})',
                'scr_wrong': '❌ <b>ऐसा नहीं लगता कि भुगतान सही खाते में गया है।</b>\n'
                             '\n'
                             'ऊपर दिखाए खाते में भुगतान करें और स्क्रीनशॉट भेजें। (बचे प्रयास: {left})',
                'scr_low': '❌ <b>चुकाई गई राशि कीमत से कम है।</b>\n'
                           '\n'
                           'पूरी राशि का भुगतान करें और स्क्रीनशॉट भेजें। (बचे प्रयास: {left})',
                'scr_old': '❌ <b>यह रसीद बहुत पुरानी है।</b>\n'
                           '\n'
                           'अभी किए गए भुगतान का स्क्रीनशॉट भेजें। (बचे प्रयास: {left})',
                'scr_dup': '❌ <b>यह रसीद पहले ही उपयोग हो चुकी है।</b>\n'
                           '\n'
                           'अगर आपने नया भुगतान किया है, तो उसका स्क्रीनशॉट भेजें। (बचे प्रयास: {left})',
                'txid_blocked': '⛔ <b>हम आपके भुगतान की पुष्टि नहीं कर सके।</b>\n'
                                '\n'
                                'अगर आपने सच में भुगतान किया है, तो अपनी रसीद का स्क्रीनशॉट यहीं बॉट में '
                                'भेजें और एडमिन उसे जाँच लेगा।'},
        'x': {'share_btn': '🔗 बॉट शेयर करें 🚀',
              'share_text': 'यह शानदार डाउनलोडर बॉट आज़माएँ!🔥',
              'max_video': '⚠️ <b>वीडियो का अधिकतम आकार: {mb}MB</b>',
              'join_alert': '❌ कृपया पहले चैनल जॉइन करें!',
              'join_fail': '⚠️ चैनल सदस्यता की जाँच नहीं हो सकी।',
              'lang_na': 'भाषा उपलब्ध नहीं है।',
              'placeholder': 'लिंक भेजें 🔗',
              'banned': '🚫 आप पर प्रतिबंध है।',
              'none': 'नहीं है',
              'st_title': 'मेरी स्थिति और आँकड़े',
              'st_user': 'यूज़रनेम',
              'st_msgs': 'आपके संदेश',
              'st_total': 'बॉट उपयोगकर्ता',
              'st_active': 'सक्रियता: अच्छी',
              'today': 'आज:',
              'audio_cap': 'निकाला गया ऑडियो (MP3)|इसके द्वारा डाउनलोड किया गया:',
              'cmds': ['बॉट शुरू करें',
                       'मुख्य मेनू',
                       'मेरी स्थिति',
                       'विज्ञापन की दरें',
                       'भुगतान के तरीके',
                       'दोस्तों को बुलाएँ और जीतें',
                       'मदद और सहायता',
                       'सहायता केंद्र (FAQ)',
                       'Pro लें 💎']}},
 'ru': {'main': {'btn_add': 'Добавить бота в чат',
                 'btn_order': 'Реклама и продвижение',
                 'btn_price': 'Цены и тарифы',
                 'btn_payment': 'Способ оплаты',
                 'btn_status': 'Мой статус и статистика',
                 'btn_lang': 'Language | ቋንቋ',
                 'btn_support': 'Поддержка и помощь',
                 'btn_back': 'В меню',
                 'done_msg': '✅ <b>Готово! Язык установлен.</b>',
                 'loading': '<tg-emoji emoji-id="5305254783542667121">⏳</tg-emoji> <b>Загрузка, '
                            'подождите...</b>',
                 'video_converted': '<tg-emoji emoji-id="5305534793935527938">🎵</tg-emoji> <b>Извлечённое '
                                    'аудио</b>\n'
                                    '\n'
                                    '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Конвертировано '
                                    'через</b> @{bot_username} & @mame_posts',
                 'video_downloaded': '🚀 <b>Скачано через</b> @{bot_username} & @mame_posts\n'
                                     '\n'
                                     '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Приятного '
                                     'просмотра!</b>',
                 'size_limit': '⚠️ <b>Файл больше 50 МБ! Превышен лимит Telegram.</b>',
                 'fail_download': '💔 <b>Не удалось скачать файл! Проверьте, что ссылка открыта для всех.</b>',
                 'photo_download': '📸 <b>Фото скачано</b>\n'
                                   '\n'
                                   '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Скачано '
                                   'через</b> @{bot_username}',
                 'welcome': '<b>Возможности бота:</b> <tg-emoji '
                            'emoji-id="5305739801314501775">ℹ️</tg-emoji>\n'
                            '\n'
                            '<tg-emoji emoji-id="5260726538302660868">✅</tg-emoji> <b>Скачивание видео из '
                            'всех соцсетей без водяного знака,</b>\n'
                            '<tg-emoji emoji-id="5260726538302660868">✅</tg-emoji> <b>Конвертация видео в '
                            'аудио,</b>\n'
                            '<tg-emoji emoji-id="5321004106494526877">🎤</tg-emoji> <b>Голос ⇄ MP3</b>\n'
                            '<tg-emoji emoji-id="5257974976094412956">🖼</tg-emoji> <b>Фото ➝ PDF</b>\n'
                            '<tg-emoji emoji-id="5884290437459480896">📸</tg-emoji> <b>Создание QR-кодов</b>\n'
                            '<tg-emoji emoji-id="5305789043114549850">✍️</tg-emoji> <b>Красивый текст</b>\n'
                            '<tg-emoji emoji-id="5039789890133296083">💰</tg-emoji> <b>Еженедельные конкурсы '
                            'и призы,</b>\n'
                            '<tg-emoji emoji-id="5041975203853239332">🎁</tg-emoji> <b>Ежедневные '
                            'подарки.</b>\n'
                            '\n'
                            '<b>И множество других функций.</b> <tg-emoji '
                            'emoji-id="5199785165735367039">⚡️</tg-emoji>',
                 'price': '<tg-emoji emoji-id="5447458260200214425">💰</tg-emoji> <b>Тарифы на рекламу</b>\n'
                          '\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 12 часов — <b>договорная '
                          'цена, ETB</b>\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 24 часа — <b>500 ETB</b>\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 48 часов — <b>700 ETB</b>\n'
                          '\n'
                          'Выберите тариф и перейдите к способу оплаты <tg-emoji '
                          'emoji-id="5463249828450424568">🤝</tg-emoji>',
                 'order': '<tg-emoji emoji-id="5197304993920616826">📢</tg-emoji> <b>Реклама на канале '
                          '@mame_posts</b>\n'
                          '\n'
                          '<tg-emoji emoji-id="5305634553140912174">👇</tg-emoji> Отправьте ниже ваш '
                          'рекламный пост и посмотрите наши тарифы <tg-emoji '
                          'emoji-id="5305739801314501775">ℹ️</tg-emoji>',
                 'payment': '<tg-emoji emoji-id="5186349709169525403">💳</tg-emoji> <b>Способ оплаты</b>\n'
                            '\n'
                            '<tg-emoji emoji-id="5961054379350955385">🏦</tg-emoji> <b>Commercial Bank of '
                            'Ethiopia (CBE)</b>\n'
                            '<code>1000528274394</code>\n'
                            '\n'
                            'Mohammed Seid\n'
                            '\n'
                            '<tg-emoji emoji-id="5960632377339285724">📱</tg-emoji> <b>TELEBIRR</b>\n'
                            '<code>+251963266849</code>\n'
                            '\n'
                            '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>После оплаты отправьте '
                            'скриншот чека!</b>',
                 'support': '<tg-emoji emoji-id="5305545479814161889">💬</tg-emoji> <b>Поддержка и '
                            'помощь</b>\n'
                            '\n'
                            '<tg-emoji emoji-id="5305655375142364109">📺</tg-emoji> <b>Скачать '
                            'видео/фото:</b> отправьте ссылку из TikTok, Instagram, Facebook, Reddit, '
                            'Twitch, Vimeo, SoundCloud, Threads и др.\n'
                            '\n'
                            '<tg-emoji emoji-id="5305289658677108341">📹</tg-emoji> <b>Видео в аудио:</b> '
                            'отправьте любое видео, чтобы получить MP3.\n'
                            '\n'
                            '<tg-emoji emoji-id="5949327894567195412">👩\u200d💻</tg-emoji> Вы можете написать '
                            'сообщение здесь, и оно дойдёт до администратора.',
                 'msg_received': '✅ Сообщение получено. Администратор ответит при необходимости.',
                 'joined_ok': '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Вы подписались на '
                              'канал.</b>\n'
                              '\n'
                              'Отправьте ссылку ещё раз.',
                 'tg_limit': '⚠️ <b>Боты Telegram не могут скачивать видео больше 20 МБ.</b>',
                 'limit_reached': '⛔ <b>Вы использовали дневной лимит: {limit} загрузок/конвертаций.</b>\n'
                                  '\n'
                                  'Попробуйте завтра (лимит обновляется в полночь по времени Эфиопии).',
                 'btn_invite': 'Пригласить друзей',
                 'btn_myads': '📋 Мои объявления',
                 'btn_services': 'Другие сервисы',
                 'btn_gift': 'Ежедневный подарок',
                 'btn_cancel': 'Отмена',
                 'btn_pdf': 'Фото ➝ PDF',
                 'joined_pdf': '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Вы подписались на '
                               'канал.</b>\n'
                               '\n'
                               '<b>Нажмите «Фото ➝ PDF» ещё раз или «Создать PDF», если уже отправили '
                               'фото.</b>',
                 'price_users': '👥 <b>{n}+ пользователей</b> уже пользуются ботом'},
        'force': ('<tg-emoji emoji-id="6034962180875490251">🔒</tg-emoji> <b>Чтобы пользоваться ботом, '
                  'подпишитесь на каналы ниже!</b>\n'
                  '\n'
                  '1️⃣ <tg-emoji emoji-id="5267442591548320083">📢</tg-emoji> <b>Нажмите «Подписаться»:</b>\n'
                  '2️⃣ <tg-emoji emoji-id="5305749202997911340">✅</tg-emoji> <b>Нажмите «Я подписался» и '
                  'отправьте ссылку ещё раз!</b>',
                  'Подписаться',
                  'Я подписался'),
        'usage': ('Сегодня использовано', 'осталось дней: {n}', '💎 Нужны большие лимиты? /pro'),
        'faq': 'Центр помощи',
        'yt': '▶️ <b>Скачивание с YouTube доступно только участникам Pro.</b>\n'
              '\n'
              '💎 Нажмите ниже, чтобы подключить Pro.',
        'long': '⏱ <b>Видео длиннее {mins} мин.</b> Попробуйте более короткое.',
        'unsup': '⚠️ <b>Извините, эта ссылка не поддерживается.</b>\n'
                 '\n'
                 'Бот скачивает видео только с поддерживаемых сайтов: TikTok, Instagram, YouTube, Facebook, '
                 'Twitter (X) и Vimeo.\n'
                 '\n'
                 '❓ Подробнее — в Центре помощи.',
        'dlx': {'checking': '🔎 <b>Проверяю ссылку...</b>',
                'pick': '🎬 <b>{title}</b>\n'
                        '⏱ {dur}\n'
                        '\n'
                        '<b>Выберите качество 👇</b>\n'
                        '<i>Если файл больше {cap}, качество будет снижено автоматически.</i>',
                'yt_pro': '▶️ <b>Скачивание с YouTube доступно только участникам Pro.</b>\n'
                          '\n'
                          '💎 Pro: HD-качество, длинные видео и повышенные дневные лимиты.',
                'yt_fail': '⚠️ <b>YouTube сейчас недоступен.</b>\n'
                           '\n'
                           'Попробуйте позже. (Дневной лимит не был потрачен)',
                'live': '⚠️ <b>Прямые трансляции скачать нельзя.</b>',
                'too_long': '⚠️ <b>Видео длиннее {mins} мин. и не может быть скачано.</b>',
                'expired': '⏳ Время истекло. Отправьте ссылку ещё раз.',
                'busy': '⏳ Уже выполняется, подождите.',
                'lock': '🔒 Качество выше {h}p доступно только участникам Pro.',
                'lock_msg': '💎 <b>HD-качество доступно участникам Pro.</b>',
                'lock_btn': '🔒 {h}p · Pro',
                'down': 'ℹ️ <b>Файл больше {cap}, поэтому качество снижено до {h}p.</b>',
                'too_big': '⚠️ <b>Файл больше {cap} и не может быть отправлен.</b>\n'
                           '\n'
                           'Выберите качество ниже или MP3.',
                'no_subs': 'ℹ️ Субтитры для этого языка не найдены.',
                'thumb_fail': '⚠️ Не удалось получить миниатюру.',
                'mp3': '🎵 MP3',
                'thumb': '🖼 Миниатюра',
                'cancel': '❌ Отмена',
                'auto': 'авто'},
        'growth': {'invite': '{gift} <b>Приглашайте друзей — выигрывайте призы!</b>\n'
                             '\n'
                             '<b>Приглашайте друзей по своей ссылке. Топ-3 недели получают призы:</b>\n'
                             '\n'
                             '{gold} <b>1 место — {p1}</b>\n'
                             '{silver} <b>2 место — {p2}</b>\n'
                             '{bronze} <b>3 место — {p3}</b>\n'
                             '<b>4 и 5 место — 1 день 💎 Pro в подарок</b>\n'
                             '\n'
                             '💎 <a href="https://t.me/Ads_poster1botChannel/15">Преимущества Pro</a>\n'
                             '\n'
                             '{linkp} <b>Ваша ссылка:</b>\n'
                             '<code>{link}</code>\n'
                             '\n'
                             '{users} <b>Приглашено друзей: {total} (на этой неделе: {week})</b>\n'
                             '\n'
                             '{trophy} <b>Топ-{top} недели</b>\n'
                             '\n'
                             '{board}\n'
                             '\n'
                             '{pin} <b>Ваше место: {myrank}</b>\n'
                             '{hourglass} <b>Конкурс заканчивается в воскресенье в 21:00 (осталось: '
                             '{left})</b>',
                   'empty': '<b>Пока никто никого не пригласил — будьте первым! 🚀</b>',
                   'rank': '#{r}',
                   'people': 'друзей: {n}',
                   'left': '{d} д {h} ч',
                   'card': 'карта {n} ETB',
                   'pro_gift': '+ {d} дн. 💎 Pro',
                   'share_btn': '📤 Поделиться ссылкой',
                   'share_text': '🔥 Скачивайте любое видео бесплатно! Попробуйте этого бота:',
                   'joined': '🎉 <b>По вашей ссылке пришёл новый друг!</b>\n'
                             '<b>{who}</b>\n'
                             '\n'
                             '<b>👥 Всего приглашено: {total}</b>',
                   'ann_title': '{trophy} <b>Победители недели!</b>',
                   'ann_new': '🚀 <b>Началась новая неделя! Приглашайте друзей и выигрывайте.</b>',
                   'invite_btn': '🎁 Пригласить друзей',
                   'myads_title': '📋 <b>Мои объявления</b>',
                   'myads_none': '<b>У вас пока нет объявлений.</b>',
                   'again': '🔄 Заказать снова',
                   'st': {'pending': '⏳ Ожидает администратора',
                          'scheduled': '🗓 Запланировано: {t}',
                          'posted': '🟢 Активно до {t}',
                          'expired': '✔️ Завершено',
                          'removed': '✔️ Завершено',
                          'rejected': '❌ Отклонено',
                          'cancelled': '❌ Отменено'},
                   'hours': 'ч'},
        'pro_support': '🆘 <b>Поддержка по оплате</b>\n'
                       '\n'
                       'Если что-то пошло не так или вы не получили оплаченное, отправьте администратору:\n'
                       '• Сумму в Stars и дату\n'
                       '• Ваш Telegram ID: <code>{uid}</code>\n'
                       '\n'
                       'Мы исправим проблему или вернём деньги.',
        'pro_refund': '↩️ <b>Ваш платёж возвращён.</b> Pro отключён.',
        'pro': {'info': '{e_gem} <b>Подключить Pro</b>\n'
                        '\n'
                        '<b>Преимущества Pro:</b>\n'
                        '{lines}\n'
                        '\n'
                        '{status}\n'
                        '\n'
                        'Выберите тариф 👇',
                'l_dl': '{e_dl} {n} загрузок в день',
                'l_yt': '▶️ Скачивание с YouTube',
                'l_hd': '{e_hd} HD-видео до {hd}p',
                'l_long': '⏱ Видео до {mins} мин (до {gb} ГБ)',
                'l_v2a': '🎞➝{e_audio} Видео в аудио до {mb} МБ',
                'l_vm': '{e_audio} Голос ⇄ MP3 до {mins} мин',
                'l_vm_big': '{e_audio} Голос ⇄ MP3 до {mins} мин и {mb} МБ',
                'l_pdf': '{e_pdf} Фото ➝ PDF до {photos} фото',
                'l_qr': '{e_tools} {n} QR-кодов в день',
                'l_stk': '{e_tools} {n} фото ➝ стикер в день',
                'l_cut': '{e_tools} Безлимитная обрезка аудио',
                'l_prio': '{e_bolt} Приоритетная быстрая загрузка',
                'active': '{e_ok} <b>У вас Pro</b> — до <b>{date}</b>',
                'free': '🆓 У вас бесплатный тариф.',
                'btn_star': '{days} дн. · {n} Stars',
                'btn_man': '{days} дн. · {n} ETB',
                'btn_back': '⬅️ Назад',
                'btn_cancel': '❌ Отмена',
                'inv_title': 'Pro — {days} дн.',
                'inv_desc': 'Повышенные дневные лимиты, HD-видео и более длинное аудио на {days} дн.',
                'man': '🏦 <b>Ручная оплата — {days} дн. ({n} ETB)</b>\n'
                       '\n'
                       '🏦 <b>Commercial Bank of Ethiopia (CBE)</b>\n'
                       '<code>{cbe}</code>\n'
                       '{name}\n'
                       '\n'
                       '📱 <b>Telebirr</b>\n'
                       '<code>{tele}</code>\n'
                       '\n'
                       '✅ После оплаты <b>отправьте сюда скриншот чека.</b>\n'
                       'Pro включится сразу после подтверждения.',
                'man_wait': '✅ Чек получен. Скоро подтвердим и включим Pro — вы получите сообщение.',
                'granted': '🎉 <b>Pro активирован!</b> Пользуйтесь до <b>{date}</b>. Смотрите /status.',
                'rejected': '❌ Не удалось подтвердить ваш платёж. Если это ошибка, используйте /help.',
                'cancelled': 'Отменено.'},
        'pro_exp': ('⏳ <b>Ваш Pro закончится через {n} дн. ({date}).</b>\n'
                    '\n'
                    'Продлите сейчас — дни добавятся к текущей дате окончания.',
                    '⌛ <b>Ваш Pro закончился.</b>\n'
                    '\n'
                    'Продлите ниже, чтобы снова получить HD-качество и повышенные лимиты.'),
        'tools': {'svc_title': '{svc} <b>Другие сервисы</b>\n\n<b>Выберите сервис:</b>',
                  'svc_pdf': 'Фото ➝ PDF',
                  'svc_vm': 'Голос ⇄ MP3',
                  'svc_qr': 'Создание QR-кодов',
                  'qr_title': '{qr_tv} <b>Создание QR-кодов</b>\n\n<b>Выберите тип QR-кода:</b>',
                  'qr_t_link': '🔗 Ссылка или текст',
                  'qr_t_wifi': '📶 Wi-Fi',
                  'qr_t_phone': '📞 Номер телефона',
                  'qr_t_wa': '💬 WhatsApp',
                  'qr_t_tg': '✈️ Telegram',
                  'qr_ask_link': '{pen} <b>Отправьте ссылку или текст:</b>\n'
                                 '\n'
                                 '<b>Не более {max} символов.</b>',
                  'qr_ask_wifi': '{pen} <b>Отправьте название сети Wi-Fi (SSID):</b>',
                  'qr_ask_pass': '{pen} <b>Отправьте пароль от Wi-Fi:</b>\n'
                                 '\n'
                                 '<b>Для открытой сети отправьте -</b>\n'
                                 '<b>🔒 Пароль не сохраняется, а бот удаляет ваше сообщение.</b>',
                  'qr_ask_phone': '{pen} <b>Отправьте номер телефона:</b>\n\n<b>Пример: +251911234567</b>',
                  'qr_ask_wa': '{pen} <b>Отправьте номер WhatsApp:</b>\n'
                               '\n'
                               '<b>Пример: +251911234567 или 0911234567</b>',
                  'qr_ask_tg': '{pen} <b>Отправьте @username в Telegram или ссылку t.me:</b>\n'
                               '\n'
                               '<b>Пример: @mame_posts</b>',
                  'qr_long': '{cross} <b>Слишком длинный текст. Максимум — {max} символов.</b>',
                  'qr_bad_wifi': '{cross} <b>Название пустое или длиннее 32 символов.</b>',
                  'qr_bad_pass': '{cross} <b>Пароль должен содержать от 8 до 63 символов (для открытой сети '
                                 'отправьте -).</b>',
                  'qr_bad_phone': '{cross} <b>Это не похоже на номер телефона. Попробуйте ещё раз.</b>',
                  'qr_bad_tg': '{cross} <b>Это не @username и не ссылка t.me. Попробуйте ещё раз.</b>',
                  'qr_color': '{art} <b>Выберите цвет QR-кода:</b>',
                  'qr_c_k': '⚫ Чёрный',
                  'qr_c_b': '🔵 Синий',
                  'qr_c_g': '🟢 Зелёный',
                  'qr_c_r': '🔴 Красный',
                  'qr_making': '{wait} <b>Обрабатываю...</b>',
                  'qr_done': '{done} <b>Ваш QR-код готов</b> @{bot}\n'
                             '\n'
                             '<b>⚠️ Проверяйте ссылку, прежде чем сканировать её.</b>',
                  'qr_b_file': '📎 Файлом (без потери качества)',
                  'qr_b_again': 'Новый QR',
                  'qr_limit': '{cross} <b>Вы использовали дневной лимит: {limit} QR-кодов. Попробуйте '
                              'завтра.</b>',
                  'qr_fail': '{cross} <b>Не удалось создать QR-код. Попробуйте ещё раз.</b>',
                  'svc_stk': 'Фото ➝ Стикер',
                  'stk_intro': '{art} <b>Фото ➝ Стикер</b>\n'
                               '\n'
                               '<b>Отправьте фото, и я превращу его в стикер (WebP, 512 px).</b>\n'
                               '\n'
                               '<b>Размер фото — не более 20 МБ.</b>',
                  'stk_style': '{art} <b>Выберите форму стикера:</b>',
                  'stk_s_full': '🖼 Фото целиком',
                  'stk_s_square': '⬛ Квадрат',
                  'stk_s_round': '⭕ Круг',
                  'stk_making': '{wait} <b>Обрабатываю...</b>',
                  'stk_done': '{done} <b>Ваш стикер готов</b> @{bot}\n'
                              '\n'
                              '<b>💡 Чтобы добавить его в свой стикерпак, нажмите «Файлом» и отправьте его в '
                              '@Stickers.</b>',
                  'stk_b_file': '📎 Файлом (для @Stickers)',
                  'stk_b_again': 'Новый стикер',
                  'stk_big': '{cross} <b>Это фото больше 20 МБ. Отправьте фото поменьше.</b>',
                  'stk_limit': '{cross} <b>Вы использовали дневной лимит: {limit} стикеров. Попробуйте '
                               'завтра.</b>',
                  'stk_fail': '{cross} <b>Не удалось создать стикер. Попробуйте другое фото.</b>',
                  'svc_cut': 'Обрезка аудио 🎧',
                  'cut_intro': '{cut_tv} <b>Обрезка аудио | Рингтон</b>\n'
                               '\n'
                               '<b>Отправьте MP3, аудиофайл или голосовое сообщение, и я вырежу нужный '
                               'фрагмент.</b>\n'
                               '\n'
                               '<b>До {mb} МБ и {mins} мин.</b>',
                  'cut_len': ' (длительность {t})',
                  'cut_ask': '{ok} <b>Файл получен{len}.</b>\n'
                             '\n'
                             '{pen} <b>Отправьте фрагмент для обрезки (от - до):</b>\n'
                             '<b>Пример: 0:10-0:40 или 10-40</b>\n'
                             '<b>Одно число (например, 30) обрежет первые 30 секунд.</b>',
                  'cut_bad': '{cross} <b>Неверный формат. Напишите так: 0:10-0:40 или 10-40</b>',
                  'cut_order': '{cross} <b>Конец должен быть позже начала минимум на 1 секунду.</b>',
                  'cut_out': '{cross} <b>Конец выходит за длительность файла ({t}). Попробуйте ещё раз.</b>',
                  'cut_maxlen': '{cross} <b>Длина вырезаемого фрагмента — не более {mins} мин.</b>',
                  'cut_big': '{cross} <b>Этот файл больше {mb} МБ. Отправьте файл поменьше.</b>',
                  'cut_long': '{cross} <b>Максимальная длительность — {mins} мин.</b>',
                  'cut_making': '{wait} <b>Обрезаю...</b>',
                  'cut_done': '{done} <b>Ваш фрагмент готов</b> ({a} – {b}) @{bot}',
                  'cut_b_more': '✂️ Вырезать ещё фрагмент',
                  'cut_b_ios': '📱 Рингтон для iPhone (.m4r)',
                  'cut_b_again': 'Новый файл',
                  'cut_limit': '{cross} <b>Вы использовали дневной лимит: {limit} обрезок. Попробуйте '
                               'завтра.</b>',
                  'cut_fail': '{cross} <b>Не удалось обрезать аудио. Отправьте файл ещё раз.</b>',
                  'faq_title': '{faq_tv} <b>Центр помощи (FAQ)</b>\n\n<b>Выберите тему:</b>',
                  'faq_try': '▶️ Попробовать',
                  'faq_list': '⬅ К списку',
                  'faq_l_dl': '📥 Загрузки',
                  'faq_l_v2a': '🎬 Видео → MP3',
                  'faq_l_ads': '📢 Реклама',
                  'faq_l_pdf': '🖼 Фото → PDF',
                  'faq_l_fancy': '✨ Красивый текст',
                  'faq_l_vm': '🎙 Голос ⇄ MP3',
                  'faq_l_cut': '✂️ Обрезка аудио',
                  'faq_l_qr': '📺 QR-код',
                  'faq_l_stk': '🏷 Стикеры',
                  'faq_l_gift': '🎁 Подарок и лимит',
                  'faq_l_inv': '👥 Пригласить друзей',
                  'faq_l_add': '➕ Добавить бота',
                  'faq_l_help': '❗ Проблемы',
                  'faq_a_dl': '{dl_ic} <b>Как скачать видео?</b>\n'
                              '\n'
                              '{n1} <b>Отправьте ссылку прямо боту.</b>\n'
                              '{n2} <b>Бот скачает видео и пришлёт его вам.</b>\n'
                              '\n'
                              '{ok} <b>Поддерживаются: TikTok, Instagram, YouTube (обычные видео и Shorts), '
                              'Twitter (X), Facebook, Reddit, Twitch, Vimeo, SoundCloud, Threads и '
                              'другие.</b>\n'
                              '\n'
                              '{dl_ic} <b>{dl} загрузок в день — бесплатно (ежедневный подарок добавляет '
                              'ещё).</b>\n'
                              '{warn} <b>Файлы больше 50 МБ отправить нельзя из-за лимита Telegram.</b>',
                  'faq_a_v2a': '{v2a_ic} <b>Видео в MP3</b>\n'
                               '\n'
                               '{n1} <b>Отправьте боту любое видео со своего телефона.</b>\n'
                               '{n2} <b>Бот преобразует его в аудиофайл MP3 и пришлёт обратно.</b>',
                  'faq_a_ads': '{ads_ic} <b>Как заказать рекламу?</b>\n'
                               '\n'
                               '{n1} <b>Нажмите «Реклама и продвижение» в главном меню.</b>\n'
                               '{n2} <b>Отправьте пост, который хотите рекламировать.</b>\n'
                               '{n3} <b>Посмотрите цены, сообщите администратору, какой вариант вам нужен, и '
                               'откройте способы оплаты.</b>\n'
                               '{n4} <b>После оплаты отправьте скриншот платежа.</b>\n'
                               '\n'
                               '{clip} <b>В разделе «Мои объявления» виден статус ваших объявлений.</b>',
                  'faq_a_pdf': '{photo} <b>Фото в PDF</b>\n'
                               '\n'
                               '{n1} <b>Нажмите «Фото ➝ PDF».</b>\n'
                               '{n2} <b>Отправьте свои фото (до {pdf_photos}).</b>\n'
                               '{n3} <b>Когда закончите, выберите качество:</b>\n'
                               '<b>• Оригинальное качество: фото как есть (скриншоты и цветные '
                               'изображения)</b>\n'
                               '<b>• Скан: чистый чёрно-белый вид, как у сканера (фото документов и '
                               'книг)</b>\n'
                               '\n'
                               '{cal} <b>В день можно создать {pdf_daily} PDF.</b>',
                  'faq_a_fancy': '{pen} <b>Красивый текст</b>\n'
                                 '\n'
                                 '{n1} <b>Нажмите «Красивый текст».</b>\n'
                                 '{n2} <b>Отправьте своё имя или текст английскими буквами (до {fancy_max} '
                                 'символов).</b>\n'
                                 '{n3} <b>Бот оформит его во множестве стилей. Скопируйте '
                                 'понравившийся.</b>\n'
                                 '\n'
                                 '{bulb} <b>Удобно для имён, описаний профиля и постов в Telegram.</b>',
                  'faq_a_vm': '{mic1} <b>Голос ⇄ MP3</b>\n'
                              '\n'
                              '{hp} <b>Отправьте MP3 или аудиофайл ➝ получите голосовое сообщение.</b>\n'
                              '{mic1} <b>Отправьте голосовое сообщение ➝ получите MP3; бот спросит название '
                              '(/rnd — случайное название, /cancel — отмена).</b>\n'
                              '\n'
                              '<b>До {mb} МБ и {mins} мин., {vm_daily} конвертаций в день.</b>',
                  'faq_a_cut': '{cut_btn} <b>Обрезка аудио (рингтон)</b>\n'
                               '\n'
                               '{n1} <b>Отправьте MP3, аудиофайл или голосовое сообщение.</b>\n'
                               '{n2} <b>Напишите фрагмент для обрезки: 0:10-0:40 или 10-40 (одно число '
                               'обрезает с начала).</b>\n'
                               '{n3} <b>Вы получите вырезанный фрагмент; для фрагментов до 40 секунд есть '
                               'кнопка рингтона для iPhone (.m4r).</b>\n'
                               '\n'
                               '<b>До {mb} МБ и {mins} мин., {cut_daily} обрезок в день.</b>',
                  'faq_a_qr': '{qr_tv} <b>Создание QR-кодов</b>\n'
                              '\n'
                              '{n1} <b>Выберите тип: ссылка или текст, Wi-Fi, номер телефона, WhatsApp или '
                              'Telegram.</b>\n'
                              '{n2} <b>Отправьте содержимое и выберите цвет.</b>\n'
                              '{n3} <b>Вы получите изображение QR-кода; «Файлом» сохраняет полное '
                              'качество.</b>\n'
                              '\n'
                              '{lock} <b>Пароли от Wi-Fi не сохраняются.</b>\n'
                              '<b>До {qr_max} символов, {qr_daily} QR-кодов в день.</b>',
                  'faq_a_stk': '{art} <b>Фото в стикер</b>\n'
                               '\n'
                               '{n1} <b>Отправьте фото.</b>\n'
                               '{n2} <b>Выберите форму: фото целиком, квадрат или круг.</b>\n'
                               '{n3} <b>Вы получите стикер. Чтобы добавить его в свой стикерпак, нажмите '
                               '«Файлом» и отправьте его в @Stickers.</b>\n'
                               '\n'
                               '<b>До {mb} МБ, {stk_daily} стикеров в день.</b>',
                  'faq_a_gift': '{gift} <b>Ежедневный подарок и лимит загрузок</b>\n'
                                '\n'
                                '{dl_ic} <b>{dl} загрузок в день — бесплатно; лимит обновляется каждый '
                                'день.</b>\n'
                                '{gift} <b>Нажимайте «Ежедневный подарок» каждый день: вы получаете '
                                '+{gift_n} дополнительных загрузок.</b>\n'
                                '{fire} <b>Нажимайте {days} дней подряд, и вы получите ещё +{streak}.</b>',
                  'faq_a_inv': '{inv_ic} <b>Приглашайте друзей и выигрывайте</b>\n'
                               '\n'
                               '{n1} <b>Нажмите «Пригласить друзей» и поделитесь своей ссылкой.</b>\n'
                               '{n2} <b>Друзья, которые присоединятся по вашей ссылке, засчитываются '
                               'вам.</b>\n'
                               '{n3} <b>Три лучших приглашающих недели получают призы.</b>\n'
                               '\n'
                               '{wait} <b>Конкурс заканчивается в воскресенье в 21:00 (по времени Эфиопии), '
                               'после чего начинается новая неделя.</b>',
                  'faq_a_add': '{add_ic} <b>Добавление бота в чат</b>\n'
                               '\n'
                               '<b>Нажмите «Добавить бота в чат» в главном меню, затем выберите нужную '
                               'группу.</b>',
                  'faq_a_help': '{faq_tv} <b>Что-то не работает?</b>\n'
                                '\n'
                                '{dl_ic} <b>Если загрузка не удалась:</b>\n'
                                '<b>• Проверьте, что ссылка полная и правильная.</b>\n'
                                '<b>• Проверьте, что видео не приватное и не удалено.</b>\n'
                                '<b>• Проверьте, что вы не использовали сегодняшний бесплатный лимит '
                                '({dl}).</b>\n'
                                '<b>• Файлы больше 50 МБ отправить нельзя.</b>\n'
                                '<b>• Немного подождите и попробуйте снова.</b>\n'
                                '\n'
                                '<b>💎 Преимущества Pro:</b>\n'
                                '<b>• Скачивание с YouTube</b>\n'
                                '<b>• Качество до 1080p (бесплатно — до 720p)</b>\n'
                                '<b>• Видео в MP3 (до 100 МБ)</b>\n'
                                '<b>• Длинные видео и большие файлы</b>\n'
                                '<b>• Повышенные дневные лимиты</b>\n'
                                '\n'
                                '<b>Подробности читайте в канале:</b>\n'
                                'https://t.me/Ads_poster1botChannel\n'
                                '\n'
                                '{chat} <b>Не получается? Нажмите «Поддержка и помощь» и напишите '
                                'администратору.</b>',
                  'vm_intro': '{mic1} <b>Голос ⇄ MP3</b> {hp} <b>| Голос</b> {mic2} <b>⇄ MP3</b>\n'
                              '\n'
                              '<b>Отправьте файл, бот сам определит тип:</b>\n'
                              '{mic1} <b>Голосовое сообщение ➝ файл MP3</b>\n'
                              '\n'
                              '<b>До {mb} МБ и {mins} мин.</b>\n'
                              '\n'
                              '{hp} {again}{mic1}',
                  'vm_name': '{ok} <b>Ваше голосовое сообщение получено!</b>\n'
                             '\n'
                             '{pen} <b>Введите название для файла MP3:</b>\n'
                             '<b>или нажмите «Случайное название».</b>',
                  'vm_making': '{wait} <b>Обрабатываю...</b>',
                  'vm_done_mp3': '{done} <b>Ваш файл MP3 готов</b> @{bot}\n\n{hp} {again}{mic1}',
                  'vm_done_voice': '{done} <b>Ваше голосовое сообщение готово</b> @{bot}\n'
                                   '\n'
                                   '{hp} {again}{mic1}',
                  'vm_big': '{cross} <b>Файл больше {mb} МБ.</b>',
                  'vm_long': '{cross} <b>Длительность превышает {mins} мин.</b>',
                  'vm_resbig': '{cross} <b>Это аудио слишком длинное: результат был бы больше 50 МБ (лимит '
                               'Telegram).</b>',
                  'vm_notaudio': '<b>Отправьте файл MP3 / аудиофайл или голосовое сообщение.</b>',
                  'vm_fail': '{cross} <b>Не удалось конвертировать. Попробуйте другой файл.</b>',
                  'vm_limit': '{cross} <b>Вы использовали лимит сегодня: {limit} раз.</b>\n'
                              '\n'
                              '<b>Попробуйте завтра (после полуночи по времени Эфиопии).</b>',
                  'vm_again': 'Новый файл',
                  'vm_random': '🎲 Случайное название',
                  'vm_cancel': 'Отмена',
                  'svc_fancy': 'Красивый текст',
                  'f_intro': '{pen} <b>Красивый текст</b>\n'
                             '\n'
                             '{art} <b>Сделайте своё имя красивым:</b>\n'
                             '\n'
                             '<b>Введите своё имя или любой текст английскими буквами.</b>\n'
                             '<b>Пример: Mame ➝ 𝓜𝓪𝓶𝓮 · 𝐌𝐚𝐦𝐞 · мαмє · ᴍᴀᴍᴇ и многое другое....</b>\n'
                             '<b>Нажмите на понравившийся стиль, чтобы скопировать его.</b> {hundred}',
                  'f_result': '{art} <b>Вот что получилось:</b>',
                  'f_tap': '{hundred} <b>Нажмите на понравившийся стиль, чтобы скопировать его.</b>',
                  'f_nolatin': '<b>Амхарские буквы не меняются; для них доступны только украшения.</b>',
                  'f_long': '<b>Слишком длинный текст. Уложитесь в {max} символов.</b>',
                  'f_again': 'Новый текст',
                  'f_back': 'К другим сервисам',
                  'svc_gift': 'Ежедневный подарок',
                  'intro': '{photo} <b>Фото ➝</b> {pdf} <b>PDF</b>\n'
                           '\n'
                           '<b>Отправьте свои фото (до {max}).</b>\n'
                           '<b>Для наилучшего качества отправляйте их как файл (документ).</b>\n'
                           '<b>Когда закончите, нажмите «Создать PDF».</b>',
                  'status': '{photo} <b>Получено фото: {n} / {max}</b>\n'
                            '\n'
                            '<b>Можете отправить ещё или нажать «Создать PDF».</b>',
                  'choose': '{pdf} <b>Выберите тип PDF:</b>\n'
                            '\n'
                            '{photo} <b>Оригинальное качество — фото как есть</b>\n'
                            '{pdf} <b>Скан — чёрно-белый, яркий и чёткий (для документов)</b>',
                  'making': '{wait} <b>Создаю ваш PDF...</b>',
                  'ready': '{done} <b>Ваш PDF готов — страниц: {pages}</b>\n\n<b>@{bot}</b>',
                  'skipped': '\n<b>⚠️ Не удалось прочитать файлов: {k} (пропущены).</b>',
                  'cancelled': '{trash} <b>Отменено.</b>',
                  'too_many': '<b>⚠️ Максимум — {max} фото.</b>',
                  'too_big': '<b>⚠️ Этот файл больше 20 МБ. Отправьте файл поменьше.</b>',
                  'only_photos': '<b>⚠️ Отправляйте только фото.</b>',
                  'no_photos': 'Сначала отправьте несколько фото',
                  'expired': 'Сессия истекла, начните заново',
                  'limit': '<b>⛔ Вы использовали дневной лимит: {limit} PDF.</b>\n'
                           '\n'
                           '<b>Попробуйте завтра (лимит обновляется в полночь по времени Эфиопии).</b>',
                  'fail': '<b>💔 Не удалось создать PDF. Отправьте фото ещё раз.</b>',
                  'b_done': 'Создать PDF',
                  'b_undo': 'Удалить последнее',
                  'b_clear': 'Очистить всё',
                  'b_cancel': 'Отмена',
                  'b_orig': 'Оригинальное качество',
                  'b_scan': 'Скан (Ч/Б)',
                  'b_new': 'Новый PDF',
                  'b_share': 'Поделиться ботом 🚀',
                  'share_text': '🔥 Превращайте фото в PDF и скачивайте видео бесплатно! Попробуйте этого '
                                'бота:',
                  'gift_new': '{gift} <b>Ежедневный подарок</b>\n'
                              '\n'
                              '{ok} <b>Сегодня вы получили +{amount} дополнительных загрузок!</b>\n'
                              '\n'
                              '<b>🔥 Серия: день {day} / {days}</b>\n'
                              '<b>Каждый {days}-й день подряд вы получаете ещё +{bonus}.</b>\n'
                              '\n'
                              '<b>📥 Сегодня: {used} / {limit}</b>\n'
                              '<b>Возвращайтесь завтра!</b>',
                  'gift_again': '{gift} <b>Ежедневный подарок</b>\n'
                                '\n'
                                '<b>Вы уже забрали сегодняшний подарок ✅</b>\n'
                                '\n'
                                '<b>🔥 Серия: день {day} / {days}</b>\n'
                                '<b>📥 Сегодня: {used} / {limit}</b>\n'
                                '\n'
                                '<b>Возвращайтесь завтра (после полуночи по времени Эфиопии)!</b>'},
        'ads': {'intro': '[ad] <b>Реклама на канале @mame_posts</b>\n'
                         '\n'
                         '⏱ <b>Как долго ваше объявление должно оставаться на канале?</b>\n'
                         '\n'
                         '[down] Выберите ниже',
                'pay_choose': '[card] <b>Выберите способ оплаты</b>\n'
                              '\n'
                              '⏱ Срок: <b>{hours} ч.</b>\n'
                              '[money] Стоимость: <b>{price}</b>\n'
                              '\n'
                              '[down] Выберите ниже',
                'pay_cbe': '[bank] <b>Commercial Bank of Ethiopia (CBE)</b>\n'
                           '<code>1000528274394</code>\n'
                           '\n'
                           'Mohammed Seid\n'
                           '\n'
                           '[money] Сумма: <b>{price}</b>\n'
                           '\n'
                           '[cam] <b>После оплаты отправьте сюда скриншот платежа.</b>',
                'pay_tele': '[tele] <b>TELEBIRR</b>\n'
                            '<code>+251963266849</code>\n'
                            '\n'
                            '[money] Сумма: <b>{price}</b>\n'
                            '\n'
                            '[cam] <b>После оплаты отправьте сюда скриншот платежа.</b>',
                'ask_post': '[ok] <b>Скриншот получен!</b>\n'
                            '\n'
                            '[down] Теперь отправьте <b>пост</b>, который хотите рекламировать (текст, фото '
                            'или видео).',
                'ask_post_neg': '⏱ <b>12 часов — договорная цена</b>\n'
                                '\n'
                                'Цену вы согласуете с администратором.\n'
                                '\n'
                                '[down] Отправьте <b>пост</b>, который хотите рекламировать (текст, фото или '
                                'видео).',
                'received': '[ok] <b>Заказ №{n} принят!</b>\n'
                            '\n'
                            'Подождите, пока администратор проверит вашу оплату и пост. Мы сообщим результат '
                            'здесь.',
                'received_neg': '[ok] <b>Заказ №{n} отправлен администратору!</b>\n'
                                '\n'
                                'Администратор свяжется с вами, чтобы согласовать цену.',
                'scheduled': '[ok] <b>Ваше объявление одобрено!</b>\n'
                             '\n'
                             '🗓 Будет опубликовано: <b>{when}</b> (по времени Эфиопии)\n'
                             '⏱ Срок: <b>{hours} ч.</b>',
                'posted': '🎉 <b>Ваше объявление уже опубликовано на @mame_posts!</b>\n'
                          '\n'
                          '⏱ Срок: <b>{hours} ч.</b>\n'
                          '🔗 {link}\n'
                          '\n'
                          'Спасибо!',
                'rejected': '❌ <b>Заказ №{n} не одобрен.</b>\n'
                            '\n'
                            'Напишите сообщение здесь, чтобы узнать подробности у администратора.',
                'expired': '⏰ <b>Срок вашего объявления истёк</b> (заказ №{n})\n'
                           '\n'
                           'Спасибо! Чтобы заказать рекламу снова, нажмите «Реклама и продвижение» в меню.',
                'cancelled': '❎ <b>Отменено.</b>',
                'bad_receipt': '❌ <b>Отправьте скриншот платежа как фото или нажмите «Отмена».</b>',
                'session': '⌛ Сессия истекла. Нажмите «Реклама и продвижение» в меню ещё раз.',
                'dur12': '12 часов — 400 ETB',
                'dur24': '24 часа — 500 ETB',
                'dur48': '48 часов — 700 ETB',
                'cbe': 'Commercial Bank (CBE)',
                'tele': 'TELEBIRR',
                'cancel': '❌ Отмена',
                'back': '⬅️ Назад',
                'txid_checking': '[wait] <b>Проверяю ваш платёж...</b>',
                'txid_wait': '⏳ <b>Подождите, ваш платёж проверяется.</b>',
                'scr_ok': '[ok] <b>Платёж получен!</b>\n'
                          '\n'
                          '[down] Теперь отправьте <b>пост</b>, который хотите рекламировать (текст, фото '
                          'или видео).',
                'scr_notreceipt': '❌ <b>Это не похоже на квитанцию об оплате.</b>\n'
                                  '\n'
                                  'Отправьте скриншот платежа. (Осталось попыток: {left})',
                'scr_wrong': '❌ <b>Похоже, платёж пошёл не на тот счёт.</b>\n'
                             '\n'
                             'Оплатите на счёт, указанный выше, и отправьте скриншот. (Осталось попыток: '
                             '{left})',
                'scr_low': '❌ <b>Оплаченная сумма меньше стоимости.</b>\n'
                           '\n'
                           'Оплатите полную сумму и отправьте скриншот. (Осталось попыток: {left})',
                'scr_old': '❌ <b>Эта квитанция слишком старая.</b>\n'
                           '\n'
                           'Отправьте скриншот только что совершённого платежа. (Осталось попыток: {left})',
                'scr_dup': '❌ <b>Эта квитанция уже использована.</b>\n'
                           '\n'
                           'Если вы совершили новый платёж, отправьте его скриншот. (Осталось попыток: '
                           '{left})',
                'txid_blocked': '⛔ <b>Нам не удалось подтвердить ваш платёж.</b>\n'
                                '\n'
                                'Если вы действительно оплатили, отправьте скриншот квитанции сюда, в бот, и '
                                'администратор проверит его.'},
        'x': {'share_btn': '🔗 Поделиться ботом 🚀',
              'share_text': 'Попробуйте этого крутого бота-загрузчика!🔥',
              'max_video': '⚠️ <b>Максимальный размер видео: {mb} МБ</b>',
              'join_alert': '❌ Сначала подпишитесь на каналы!',
              'join_fail': '⚠️ Не удалось проверить подписку на канал.',
              'lang_na': 'Язык недоступен.',
              'placeholder': 'Отправьте ссылку 🔗',
              'banned': '🚫 Вы заблокированы.',
              'none': 'нет',
              'st_title': 'Мой статус и статистика',
              'st_user': 'Имя пользователя',
              'st_msgs': 'Ваши сообщения',
              'st_total': 'Пользователей бота',
              'st_active': 'Активность: высокая',
              'today': 'Сегодня:',
              'audio_cap': 'Извлечённое аудио (MP3)|Скачано через',
              'cmds': ['Запустить бота',
                       'Главное меню',
                       'Мой статус',
                       'Тарифы на рекламу',
                       'Способы оплаты',
                       'Пригласить друзей и выиграть',
                       'Помощь и поддержка',
                       'Центр помощи (FAQ)',
                       'Подключить Pro 💎']}},
 'tr': {'main': {'btn_add': 'Botu sohbete ekle',
                 'btn_order': 'Reklam ve tanıtım',
                 'btn_price': 'Fiyatlar',
                 'btn_payment': 'Ödeme yöntemi',
                 'btn_status': 'Durumum ve istatistiklerim',
                 'btn_lang': 'Language | ቋንቋ',
                 'btn_support': 'Destek ve yardım',
                 'btn_back': 'Menüye dön',
                 'done_msg': '✅ <b>Tamam! Diliniz ayarlandı.</b>',
                 'loading': '<tg-emoji emoji-id="5305254783542667121">⏳</tg-emoji> <b>Yükleniyor, lütfen '
                            'bekleyin...</b>',
                 'video_converted': '<tg-emoji emoji-id="5305534793935527938">🎵</tg-emoji> <b>Çıkarılan '
                                    'ses</b>\n'
                                    '\n'
                                    '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Şununla '
                                    'dönüştürüldü:</b> @{bot_username} & @mame_posts',
                 'video_downloaded': '🚀 <b>Şununla indirildi:</b> @{bot_username} & @mame_posts\n'
                                     '\n'
                                     '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>İyi '
                                     'seyirler!</b>',
                 'size_limit': "⚠️ <b>Dosya 50 MB'tan büyük! Telegram sınırı aşıldı.</b>",
                 'fail_download': '💔 <b>Dosya indirilemedi! Bağlantının herkese açık olduğundan emin '
                                  'olun.</b>',
                 'photo_download': '📸 <b>Fotoğraf indirildi</b>\n'
                                   '\n'
                                   '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Şununla '
                                   'indirildi:</b> @{bot_username}',
                 'welcome': '<b>Bot hizmetleri:</b> <tg-emoji emoji-id="5305739801314501775">ℹ️</tg-emoji>\n'
                            '\n'
                            '<tg-emoji emoji-id="5260726538302660868">✅</tg-emoji> <b>Tüm sosyal medyadan '
                            'filigransız video indirin,</b>\n'
                            '<tg-emoji emoji-id="5260726538302660868">✅</tg-emoji> <b>Videoyu sese '
                            'dönüştürün,</b>\n'
                            '<tg-emoji emoji-id="5321004106494526877">🎤</tg-emoji> <b>Ses ⇄ MP3</b>\n'
                            '<tg-emoji emoji-id="5257974976094412956">🖼</tg-emoji> <b>Fotoğraf ➝ PDF</b>\n'
                            '<tg-emoji emoji-id="5884290437459480896">📸</tg-emoji> <b>QR kod oluşturucu</b>\n'
                            '<tg-emoji emoji-id="5305789043114549850">✍️</tg-emoji> <b>Süslü yazı</b>\n'
                            '<tg-emoji emoji-id="5039789890133296083">💰</tg-emoji> <b>Haftalık yarışmalar ve '
                            'ödüller,</b>\n'
                            '<tg-emoji emoji-id="5041975203853239332">🎁</tg-emoji> <b>Günlük hediyeler.</b>\n'
                            '\n'
                            '<b>Ve daha birçok hizmet.</b> <tg-emoji '
                            'emoji-id="5199785165735367039">⚡️</tg-emoji>',
                 'price': '<tg-emoji emoji-id="5447458260200214425">💰</tg-emoji> <b>Reklam fiyatları</b>\n'
                          '\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 12 saat — <b>pazarlıklı, '
                          'ETB</b>\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 24 saat — <b>500 ETB</b>\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 48 saat — <b>700 ETB</b>\n'
                          '\n'
                          'Planınızı seçin ve ödeme yöntemine geçin <tg-emoji '
                          'emoji-id="5463249828450424568">🤝</tg-emoji>',
                 'order': '<tg-emoji emoji-id="5197304993920616826">📢</tg-emoji> <b>@mame_posts kanalında '
                          'reklam vermek için</b>\n'
                          '\n'
                          '<tg-emoji emoji-id="5305634553140912174">👇</tg-emoji> Aşağıya reklam gönderinizi '
                          'gönderin ve fiyatlarımıza bakın <tg-emoji '
                          'emoji-id="5305739801314501775">ℹ️</tg-emoji>',
                 'payment': '<tg-emoji emoji-id="5186349709169525403">💳</tg-emoji> <b>Ödeme yöntemi</b>\n'
                            '\n'
                            '<tg-emoji emoji-id="5961054379350955385">🏦</tg-emoji> <b>Commercial Bank of '
                            'Ethiopia (CBE)</b>\n'
                            '<code>1000528274394</code>\n'
                            '\n'
                            'Mohammed Seid\n'
                            '\n'
                            '<tg-emoji emoji-id="5960632377339285724">📱</tg-emoji> <b>TELEBIRR</b>\n'
                            '<code>+251963266849</code>\n'
                            '\n'
                            '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Ödemeden sonra '
                            'makbuzun ekran görüntüsünü gönderin!</b>',
                 'support': '<tg-emoji emoji-id="5305545479814161889">💬</tg-emoji> <b>Destek ve yardım</b>\n'
                            '\n'
                            '<tg-emoji emoji-id="5305655375142364109">📺</tg-emoji> <b>Video/fotoğraf '
                            'indirmek için:</b> TikTok, Instagram, Facebook, Reddit, Twitch, Vimeo, '
                            'SoundCloud, Threads vb. bağlantıları gönderin.\n'
                            '\n'
                            '<tg-emoji emoji-id="5305289658677108341">📹</tg-emoji> <b>Videodan sese:</b> MP3 '
                            'almak için herhangi bir video gönderin.\n'
                            '\n'
                            '<tg-emoji emoji-id="5949327894567195412">👩\u200d💻</tg-emoji> Yöneticiye ulaşmak '
                            'için buraya mesaj yazabilirsiniz.',
                 'msg_received': '✅ Mesaj alındı. Gerekirse yönetici yanıt verecek.',
                 'joined_ok': '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Kanala '
                              'katıldınız.</b>\n'
                              '\n'
                              'Lütfen bağlantınızı tekrar gönderin.',
                 'tg_limit': "⚠️ <b>Telegram botları 20 MB'tan büyük videoları indiremez.</b>",
                 'limit_reached': '⛔ <b>Bugünkü {limit} indirme/dönüştürme hakkınızı kullandınız.</b>\n'
                                  '\n'
                                  'Yarın tekrar deneyin (Etiyopya saatiyle gece yarısı sıfırlanır).',
                 'btn_invite': 'Arkadaşlarını davet et',
                 'btn_myads': '📋 Reklamlarım',
                 'btn_services': 'Diğer hizmetler',
                 'btn_gift': 'Günlük hediye',
                 'btn_cancel': 'İptal',
                 'btn_pdf': 'Fotoğraf ➝ PDF',
                 'joined_pdf': '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Kanala '
                               'katıldınız.</b>\n'
                               '\n'
                               "<b>Fotoğraf ➝ PDF'ye tekrar basın; fotoğrafları zaten gönderdiyseniz «PDF "
                               'oluştur»a basın.</b>',
                 'price_users': '👥 <b>{n}+ kullanıcı</b> bu botu zaten kullanıyor'},
        'force': ('<tg-emoji emoji-id="6034962180875490251">🔒</tg-emoji> <b>Botu kullanmak için aşağıdaki '
                  'kanallara katılmalısınız!</b>\n'
                  '\n'
                  '1️⃣ <tg-emoji emoji-id="5267442591548320083">📢</tg-emoji> <b>Kanala Katıl\'a basın:</b>\n'
                  '2️⃣ <tg-emoji emoji-id="5305749202997911340">✅</tg-emoji> <b>«Katıldım»a basın ve '
                  'bağlantınızı tekrar gönderin!</b>',
                  'Kanala Katıl',
                  'Katıldım'),
        'usage': ('Bugünkü kullanım', '{n} gün kaldı', '💎 Daha yüksek limit mi? /pro'),
        'faq': 'Yardım Merkezi',
        'yt': '▶️ <b>YouTube indirmeleri yalnızca Pro üyelere özeldir.</b>\n'
              '\n'
              '💎 Pro olmak için aşağıya dokunun.',
        'long': '⏱ <b>Bu video {mins} dakikadan uzun.</b> Lütfen daha kısa bir video deneyin.',
        'unsup': '⚠️ <b>Üzgünüz, bu bağlantı desteklenmiyor.</b>\n'
                 '\n'
                 'Bot yalnızca TikTok, Instagram, YouTube, Facebook, Twitter (X) ve Vimeo gibi desteklenen '
                 'sitelerin videolarını indirir.\n'
                 '\n'
                 "❓ Daha fazla yardım için Yardım Merkezi'ne basın.",
        'dlx': {'checking': '🔎 <b>Bağlantı kontrol ediliyor...</b>',
                'pick': '🎬 <b>{title}</b>\n'
                        '⏱ {dur}\n'
                        '\n'
                        '<b>Kalite seçin 👇</b>\n'
                        '<i>Dosya {cap} boyutundan büyükse kalite otomatik olarak düşürülür.</i>',
                'yt_pro': '▶️ <b>YouTube indirmeleri yalnızca Pro üyelere özeldir.</b>\n'
                          '\n'
                          '💎 Pro: HD kalite, uzun videolar ve daha yüksek günlük limitler.',
                'yt_fail': '⚠️ <b>YouTube şu anda erişilemiyor.</b>\n'
                           '\n'
                           'Lütfen daha sonra tekrar deneyin. (Günlük limitinizden düşülmedi)',
                'live': '⚠️ <b>Canlı yayınlar indirilemez.</b>',
                'too_long': '⚠️ <b>Bu video {mins} dakikadan uzun ve indirilemez.</b>',
                'expired': '⏳ Süresi doldu. Lütfen bağlantıyı tekrar gönderin.',
                'busy': '⏳ Zaten işleniyor, lütfen bekleyin.',
                'lock': '🔒 {h}p üzeri kaliteler yalnızca Pro üyelere özeldir.',
                'lock_msg': '💎 <b>HD kalite Pro üyelere özeldir.</b>',
                'lock_btn': '🔒 {h}p · Pro',
                'down': "ℹ️ <b>Dosya {cap} boyutundan büyük olduğu için kalite {h}p'ye düşürüldü.</b>",
                'too_big': '⚠️ <b>Dosya {cap} boyutundan büyük ve gönderilemiyor.</b>\n'
                           '\n'
                           'Daha düşük kalite veya MP3 seçin.',
                'no_subs': 'ℹ️ Bu dil için altyazı bulunamadı.',
                'thumb_fail': '⚠️ Küçük resim alınamadı.',
                'mp3': '🎵 MP3',
                'thumb': '🖼 Küçük resim',
                'cancel': '❌ İptal',
                'auto': 'otomatik'},
        'growth': {'invite': '{gift} <b>Arkadaşlarını davet et — ödül kazan!</b>\n'
                             '\n'
                             "<b>Arkadaşlarını bağlantınla davet et. Haftanın ilk 3'ü kazanır:</b>\n"
                             '\n'
                             '{gold} <b>1. — {p1}</b>\n'
                             '{silver} <b>2. — {p2}</b>\n'
                             '{bronze} <b>3. — {p3}</b>\n'
                             '<b>4. ve 5. — 1 günlük 💎 Pro hediye</b>\n'
                             '\n'
                             '💎 <a href="https://t.me/Ads_poster1botChannel/15">Pro avantajları</a>\n'
                             '\n'
                             '{linkp} <b>Bağlantın:</b>\n'
                             '<code>{link}</code>\n'
                             '\n'
                             '{users} <b>Davet edilen arkadaş: {total} (bu hafta: {week})</b>\n'
                             '\n'
                             "{trophy} <b>Haftanın ilk {top}'i</b>\n"
                             '\n'
                             '{board}\n'
                             '\n'
                             '{pin} <b>Sıran: {myrank}</b>\n'
                             "{hourglass} <b>Yarışma Pazar 21:00'de bitiyor (kalan süre: {left})</b>",
                   'empty': '<b>Henüz kimse kimseyi davet etmedi — ilk sen ol! 🚀</b>',
                   'rank': '#{r}',
                   'people': '{n} arkadaş',
                   'left': '{d}g {h}s',
                   'card': '{n} ETB kart',
                   'pro_gift': '+ {d} gün 💎 Pro',
                   'share_btn': '📤 Bağlantımı paylaş',
                   'share_text': '🔥 İstediğin videoyu ücretsiz indir! Bu botu dene:',
                   'joined': '🎉 <b>Bağlantınla yeni bir arkadaş katıldı!</b>\n'
                             '<b>{who}</b>\n'
                             '\n'
                             '<b>👥 Toplam davet: {total}</b>',
                   'ann_title': '{trophy} <b>Haftanın kazananları!</b>',
                   'ann_new': '🚀 <b>Yeni bir hafta başladı! Arkadaşlarını davet et ve kazan.</b>',
                   'invite_btn': '🎁 Arkadaşlarını davet et',
                   'myads_title': '📋 <b>Reklamlarım</b>',
                   'myads_none': '<b>Henüz reklamınız yok.</b>',
                   'again': '🔄 Tekrar sipariş ver',
                   'st': {'pending': '⏳ Yönetici bekleniyor',
                          'scheduled': '🗓 Planlandı: {t}',
                          'posted': '🟢 {t} tarihine kadar yayında',
                          'expired': '✔️ Tamamlandı',
                          'removed': '✔️ Tamamlandı',
                          'rejected': '❌ Reddedildi',
                          'cancelled': '❌ İptal edildi'},
                   'hours': 's'},
        'pro_support': '🆘 <b>Ödeme desteği</b>\n'
                       '\n'
                       'Bir sorun olduysa veya ödediğiniz şeyi almadıysanız yöneticiye şunları gönderin:\n'
                       '• Stars miktarı ve tarih\n'
                       '• Telegram kimliğiniz: <code>{uid}</code>\n'
                       '\n'
                       'Sorunu çözeceğiz veya iade edeceğiz.',
        'pro_refund': '↩️ <b>Ödemeniz iade edildi.</b> Pro kaldırıldı.',
        'pro': {'info': "{e_gem} <b>Pro'ya geç</b>\n"
                        '\n'
                        '<b>Pro avantajları:</b>\n'
                        '{lines}\n'
                        '\n'
                        '{status}\n'
                        '\n'
                        'Bir plan seçin 👇',
                'l_dl': '{e_dl} Günde {n} indirme',
                'l_yt': '▶️ YouTube indirmeleri',
                'l_hd': "{e_hd} {hd}p'ye kadar HD video",
                'l_long': '⏱ {mins} dakikaya kadar video (en fazla {gb} GB)',
                'l_v2a': "🎞➝{e_audio} {mb} MB'a kadar videodan sese",
                'l_vm': '{e_audio} {mins} dakikaya kadar Ses ⇄ MP3',
                'l_vm_big': "{e_audio} {mins} dakika ve {mb} MB'a kadar Ses ⇄ MP3",
                'l_pdf': '{e_pdf} {photos} fotoğrafa kadar Fotoğraf ➝ PDF',
                'l_qr': '{e_tools} Günde {n} QR kod',
                'l_stk': '{e_tools} Günde {n} fotoğraf ➝ çıkartma',
                'l_cut': '{e_tools} Sınırsız ses kesme',
                'l_prio': '{e_bolt} Öncelikli hızlı indirme',
                'active': '{e_ok} <b>Pro üyesisiniz</b> — <b>{date}</b> tarihine kadar',
                'free': '🆓 Ücretsiz plandasınız.',
                'btn_star': '{days} gün · {n} Stars',
                'btn_man': '{days} gün · {n} ETB',
                'btn_back': '⬅️ Geri',
                'btn_cancel': '❌ İptal',
                'inv_title': 'Pro — {days} gün',
                'inv_desc': '{days} gün boyunca daha yüksek günlük limitler, HD video ve daha uzun ses.',
                'man': '🏦 <b>Manuel ödeme — {days} gün ({n} ETB)</b>\n'
                       '\n'
                       '🏦 <b>Commercial Bank of Ethiopia (CBE)</b>\n'
                       '<code>{cbe}</code>\n'
                       '{name}\n'
                       '\n'
                       '📱 <b>Telebirr</b>\n'
                       '<code>{tele}</code>\n'
                       '\n'
                       '✅ Ödemeden sonra <b>makbuzun ekran görüntüsünü buraya gönderin.</b>\n'
                       'Onayladığımız anda Pro etkinleşir.',
                'man_wait': "✅ Makbuz alındı. Kısa sürede onaylayıp Pro'yu etkinleştireceğiz — size mesaj "
                            'gelecek.',
                'granted': '🎉 <b>Pro etkinleştirildi!</b> <b>{date}</b> tarihine kadar keyfini çıkarın. '
                           "/status'a bakın.",
                'rejected': '❌ Ödemenizi doğrulayamadık. Bir hata varsa /help kullanın.',
                'cancelled': 'İptal edildi.'},
        'pro_exp': ('⏳ <b>Pro üyeliğiniz {n} gün sonra bitiyor ({date}).</b>\n'
                    '\n'
                    'Şimdi yenileyin, günler mevcut bitiş tarihinize eklenir.',
                    '⌛ <b>Pro üyeliğiniz sona erdi.</b>\n'
                    '\n'
                    'HD kalite ve yüksek limitler için aşağıdan yenileyin.'),
        'tools': {'svc_title': '{svc} <b>Diğer hizmetler</b>\n\n<b>Bir hizmet seçin:</b>',
                  'svc_pdf': 'Fotoğraf ➝ PDF',
                  'svc_vm': 'Ses ⇄ MP3',
                  'svc_qr': 'QR Kod Oluşturucu',
                  'qr_title': '{qr_tv} <b>QR Kod Oluşturucu</b>\n\n<b>QR türünü seçin:</b>',
                  'qr_t_link': '🔗 Bağlantı veya metin',
                  'qr_t_wifi': '📶 Wi-Fi',
                  'qr_t_phone': '📞 Telefon numarası',
                  'qr_t_wa': '💬 WhatsApp',
                  'qr_t_tg': '✈️ Telegram',
                  'qr_ask_link': '{pen} <b>Bir bağlantı veya metin gönderin:</b>\n'
                                 '\n'
                                 '<b>En fazla {max} karakter.</b>',
                  'qr_ask_wifi': '{pen} <b>Wi-Fi adını (SSID) gönderin:</b>',
                  'qr_ask_pass': '{pen} <b>Wi-Fi şifresini gönderin:</b>\n'
                                 '\n'
                                 '<b>Açık bir ağ için - gönderin</b>\n'
                                 '<b>🔒 Şifre kaydedilmez ve bot mesajınızı siler.</b>',
                  'qr_ask_phone': '{pen} <b>Telefon numarasını gönderin:</b>\n\n<b>Örnek: +251911234567</b>',
                  'qr_ask_wa': '{pen} <b>WhatsApp numarasını gönderin:</b>\n'
                               '\n'
                               '<b>Örnek: +251911234567 veya 0911234567</b>',
                  'qr_ask_tg': '{pen} <b>Bir Telegram @kullanıcı adı veya t.me bağlantısı gönderin:</b>\n'
                               '\n'
                               '<b>Örnek: @mame_posts</b>',
                  'qr_long': '{cross} <b>Bu metin çok uzun. En fazla {max} karakter olabilir.</b>',
                  'qr_bad_wifi': '{cross} <b>Ad boş veya 32 karakterden uzun.</b>',
                  'qr_bad_pass': '{cross} <b>Şifre 8 ile 63 karakter arasında olmalıdır (açık ağ için - '
                                 'gönderin).</b>',
                  'qr_bad_phone': '{cross} <b>Bu geçerli bir telefon numarası değil. Tekrar deneyin.</b>',
                  'qr_bad_tg': '{cross} <b>Bu geçerli bir @kullanıcı adı veya t.me bağlantısı değil. Tekrar '
                               'deneyin.</b>',
                  'qr_color': '{art} <b>QR rengini seçin:</b>',
                  'qr_c_k': '⚫ Siyah',
                  'qr_c_b': '🔵 Mavi',
                  'qr_c_g': '🟢 Yeşil',
                  'qr_c_r': '🔴 Kırmızı',
                  'qr_making': '{wait} <b>Hazırlanıyor...</b>',
                  'qr_done': '{done} <b>QR kodunuz hazır</b> @{bot}\n'
                             '\n'
                             '<b>⚠️ Bir bağlantıyı taramadan önce kontrol edin.</b>',
                  'qr_b_file': '📎 Dosya olarak (kaliteyi korur)',
                  'qr_b_again': 'Yeni QR',
                  'qr_limit': '{cross} <b>Bugünkü {limit} QR kod hakkınızı kullandınız. Yarın tekrar '
                              'deneyin.</b>',
                  'qr_fail': '{cross} <b>QR kod oluşturulamadı. Lütfen tekrar deneyin.</b>',
                  'svc_stk': 'Fotoğraf ➝ Çıkartma',
                  'stk_intro': '{art} <b>Fotoğraf ➝ Çıkartma</b>\n'
                               '\n'
                               '<b>Bir fotoğraf gönderin, onu çıkartmaya (512 piksel WebP) '
                               'dönüştüreyim.</b>\n'
                               '\n'
                               "<b>Fotoğraf 20 MB'tan küçük olmalıdır.</b>",
                  'stk_style': '{art} <b>Çıkartma şeklini seçin:</b>',
                  'stk_s_full': '🖼 Tüm fotoğraf',
                  'stk_s_square': '⬛ Kare',
                  'stk_s_round': '⭕ Yuvarlak',
                  'stk_making': '{wait} <b>Hazırlanıyor...</b>',
                  'stk_done': '{done} <b>Çıkartmanız hazır</b> @{bot}\n'
                              '\n'
                              '<b>💡 Kendi çıkartma paketinize eklemek için «Dosya olarak» düğmesine basın ve '
                              "dosyayı @Stickers'a gönderin.</b>",
                  'stk_b_file': '📎 Dosya olarak (@Stickers için)',
                  'stk_b_again': 'Yeni çıkartma',
                  'stk_big': "{cross} <b>Bu fotoğraf 20 MB'tan büyük. Lütfen daha küçük bir tane "
                             'gönderin.</b>',
                  'stk_limit': '{cross} <b>Bugünkü {limit} çıkartma hakkınızı kullandınız. Yarın tekrar '
                               'deneyin.</b>',
                  'stk_fail': '{cross} <b>Çıkartma oluşturulamadı. Başka bir fotoğraf deneyin.</b>',
                  'svc_cut': 'Ses Kesici 🎧',
                  'cut_intro': '{cut_tv} <b>Ses Kesici | Zil sesi</b>\n'
                               '\n'
                               '<b>Bir MP3, ses dosyası veya sesli mesaj gönderin, istediğiniz bölümü '
                               'keseyim.</b>\n'
                               '\n'
                               '<b>En fazla {mb} MB ve {mins} dakika.</b>',
                  'cut_len': ' (süre {t})',
                  'cut_ask': '{ok} <b>Dosyanız alındı{len}.</b>\n'
                             '\n'
                             '{pen} <b>Kesilecek bölümü gönderin (başlangıç - bitiş):</b>\n'
                             '<b>Örnek: 0:10-0:40 veya 10-40</b>\n'
                             '<b>Tek bir sayı (örneğin 30) ilk 30 saniyeyi keser.</b>',
                  'cut_bad': '{cross} <b>Geçerli değil. Şöyle yazın: 0:10-0:40 veya 10-40</b>',
                  'cut_order': '{cross} <b>Bitiş, başlangıçtan sonra olmalı; en az 1 saniye fark '
                               'olmalıdır.</b>',
                  'cut_out': '{cross} <b>Bitiş, dosya süresini ({t}) aşıyor. Tekrar deneyin.</b>',
                  'cut_maxlen': '{cross} <b>Kesilen bölüm en fazla {mins} dakika olabilir.</b>',
                  'cut_big': "{cross} <b>Bu dosya {mb} MB'tan büyük. Lütfen daha küçük bir dosya "
                             'gönderin.</b>',
                  'cut_long': '{cross} <b>En uzun süre {mins} dakikadır.</b>',
                  'cut_making': '{wait} <b>Kesiliyor...</b>',
                  'cut_done': '{done} <b>Kestiğiniz bölüm hazır</b> ({a} – {b}) @{bot}',
                  'cut_b_more': '✂️ Başka bir bölüm kes',
                  'cut_b_ios': '📱 iPhone zil sesi (.m4r)',
                  'cut_b_again': 'Yeni dosya',
                  'cut_limit': '{cross} <b>Bugünkü {limit} kesme hakkınızı kullandınız. Yarın tekrar '
                               'deneyin.</b>',
                  'cut_fail': '{cross} <b>Ses kesilemedi. Lütfen dosyayı tekrar gönderin.</b>',
                  'faq_title': '{faq_tv} <b>Yardım Merkezi (SSS)</b>\n\n<b>Bir konu seçin:</b>',
                  'faq_try': '▶️ Dene',
                  'faq_list': '⬅ Listeye dön',
                  'faq_l_dl': '📥 İndirmeler',
                  'faq_l_v2a': '🎬 Video → MP3',
                  'faq_l_ads': '📢 Reklam',
                  'faq_l_pdf': '🖼 Fotoğraf → PDF',
                  'faq_l_fancy': '✨ Süslü yazı',
                  'faq_l_vm': '🎙 Ses ⇄ MP3',
                  'faq_l_cut': '✂️ Ses Kesici',
                  'faq_l_qr': '📺 QR Kod',
                  'faq_l_stk': '🏷 Çıkartmalar',
                  'faq_l_gift': '🎁 Hediye ve limit',
                  'faq_l_inv': '👥 Arkadaşlarını davet et',
                  'faq_l_add': '➕ Botu ekle',
                  'faq_l_help': '❗ Sorunlar',
                  'faq_a_dl': '{dl_ic} <b>Videoları nasıl indiririm?</b>\n'
                              '\n'
                              '{n1} <b>Bağlantıyı doğrudan bota gönderin.</b>\n'
                              '{n2} <b>Bot videoyu indirir ve size geri gönderir.</b>\n'
                              '\n'
                              '{ok} <b>Desteklenenler: TikTok, Instagram, YouTube (Videolar ve Shorts), '
                              'Twitter (X), Facebook, Reddit, Twitch, Vimeo, SoundCloud, Threads ve daha '
                              'fazlası.</b>\n'
                              '\n'
                              '{dl_ic} <b>Günde {dl} indirme ücretsizdir (günlük hediye daha fazlasını '
                              'ekler).</b>\n'
                              "{warn} <b>Telegram sınırı nedeniyle 50 MB'tan büyük dosyalar "
                              'gönderilemez.</b>',
                  'faq_a_v2a': "{v2a_ic} <b>Videodan MP3'e</b>\n"
                               '\n'
                               '{n1} <b>Telefonunuzdaki herhangi bir videoyu bota gönderin.</b>\n'
                               '{n2} <b>Bot onu MP3 ses dosyasına dönüştürür ve size geri gönderir.</b>',
                  'faq_a_ads': '{ads_ic} <b>Nasıl reklam veririm?</b>\n'
                               '\n'
                               '{n1} <b>Ana menüde «Reklam ve tanıtım» düğmesine basın.</b>\n'
                               '{n2} <b>Reklamını vermek istediğiniz gönderiyi gönderin.</b>\n'
                               '{n3} <b>Fiyatlara bakın, yöneticiye hangi seçeneği istediğinizi söyleyin ve '
                               'ödeme yöntemlerini açın.</b>\n'
                               '{n4} <b>Ödeme yaptıktan sonra ödemenin ekran görüntüsünü gönderin.</b>\n'
                               '\n'
                               '{clip} <b>«Reklamlarım» reklamlarınızın durumunu gösterir.</b>',
                  'faq_a_pdf': "{photo} <b>Fotoğraftan PDF'ye</b>\n"
                               '\n'
                               '{n1} <b>«Fotoğraf ➝ PDF» düğmesine basın.</b>\n'
                               '{n2} <b>Fotoğraflarınızı gönderin (en fazla {pdf_photos}).</b>\n'
                               '{n3} <b>İşiniz bitince kaliteyi seçin:</b>\n'
                               '<b>• Orijinal kalite: fotoğraf olduğu gibi (ekran görüntüleri ve renkli '
                               'görseller)</b>\n'
                               '<b>• Tarama: tarayıcı gibi temiz siyah beyaz (belge ve kitap '
                               'fotoğrafları)</b>\n'
                               '\n'
                               '{cal} <b>Günde {pdf_daily} PDF oluşturabilirsiniz.</b>',
                  'faq_a_fancy': '{pen} <b>Süslü yazı</b>\n'
                                 '\n'
                                 '{n1} <b>«Süslü yazı» düğmesine basın.</b>\n'
                                 '{n2} <b>Adınızı veya metninizi İngilizce harflerle gönderin (en fazla '
                                 '{fancy_max} karakter).</b>\n'
                                 '{n3} <b>Bot onu birçok stille süsler. Beğendiğinizi kopyalayın.</b>\n'
                                 '\n'
                                 '{bulb} <b>Telegram adları, biyografiler ve gönderiler için '
                                 'kullanışlıdır.</b>',
                  'faq_a_vm': '{mic1} <b>Ses ⇄ MP3</b>\n'
                              '\n'
                              '{hp} <b>Bir MP3 veya ses dosyası gönderin ➝ sesli mesaja dönüşür.</b>\n'
                              "{mic1} <b>Bir sesli mesaj gönderin ➝ MP3'e dönüşür; bot bir ad ister "
                              '(rastgele ad için /rnd, iptal için /cancel).</b>\n'
                              '\n'
                              '<b>En fazla {mb} MB ve {mins} dakika, günde {vm_daily} dönüştürme.</b>',
                  'faq_a_cut': '{cut_btn} <b>Ses Kesici (Zil sesi)</b>\n'
                               '\n'
                               '{n1} <b>Bir MP3, ses dosyası veya sesli mesaj gönderin.</b>\n'
                               '{n2} <b>Kesilecek bölümü yazın: 0:10-0:40 veya 10-40 (tek bir sayı baştan '
                               'keser).</b>\n'
                               '{n3} <b>Kesilen bölümü alırsınız; 40 saniyeye kadar olan kesimler için '
                               'iPhone zil sesi (.m4r) düğmesi de gelir.</b>\n'
                               '\n'
                               '<b>En fazla {mb} MB ve {mins} dakika, günde {cut_daily} kesme.</b>',
                  'faq_a_qr': '{qr_tv} <b>QR Kod Oluşturucu</b>\n'
                              '\n'
                              '{n1} <b>Türü seçin: bağlantı veya metin, Wi-Fi, telefon numarası, WhatsApp ya '
                              'da Telegram.</b>\n'
                              '{n2} <b>İçeriği gönderin ve bir renk seçin.</b>\n'
                              '{n3} <b>QR görselini alırsınız; «Dosya olarak» tam kaliteyi korur.</b>\n'
                              '\n'
                              '{lock} <b>Wi-Fi şifreleri kaydedilmez.</b>\n'
                              '<b>En fazla {qr_max} karakter, günde {qr_daily} QR kod.</b>',
                  'faq_a_stk': '{art} <b>Fotoğraftan çıkartmaya</b>\n'
                               '\n'
                               '{n1} <b>Bir fotoğraf gönderin.</b>\n'
                               '{n2} <b>Şekli seçin: tüm fotoğraf, kare veya yuvarlak.</b>\n'
                               '{n3} <b>Çıkartmanızı alırsınız. Kendi çıkartma paketinize eklemek için '
                               "«Dosya olarak» düğmesine basın ve dosyayı @Stickers'a gönderin.</b>\n"
                               '\n'
                               '<b>En fazla {mb} MB, günde {stk_daily} çıkartma.</b>',
                  'faq_a_gift': '{gift} <b>Günlük hediye ve indirme limiti</b>\n'
                                '\n'
                                '{dl_ic} <b>Günde {dl} indirme ücretsizdir; limit her gün yenilenir.</b>\n'
                                '{gift} <b>Her gün «Günlük hediye» düğmesine basın: +{gift_n} ek indirme '
                                'kazanırsınız.</b>\n'
                                '{fire} <b>Üst üste {days} gün basarsanız +{streak} indirme daha '
                                'kazanırsınız.</b>',
                  'faq_a_inv': '{inv_ic} <b>Arkadaşlarını davet et ve kazan</b>\n'
                               '\n'
                               '{n1} <b>«Arkadaşlarını davet et» düğmesine basın ve bağlantınızı '
                               'paylaşın.</b>\n'
                               '{n2} <b>Bağlantınızla katılan arkadaşlar size sayılır.</b>\n'
                               '{n3} <b>Haftanın en çok davet eden ilk 3 kişisi ödül kazanır.</b>\n'
                               '\n'
                               "{wait} <b>Yarışma Pazar günü saat 21:00'de (Etiyopya saati) biter ve yeni "
                               'bir hafta başlar.</b>',
                  'faq_a_add': '{add_ic} <b>Botu bir sohbete ekleyin</b>\n'
                               '\n'
                               '<b>Ana menüde «Botu sohbete ekle» düğmesine basın, ardından istediğiniz '
                               'grubu seçin.</b>',
                  'faq_a_help': '{faq_tv} <b>Bir şey mi çalışmıyor?</b>\n'
                                '\n'
                                '{dl_ic} <b>Bir indirme başarısız olursa:</b>\n'
                                '<b>• Bağlantının eksiksiz ve doğru olduğundan emin olun.</b>\n'
                                '<b>• Videonun gizli olmadığını veya silinmediğini kontrol edin.</b>\n'
                                '<b>• Bugünkü ücretsiz limiti ({dl}) kullanmadığınızdan emin olun.</b>\n'
                                "<b>• 50 MB'tan büyük dosyalar gönderilemez.</b>\n"
                                '<b>• Biraz bekleyip tekrar deneyin.</b>\n'
                                '\n'
                                '<b>💎 Pro avantajları:</b>\n'
                                '<b>• YouTube indirmeleri</b>\n'
                                "<b>• 1080p'ye kadar kalite (ücretsiz: 720p'ye kadar)</b>\n"
                                "<b>• Videodan MP3'e (100 MB'a kadar)</b>\n"
                                '<b>• Uzun videolar ve büyük dosyalar</b>\n'
                                '<b>• Daha yüksek günlük limitler</b>\n'
                                '\n'
                                '<b>Tüm ayrıntılar için kanalı okuyun:</b>\n'
                                'https://t.me/Ads_poster1botChannel\n'
                                '\n'
                                '{chat} <b>Hâlâ çözemediniz mi? «Destek ve yardım» düğmesine basın ve '
                                'yöneticiye yazın.</b>',
                  'vm_intro': '{mic1} <b>Ses ⇄ MP3</b> {hp} <b>| Ses</b> {mic2} <b>⇄ MP3</b>\n'
                              '\n'
                              '<b>Bir dosya gönderin, bot türünü algılar:</b>\n'
                              '{mic1} <b>Sesli mesaj ➝ MP3 dosyası</b>\n'
                              '\n'
                              '<b>En fazla {mb} MB ve {mins} dakika.</b>\n'
                              '\n'
                              '{hp} {again}{mic1}',
                  'vm_name': '{ok} <b>Sesli mesajınız alındı!</b>\n'
                             '\n'
                             '{pen} <b>MP3 dosyası için bir ad yazın:</b>\n'
                             '<b>veya «Rastgele ad» düğmesine basın.</b>',
                  'vm_making': '{wait} <b>Hazırlanıyor...</b>',
                  'vm_done_mp3': '{done} <b>MP3 dosyanız hazır</b> @{bot}\n\n{hp} {again}{mic1}',
                  'vm_done_voice': '{done} <b>Sesli mesajınız hazır</b> @{bot}\n\n{hp} {again}{mic1}',
                  'vm_big': "{cross} <b>Dosya {mb} MB'tan büyük.</b>",
                  'vm_long': '{cross} <b>Süre {mins} dakikadan uzun.</b>',
                  'vm_resbig': "{cross} <b>Bu ses çok uzun: sonuç 50 MB'tan büyük olurdu (Telegram "
                               'sınırı).</b>',
                  'vm_notaudio': '<b>Lütfen bir MP3 / ses dosyası veya sesli mesaj gönderin.</b>',
                  'vm_fail': '{cross} <b>Dönüştürülemedi. Lütfen başka bir dosya deneyin.</b>',
                  'vm_limit': '{cross} <b>Bugün {limit} kez kullandınız.</b>\n'
                              '\n'
                              '<b>Yarın tekrar deneyin (Etiyopya saatiyle gece yarısından sonra).</b>',
                  'vm_again': 'Yeni dosya',
                  'vm_random': '🎲 Rastgele ad',
                  'vm_cancel': 'İptal',
                  'svc_fancy': 'Süslü yazı',
                  'f_intro': '{pen} <b>Süslü yazı</b>\n'
                             '\n'
                             '{art} <b>Adınızı güzelleştirin:</b>\n'
                             '\n'
                             '<b>Adınızı veya herhangi bir metni İngilizce harflerle yazın.</b>\n'
                             '<b>Örnek: Mame ➝ 𝓜𝓪𝓶𝓮 · 𝐌𝐚𝐦𝐞 · мαмє · ᴍᴀᴍᴇ ve daha fazlası....</b>\n'
                             '<b>Beğendiğiniz stile dokunarak kopyalayın.</b> {hundred}',
                  'f_result': '{art} <b>Buyurun:</b>',
                  'f_tap': '{hundred} <b>Beğendiğiniz stile dokunarak kopyalayın.</b>',
                  'f_nolatin': '<b>Amharca harfler değişmez; bunlar için yalnızca süslemeler verilir.</b>',
                  'f_long': '<b>Bu metin çok uzun. Lütfen {max} karakterin altında tutun.</b>',
                  'f_again': 'Yeni metin',
                  'f_back': 'Diğer hizmetlere dön',
                  'svc_gift': 'Günlük hediye',
                  'intro': '{photo} <b>Fotoğraf ➝</b> {pdf} <b>PDF</b>\n'
                           '\n'
                           '<b>Fotoğraflarınızı gönderin (en fazla {max}).</b>\n'
                           '<b>En iyi kalite için bunları Dosya (Belge) olarak gönderin.</b>\n'
                           '<b>İşiniz bitince «PDF oluştur» düğmesine basın.</b>',
                  'status': '{photo} <b>Alınan fotoğraf: {n} / {max}</b>\n'
                            '\n'
                            '<b>Daha fazla gönderebilir veya «PDF oluştur» düğmesine basabilirsiniz.</b>',
                  'choose': '{pdf} <b>PDF türünü seçin:</b>\n'
                            '\n'
                            '{photo} <b>Orijinal kalite — fotoğraflar olduğu gibi</b>\n'
                            '{pdf} <b>Tarama — siyah beyaz, parlak ve keskin (belgeler için)</b>',
                  'making': "{wait} <b>PDF'niz hazırlanıyor...</b>",
                  'ready': "{done} <b>PDF'niz hazır — {pages} sayfa</b>\n\n<b>@{bot}</b>",
                  'skipped': '\n<b>⚠️ {k} dosya okunamadı (atlandı).</b>',
                  'cancelled': '{trash} <b>İptal edildi.</b>',
                  'too_many': '<b>⚠️ En fazla {max} fotoğraf gönderebilirsiniz.</b>',
                  'too_big': "<b>⚠️ Bu dosya 20 MB'tan büyük. Lütfen daha küçük bir dosya gönderin.</b>",
                  'only_photos': '<b>⚠️ Lütfen yalnızca fotoğraf gönderin.</b>',
                  'no_photos': 'Önce birkaç fotoğraf gönderin',
                  'expired': 'Oturumun süresi doldu, lütfen baştan başlayın',
                  'limit': '<b>⛔ Bugünkü {limit} PDF hakkınızı kullandınız.</b>\n'
                           '\n'
                           '<b>Yarın tekrar deneyin (Etiyopya saatiyle gece yarısı sıfırlanır).</b>',
                  'fail': '<b>💔 PDF oluşturulamadı. Lütfen fotoğrafları tekrar gönderin.</b>',
                  'b_done': 'PDF oluştur',
                  'b_undo': 'Sonuncuyu sil',
                  'b_clear': 'Tümünü temizle',
                  'b_cancel': 'İptal',
                  'b_orig': 'Orijinal kalite',
                  'b_scan': 'Tarama (S/B)',
                  'b_new': 'Yeni PDF',
                  'b_share': 'Botu paylaş 🚀',
                  'share_text': "🔥 Fotoğrafları PDF'ye çevir ve videoları ücretsiz indir! Bu botu dene:",
                  'gift_new': '{gift} <b>Günlük hediye</b>\n'
                              '\n'
                              '{ok} <b>Bugün +{amount} ek indirme kazandınız!</b>\n'
                              '\n'
                              '<b>🔥 Seri: {day}. gün / {days}</b>\n'
                              '<b>Üst üste her {days}. günde +{bonus} indirme daha kazanırsınız.</b>\n'
                              '\n'
                              '<b>📥 Bugün: {used} / {limit}</b>\n'
                              '<b>Yarın tekrar gelin!</b>',
                  'gift_again': '{gift} <b>Günlük hediye</b>\n'
                                '\n'
                                '<b>Bugünkü hediyenizi zaten aldınız ✅</b>\n'
                                '\n'
                                '<b>🔥 Seri: {day}. gün / {days}</b>\n'
                                '<b>📥 Bugün: {used} / {limit}</b>\n'
                                '\n'
                                '<b>Yarın tekrar gelin (Etiyopya saatiyle gece yarısından sonra)!</b>'},
        'ads': {'intro': '[ad] <b>@mame_posts kanalında reklam vermek için</b>\n'
                         '\n'
                         '⏱ <b>Reklamınız kanalda ne kadar süre kalsın?</b>\n'
                         '\n'
                         '[down] Aşağıdan seçin',
                'pay_choose': '[card] <b>Bir ödeme yöntemi seçin</b>\n'
                              '\n'
                              '⏱ Süre: <b>{hours} saat</b>\n'
                              '[money] Fiyat: <b>{price}</b>\n'
                              '\n'
                              '[down] Aşağıdan seçin',
                'pay_cbe': '[bank] <b>Commercial Bank of Ethiopia (CBE)</b>\n'
                           '<code>1000528274394</code>\n'
                           '\n'
                           'Mohammed Seid\n'
                           '\n'
                           '[money] Tutar: <b>{price}</b>\n'
                           '\n'
                           '[cam] <b>Ödeme yaptıktan sonra ödemenin ekran görüntüsünü buraya gönderin.</b>',
                'pay_tele': '[tele] <b>TELEBIRR</b>\n'
                            '<code>+251963266849</code>\n'
                            '\n'
                            '[money] Tutar: <b>{price}</b>\n'
                            '\n'
                            '[cam] <b>Ödeme yaptıktan sonra ödemenin ekran görüntüsünü buraya gönderin.</b>',
                'ask_post': '[ok] <b>Ekran görüntüsü alındı!</b>\n'
                            '\n'
                            '[down] Şimdi reklamını vermek istediğiniz <b>gönderiyi</b> gönderin (metin, '
                            'fotoğraf veya video).',
                'ask_post_neg': '⏱ <b>12 saat — Pazarlıklı</b>\n'
                                '\n'
                                'Fiyatı yöneticiyle anlaşarak belirleyeceksiniz.\n'
                                '\n'
                                '[down] Reklamını vermek istediğiniz <b>gönderiyi</b> gönderin (metin, '
                                'fotoğraf veya video).',
                'received': '[ok] <b>#{n} numaralı sipariş alındı!</b>\n'
                            '\n'
                            'Yönetici ödemenizi ve gönderinizi kontrol ederken lütfen bekleyin. Sonucu size '
                            'buradan bildireceğiz.',
                'received_neg': '[ok] <b>#{n} numaralı sipariş yöneticiye iletildi!</b>\n'
                                '\n'
                                'Yönetici fiyat konusunda anlaşmak için sizinle iletişime geçecek.',
                'scheduled': '[ok] <b>Reklamınız onaylandı!</b>\n'
                             '\n'
                             '🗓 Yayın zamanı: <b>{when}</b> (Etiyopya saati)\n'
                             '⏱ Süre: <b>{hours} saat</b>',
                'posted': '🎉 <b>Reklamınız şu anda @mame_posts kanalında yayında!</b>\n'
                          '\n'
                          '⏱ Süre: <b>{hours} saat</b>\n'
                          '🔗 {link}\n'
                          '\n'
                          'Teşekkürler!',
                'rejected': '❌ <b>#{n} numaralı sipariş onaylanmadı.</b>\n'
                            '\n'
                            'Ayrıntıları öğrenmek için buraya yöneticiye bir mesaj yazın.',
                'expired': '⏰ <b>Reklam süreniz sona erdi</b> (sipariş #{n})\n'
                           '\n'
                           'Teşekkürler! Tekrar reklam vermek için menüde «Reklam ve tanıtım» düğmesine '
                           'basın.',
                'cancelled': '❎ <b>İptal edildi.</b>',
                'bad_receipt': "❌ <b>Lütfen ödemenin ekran görüntüsünü fotoğraf olarak gönderin veya İptal'e "
                               'basın.</b>',
                'session': '⌛ Oturumun süresi doldu. Lütfen menüde «Reklam ve tanıtım» düğmesine tekrar '
                           'basın.',
                'dur12': '12 saat — 400 ETB',
                'dur24': '24 saat — 500 ETB',
                'dur48': '48 saat — 700 ETB',
                'cbe': 'Commercial Bank (CBE)',
                'tele': 'TELEBIRR',
                'cancel': '❌ İptal',
                'back': '⬅️ Geri',
                'txid_checking': '[wait] <b>Ödemeniz kontrol ediliyor...</b>',
                'txid_wait': '⏳ <b>Lütfen bekleyin, ödemeniz kontrol ediliyor.</b>',
                'scr_ok': '[ok] <b>Ödeme alındı!</b>\n'
                          '\n'
                          '[down] Şimdi reklamını vermek istediğiniz <b>gönderiyi</b> gönderin (metin, '
                          'fotoğraf veya video).',
                'scr_notreceipt': '❌ <b>Bu bir ödeme makbuzuna benzemiyor.</b>\n'
                                  '\n'
                                  'Lütfen ödemenin ekran görüntüsünü gönderin. (Kalan deneme: {left})',
                'scr_wrong': '❌ <b>Ödeme doğru hesaba yapılmış gibi görünmüyor.</b>\n'
                             '\n'
                             'Yukarıda gösterilen hesaba ödeme yapın ve ekran görüntüsünü gönderin. (Kalan '
                             'deneme: {left})',
                'scr_low': '❌ <b>Ödenen tutar fiyattan düşük.</b>\n'
                           '\n'
                           'Tutarın tamamını ödeyin ve ekran görüntüsünü gönderin. (Kalan deneme: {left})',
                'scr_old': '❌ <b>Bu makbuz çok eski.</b>\n'
                           '\n'
                           'Az önce yaptığınız ödemenin ekran görüntüsünü gönderin. (Kalan deneme: {left})',
                'scr_dup': '❌ <b>Bu makbuz daha önce kullanılmış.</b>\n'
                           '\n'
                           'Yeni bir ödeme yaptıysanız onun ekran görüntüsünü gönderin. (Kalan deneme: '
                           '{left})',
                'txid_blocked': '⛔ <b>Ödemenizi doğrulayamadık.</b>\n'
                                '\n'
                                'Gerçekten ödeme yaptıysanız makbuzunuzun ekran görüntüsünü buradan bota '
                                'gönderin, yönetici kontrol edecek.'},
        'x': {'share_btn': '🔗 Botu paylaş 🚀',
              'share_text': 'Bu harika indirme botunu deneyin!🔥',
              'max_video': '⚠️ <b>En büyük video boyutu: {mb} MB</b>',
              'join_alert': '❌ Lütfen önce kanallara katılın!',
              'join_fail': '⚠️ Kanal üyeliği doğrulanamadı.',
              'lang_na': 'Dil kullanılamıyor.',
              'placeholder': 'Bağlantı gönderin 🔗',
              'banned': '🚫 Engellendiniz.',
              'none': 'yok',
              'st_title': 'Durumum ve istatistiklerim',
              'st_user': 'Kullanıcı adı',
              'st_msgs': 'Mesajlarınız',
              'st_total': 'Bot kullanıcıları',
              'st_active': 'Etkinlik: aktif',
              'today': 'Bugün:',
              'audio_cap': 'Çıkarılan ses (MP3)|Şununla indirildi:',
              'cmds': ['Botu başlat',
                       'Ana menü',
                       'Durumumu gör',
                       'Reklam fiyatları',
                       'Ödeme yöntemleri',
                       'Arkadaş davet et ve kazan',
                       'Yardım ve destek',
                       'Yardım Merkezi (FAQ)',
                       "Pro'ya geç 💎"]}},
 'uk': {'main': {'btn_add': 'Додати бота до чату',
                 'btn_order': 'Реклама та просування',
                 'btn_price': 'Ціни та тарифи',
                 'btn_payment': 'Спосіб оплати',
                 'btn_status': 'Мій статус і статистика',
                 'btn_lang': 'Language | ቋንቋ',
                 'btn_support': 'Підтримка та допомога',
                 'btn_back': 'До меню',
                 'done_msg': '✅ <b>Готово! Мову встановлено.</b>',
                 'loading': '<tg-emoji emoji-id="5305254783542667121">⏳</tg-emoji> <b>Завантаження, '
                            'зачекайте...</b>',
                 'video_converted': '<tg-emoji emoji-id="5305534793935527938">🎵</tg-emoji> <b>Витягнуте '
                                    'аудіо</b>\n'
                                    '\n'
                                    '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Конвертовано '
                                    'через</b> @{bot_username} & @mame_posts',
                 'video_downloaded': '🚀 <b>Завантажено через</b> @{bot_username} & @mame_posts\n'
                                     '\n'
                                     '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Приємного '
                                     'перегляду!</b>',
                 'size_limit': '⚠️ <b>Файл більший за 50 МБ! Перевищено ліміт Telegram.</b>',
                 'fail_download': '💔 <b>Не вдалося завантажити файл! Перевірте, що посилання відкрите для '
                                  'всіх.</b>',
                 'photo_download': '📸 <b>Фото завантажено</b>\n'
                                   '\n'
                                   '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Завантажено '
                                   'через</b> @{bot_username}',
                 'welcome': '<b>Можливості бота:</b> <tg-emoji emoji-id="5305739801314501775">ℹ️</tg-emoji>\n'
                            '\n'
                            '<tg-emoji emoji-id="5260726538302660868">✅</tg-emoji> <b>Завантаження відео з '
                            'усіх соцмереж без водяного знака,</b>\n'
                            '<tg-emoji emoji-id="5260726538302660868">✅</tg-emoji> <b>Конвертація відео в '
                            'аудіо,</b>\n'
                            '<tg-emoji emoji-id="5321004106494526877">🎤</tg-emoji> <b>Голос ⇄ MP3</b>\n'
                            '<tg-emoji emoji-id="5257974976094412956">🖼</tg-emoji> <b>Фото ➝ PDF</b>\n'
                            '<tg-emoji emoji-id="5884290437459480896">📸</tg-emoji> <b>Створення '
                            'QR-кодів</b>\n'
                            '<tg-emoji emoji-id="5305789043114549850">✍️</tg-emoji> <b>Гарний текст</b>\n'
                            '<tg-emoji emoji-id="5039789890133296083">💰</tg-emoji> <b>Щотижневі конкурси та '
                            'призи,</b>\n'
                            '<tg-emoji emoji-id="5041975203853239332">🎁</tg-emoji> <b>Щоденні '
                            'подарунки.</b>\n'
                            '\n'
                            '<b>І багато інших функцій.</b> <tg-emoji '
                            'emoji-id="5199785165735367039">⚡️</tg-emoji>',
                 'price': '<tg-emoji emoji-id="5447458260200214425">💰</tg-emoji> <b>Тарифи на рекламу</b>\n'
                          '\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 12 годин — <b>договірна '
                          'ціна, ETB</b>\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 24 години — <b>500 ETB</b>\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 48 годин — <b>700 ETB</b>\n'
                          '\n'
                          'Оберіть тариф і перейдіть до способу оплати <tg-emoji '
                          'emoji-id="5463249828450424568">🤝</tg-emoji>',
                 'order': '<tg-emoji emoji-id="5197304993920616826">📢</tg-emoji> <b>Реклама на каналі '
                          '@mame_posts</b>\n'
                          '\n'
                          '<tg-emoji emoji-id="5305634553140912174">👇</tg-emoji> Надішліть нижче ваш '
                          'рекламний пост і подивіться наші тарифи <tg-emoji '
                          'emoji-id="5305739801314501775">ℹ️</tg-emoji>',
                 'payment': '<tg-emoji emoji-id="5186349709169525403">💳</tg-emoji> <b>Спосіб оплати</b>\n'
                            '\n'
                            '<tg-emoji emoji-id="5961054379350955385">🏦</tg-emoji> <b>Commercial Bank of '
                            'Ethiopia (CBE)</b>\n'
                            '<code>1000528274394</code>\n'
                            '\n'
                            'Mohammed Seid\n'
                            '\n'
                            '<tg-emoji emoji-id="5960632377339285724">📱</tg-emoji> <b>TELEBIRR</b>\n'
                            '<code>+251963266849</code>\n'
                            '\n'
                            '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Після оплати надішліть '
                            'скриншот чека!</b>',
                 'support': '<tg-emoji emoji-id="5305545479814161889">💬</tg-emoji> <b>Підтримка та '
                            'допомога</b>\n'
                            '\n'
                            '<tg-emoji emoji-id="5305655375142364109">📺</tg-emoji> <b>Завантажити '
                            'відео/фото:</b> надішліть посилання з TikTok, Instagram, Facebook, Reddit, '
                            'Twitch, Vimeo, SoundCloud, Threads тощо.\n'
                            '\n'
                            '<tg-emoji emoji-id="5305289658677108341">📹</tg-emoji> <b>Відео в аудіо:</b> '
                            'надішліть будь-яке відео, щоб отримати MP3.\n'
                            '\n'
                            '<tg-emoji emoji-id="5949327894567195412">👩\u200d💻</tg-emoji> Ви можете написати '
                            'тут повідомлення, і воно дійде до адміністратора.',
                 'msg_received': '✅ Повідомлення отримано. Адміністратор відповість за потреби.',
                 'joined_ok': '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Ви підписалися на '
                              'канал.</b>\n'
                              '\n'
                              'Надішліть посилання ще раз.',
                 'tg_limit': '⚠️ <b>Боти Telegram не можуть завантажувати відео більші за 20 МБ.</b>',
                 'limit_reached': '⛔ <b>Ви використали денний ліміт: {limit} завантажень/конвертацій.</b>\n'
                                  '\n'
                                  'Спробуйте завтра (оновлюється опівночі за часом Ефіопії).',
                 'btn_invite': 'Запросити друзів',
                 'btn_myads': '📋 Мої оголошення',
                 'btn_services': 'Інші сервіси',
                 'btn_gift': 'Щоденний подарунок',
                 'btn_cancel': 'Скасувати',
                 'btn_pdf': 'Фото ➝ PDF',
                 'joined_pdf': '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>Ви підписалися на '
                               'канал.</b>\n'
                               '\n'
                               '<b>Натисніть «Фото ➝ PDF» ще раз або «Створити PDF», якщо вже надіслали '
                               'фото.</b>',
                 'price_users': '👥 <b>{n}+ користувачів</b> вже користуються ботом'},
        'force': ('<tg-emoji emoji-id="6034962180875490251">🔒</tg-emoji> <b>Щоб користуватися ботом, '
                  'підпишіться на канали нижче!</b>\n'
                  '\n'
                  '1️⃣ <tg-emoji emoji-id="5267442591548320083">📢</tg-emoji> <b>Натисніть '
                  '«Підписатися»:</b>\n'
                  '2️⃣ <tg-emoji emoji-id="5305749202997911340">✅</tg-emoji> <b>Натисніть «Я підписався» і '
                  'надішліть посилання ще раз!</b>',
                  'Підписатися',
                  'Я підписався'),
        'usage': ('Сьогодні використано', 'залишилось днів: {n}', '💎 Потрібні більші ліміти? /pro'),
        'faq': 'Центр допомоги',
        'yt': '▶️ <b>Завантаження з YouTube доступне лише учасникам Pro.</b>\n'
              '\n'
              '💎 Натисніть нижче, щоб підключити Pro.',
        'long': '⏱ <b>Відео довше за {mins} хв.</b> Спробуйте коротше.',
        'unsup': '⚠️ <b>Вибачте, це посилання не підтримується.</b>\n'
                 '\n'
                 'Бот завантажує відео лише з підтримуваних сайтів: TikTok, Instagram, YouTube, Facebook, '
                 'Twitter (X) та Vimeo.\n'
                 '\n'
                 '❓ Більше допомоги — у Центрі допомоги.',
        'dlx': {'checking': '🔎 <b>Перевіряю посилання...</b>',
                'pick': '🎬 <b>{title}</b>\n'
                        '⏱ {dur}\n'
                        '\n'
                        '<b>Оберіть якість 👇</b>\n'
                        '<i>Якщо файл більший за {cap}, якість буде знижено автоматично.</i>',
                'yt_pro': '▶️ <b>Завантаження з YouTube доступне лише учасникам Pro.</b>\n'
                          '\n'
                          '💎 Pro: HD-якість, довгі відео та вищі денні ліміти.',
                'yt_fail': '⚠️ <b>YouTube зараз недоступний.</b>\n'
                           '\n'
                           'Спробуйте пізніше. (Денний ліміт не витрачено)',
                'live': '⚠️ <b>Прямі трансляції завантажити не можна.</b>',
                'too_long': '⚠️ <b>Відео довше за {mins} хв. і не може бути завантажене.</b>',
                'expired': '⏳ Час минув. Надішліть посилання ще раз.',
                'busy': '⏳ Уже виконується, зачекайте.',
                'lock': '🔒 Якість вище {h}p доступна лише учасникам Pro.',
                'lock_msg': '💎 <b>HD-якість доступна учасникам Pro.</b>',
                'lock_btn': '🔒 {h}p · Pro',
                'down': 'ℹ️ <b>Файл більший за {cap}, тому якість знижено до {h}p.</b>',
                'too_big': '⚠️ <b>Файл більший за {cap} і не може бути надісланий.</b>\n'
                           '\n'
                           'Оберіть нижчу якість або MP3.',
                'no_subs': 'ℹ️ Субтитрів для цієї мови не знайдено.',
                'thumb_fail': '⚠️ Не вдалося отримати мініатюру.',
                'mp3': '🎵 MP3',
                'thumb': '🖼 Мініатюра',
                'cancel': '❌ Скасувати',
                'auto': 'авто'},
        'growth': {'invite': '{gift} <b>Запрошуйте друзів — вигравайте призи!</b>\n'
                             '\n'
                             '<b>Запрошуйте друзів за своїм посиланням. Топ-3 тижня отримують призи:</b>\n'
                             '\n'
                             '{gold} <b>1 місце — {p1}</b>\n'
                             '{silver} <b>2 місце — {p2}</b>\n'
                             '{bronze} <b>3 місце — {p3}</b>\n'
                             '<b>4 і 5 місце — 1 день 💎 Pro у подарунок</b>\n'
                             '\n'
                             '💎 <a href="https://t.me/Ads_poster1botChannel/15">Переваги Pro</a>\n'
                             '\n'
                             '{linkp} <b>Ваше посилання:</b>\n'
                             '<code>{link}</code>\n'
                             '\n'
                             '{users} <b>Запрошено друзів: {total} (цього тижня: {week})</b>\n'
                             '\n'
                             '{trophy} <b>Топ-{top} тижня</b>\n'
                             '\n'
                             '{board}\n'
                             '\n'
                             '{pin} <b>Ваше місце: {myrank}</b>\n'
                             '{hourglass} <b>Конкурс закінчується в неділю о 21:00 (залишилось: {left})</b>',
                   'empty': '<b>Поки ніхто нікого не запросив — будьте першим! 🚀</b>',
                   'rank': '#{r}',
                   'people': 'друзів: {n}',
                   'left': '{d} д {h} г',
                   'card': 'картка {n} ETB',
                   'pro_gift': '+ {d} дн. 💎 Pro',
                   'share_btn': '📤 Поділитися посиланням',
                   'share_text': '🔥 Завантажуйте будь-яке відео безкоштовно! Спробуйте цього бота:',
                   'joined': '🎉 <b>За вашим посиланням прийшов новий друг!</b>\n'
                             '<b>{who}</b>\n'
                             '\n'
                             '<b>👥 Усього запрошено: {total}</b>',
                   'ann_title': '{trophy} <b>Переможці тижня!</b>',
                   'ann_new': '🚀 <b>Розпочався новий тиждень! Запрошуйте друзів і вигравайте.</b>',
                   'invite_btn': '🎁 Запросити друзів',
                   'myads_title': '📋 <b>Мої оголошення</b>',
                   'myads_none': '<b>У вас поки немає оголошень.</b>',
                   'again': '🔄 Замовити знову',
                   'st': {'pending': '⏳ Очікує адміністратора',
                          'scheduled': '🗓 Заплановано: {t}',
                          'posted': '🟢 Активне до {t}',
                          'expired': '✔️ Завершено',
                          'removed': '✔️ Завершено',
                          'rejected': '❌ Відхилено',
                          'cancelled': '❌ Скасовано'},
                   'hours': 'г'},
        'pro_support': '🆘 <b>Підтримка щодо оплати</b>\n'
                       '\n'
                       'Якщо щось пішло не так або ви не отримали оплачене, надішліть адміністратору:\n'
                       '• Суму в Stars і дату\n'
                       '• Ваш Telegram ID: <code>{uid}</code>\n'
                       '\n'
                       'Ми виправимо проблему або повернемо гроші.',
        'pro_refund': '↩️ <b>Ваш платіж повернено.</b> Pro вимкнено.',
        'pro': {'info': '{e_gem} <b>Підключити Pro</b>\n'
                        '\n'
                        '<b>Переваги Pro:</b>\n'
                        '{lines}\n'
                        '\n'
                        '{status}\n'
                        '\n'
                        'Оберіть тариф 👇',
                'l_dl': '{e_dl} {n} завантажень на день',
                'l_yt': '▶️ Завантаження з YouTube',
                'l_hd': '{e_hd} HD-відео до {hd}p',
                'l_long': '⏱ Відео до {mins} хв (до {gb} ГБ)',
                'l_v2a': '🎞➝{e_audio} Відео в аудіо до {mb} МБ',
                'l_vm': '{e_audio} Голос ⇄ MP3 до {mins} хв',
                'l_vm_big': '{e_audio} Голос ⇄ MP3 до {mins} хв і {mb} МБ',
                'l_pdf': '{e_pdf} Фото ➝ PDF до {photos} фото',
                'l_qr': '{e_tools} {n} QR-кодів на день',
                'l_stk': '{e_tools} {n} фото ➝ стікер на день',
                'l_cut': '{e_tools} Необмежене обрізання аудіо',
                'l_prio': '{e_bolt} Пріоритетне швидке завантаження',
                'active': '{e_ok} <b>У вас Pro</b> — до <b>{date}</b>',
                'free': '🆓 У вас безкоштовний тариф.',
                'btn_star': '{days} дн. · {n} Stars',
                'btn_man': '{days} дн. · {n} ETB',
                'btn_back': '⬅️ Назад',
                'btn_cancel': '❌ Скасувати',
                'inv_title': 'Pro — {days} дн.',
                'inv_desc': 'Вищі денні ліміти, HD-відео та довше аудіо на {days} дн.',
                'man': '🏦 <b>Ручна оплата — {days} дн. ({n} ETB)</b>\n'
                       '\n'
                       '🏦 <b>Commercial Bank of Ethiopia (CBE)</b>\n'
                       '<code>{cbe}</code>\n'
                       '{name}\n'
                       '\n'
                       '📱 <b>Telebirr</b>\n'
                       '<code>{tele}</code>\n'
                       '\n'
                       '✅ Після оплати <b>надішліть сюди скриншот чека.</b>\n'
                       'Pro активується одразу після підтвердження.',
                'man_wait': '✅ Чек отримано. Незабаром підтвердимо й активуємо Pro — ви отримаєте '
                            'повідомлення.',
                'granted': '🎉 <b>Pro активовано!</b> Користуйтеся до <b>{date}</b>. Дивіться /status.',
                'rejected': '❌ Не вдалося підтвердити ваш платіж. Якщо це помилка, скористайтеся /help.',
                'cancelled': 'Скасовано.'},
        'pro_exp': ('⏳ <b>Ваш Pro закінчується через {n} дн. ({date}).</b>\n'
                    '\n'
                    'Продовжіть зараз — дні додадуться до поточної дати завершення.',
                    '⌛ <b>Ваш Pro завершився.</b>\n'
                    '\n'
                    'Продовжіть нижче, щоб знову отримати HD-якість і вищі ліміти.'),
        'tools': {'svc_title': '{svc} <b>Інші сервіси</b>\n\n<b>Оберіть сервіс:</b>',
                  'svc_pdf': 'Фото ➝ PDF',
                  'svc_vm': 'Голос ⇄ MP3',
                  'svc_qr': 'Генератор QR-кодів',
                  'qr_title': '{qr_tv} <b>Генератор QR-кодів</b>\n\n<b>Оберіть тип QR-коду:</b>',
                  'qr_t_link': '🔗 Посилання або текст',
                  'qr_t_wifi': '📶 Wi-Fi',
                  'qr_t_phone': '📞 Номер телефону',
                  'qr_t_wa': '💬 WhatsApp',
                  'qr_t_tg': '✈️ Telegram',
                  'qr_ask_link': '{pen} <b>Надішліть посилання або текст:</b>\n\n<b>До {max} символів.</b>',
                  'qr_ask_wifi': '{pen} <b>Надішліть назву Wi-Fi (SSID):</b>',
                  'qr_ask_pass': '{pen} <b>Надішліть пароль від Wi-Fi:</b>\n'
                                 '\n'
                                 '<b>Для відкритої мережі надішліть -</b>\n'
                                 '<b>🔒 Пароль не зберігається, а бот видаляє ваше повідомлення.</b>',
                  'qr_ask_phone': '{pen} <b>Надішліть номер телефону:</b>\n\n<b>Приклад: +251911234567</b>',
                  'qr_ask_wa': '{pen} <b>Надішліть номер WhatsApp:</b>\n'
                               '\n'
                               '<b>Приклад: +251911234567 або 0911234567</b>',
                  'qr_ask_tg': '{pen} <b>Надішліть @username у Telegram або посилання t.me:</b>\n'
                               '\n'
                               '<b>Приклад: @mame_posts</b>',
                  'qr_long': '{cross} <b>Текст задовгий. Максимум — {max} символів.</b>',
                  'qr_bad_wifi': '{cross} <b>Назва порожня або довша за 32 символи.</b>',
                  'qr_bad_pass': '{cross} <b>Пароль має містити від 8 до 63 символів (для відкритої мережі '
                                 'надішліть -).</b>',
                  'qr_bad_phone': '{cross} <b>Це не схоже на дійсний номер телефону. Спробуйте ще раз.</b>',
                  'qr_bad_tg': '{cross} <b>Це не дійсний @username або посилання t.me. Спробуйте ще раз.</b>',
                  'qr_color': '{art} <b>Оберіть колір QR-коду:</b>',
                  'qr_c_k': '⚫ Чорний',
                  'qr_c_b': '🔵 Синій',
                  'qr_c_g': '🟢 Зелений',
                  'qr_c_r': '🔴 Червоний',
                  'qr_making': '{wait} <b>Працюю над цим...</b>',
                  'qr_done': '{done} <b>Ваш QR-код готовий</b> @{bot}\n'
                             '\n'
                             '<b>⚠️ Перевіряйте посилання, перш ніж сканувати.</b>',
                  'qr_b_file': '📎 Файлом (зберігає якість)',
                  'qr_b_again': 'Новий QR',
                  'qr_limit': '{cross} <b>Ви вичерпали сьогоднішній ліміт: {limit} QR-кодів. Спробуйте '
                              'завтра.</b>',
                  'qr_fail': '{cross} <b>Не вдалося створити QR-код. Спробуйте ще раз.</b>',
                  'svc_stk': 'Фото ➝ Стікер',
                  'stk_intro': '{art} <b>Фото ➝ Стікер</b>\n'
                               '\n'
                               '<b>Надішліть фото, і я перетворю його на стікер (512px WebP).</b>\n'
                               '\n'
                               '<b>Фото має бути менше 20 МБ.</b>',
                  'stk_style': '{art} <b>Оберіть форму стікера:</b>',
                  'stk_s_full': '🖼 Усе фото',
                  'stk_s_square': '⬛ Квадрат',
                  'stk_s_round': '⭕ Коло',
                  'stk_making': '{wait} <b>Працюю над цим...</b>',
                  'stk_done': '{done} <b>Ваш стікер готовий</b> @{bot}\n'
                              '\n'
                              '<b>💡 Щоб додати його до власного набору стікерів, натисніть «Файлом» і '
                              'надішліть його до @Stickers.</b>',
                  'stk_b_file': '📎 Файлом (для @Stickers)',
                  'stk_b_again': 'Новий стікер',
                  'stk_big': '{cross} <b>Це фото більше за 20 МБ. Надішліть, будь ласка, менше.</b>',
                  'stk_limit': '{cross} <b>Ви вичерпали сьогоднішній ліміт: {limit} стікерів. Спробуйте '
                               'завтра.</b>',
                  'stk_fail': '{cross} <b>Не вдалося створити стікер. Спробуйте інше фото.</b>',
                  'svc_cut': 'Різак аудіо 🎧',
                  'cut_intro': '{cut_tv} <b>Різак аудіо | Рінгтон</b>\n'
                               '\n'
                               '<b>Надішліть MP3, аудіофайл або голосове повідомлення, і я виріжу потрібну '
                               'вам частину.</b>\n'
                               '\n'
                               '<b>До {mb} МБ і {mins} хв.</b>',
                  'cut_len': ' (тривалість {t})',
                  'cut_ask': '{ok} <b>Файл отримано{len}.</b>\n'
                             '\n'
                             '{pen} <b>Надішліть фрагмент для вирізання (від - до):</b>\n'
                             '<b>Приклад: 0:10-0:40 або 10-40</b>\n'
                             '<b>Одне число (наприклад, 30) вирізає перші 30 секунд.</b>',
                  'cut_bad': '{cross} <b>Невірний формат. Напишіть так: 0:10-0:40 або 10-40</b>',
                  'cut_order': '{cross} <b>Кінець має бути після початку, щонайменше на 1 секунду.</b>',
                  'cut_out': '{cross} <b>Кінець виходить за межі тривалості файлу ({t}). Спробуйте ще '
                             'раз.</b>',
                  'cut_maxlen': '{cross} <b>Вирізаний фрагмент може тривати щонайбільше {mins} хв.</b>',
                  'cut_big': '{cross} <b>Цей файл більший за {mb} МБ. Надішліть, будь ласка, менший.</b>',
                  'cut_long': '{cross} <b>Максимальна тривалість — {mins} хв.</b>',
                  'cut_making': '{wait} <b>Вирізаю...</b>',
                  'cut_done': '{done} <b>Ваш фрагмент готовий</b> ({a} – {b}) @{bot}',
                  'cut_b_more': '✂️ Вирізати ще фрагмент',
                  'cut_b_ios': '📱 Рінгтон для iPhone (.m4r)',
                  'cut_b_again': 'Новий файл',
                  'cut_limit': '{cross} <b>Ви вичерпали сьогоднішній ліміт: {limit} вирізань. Спробуйте '
                               'завтра.</b>',
                  'cut_fail': '{cross} <b>Не вдалося обрізати аудіо. Надішліть файл ще раз.</b>',
                  'faq_title': '{faq_tv} <b>Центр допомоги (FAQ)</b>\n\n<b>Оберіть тему:</b>',
                  'faq_try': '▶️ Спробувати',
                  'faq_list': '⬅ Назад до списку',
                  'faq_l_dl': '📥 Завантаження',
                  'faq_l_v2a': '🎬 Відео → MP3',
                  'faq_l_ads': '📢 Реклама',
                  'faq_l_pdf': '🖼 Фото → PDF',
                  'faq_l_fancy': '✨ Гарний текст',
                  'faq_l_vm': '🎙 Голос ⇄ MP3',
                  'faq_l_cut': '✂️ Різак аудіо',
                  'faq_l_qr': '📺 QR-код',
                  'faq_l_stk': '🏷 Стікери',
                  'faq_l_gift': '🎁 Подарунок і ліміт',
                  'faq_l_inv': '👥 Запросити друзів',
                  'faq_l_add': '➕ Додати бота',
                  'faq_l_help': '❗ Проблеми',
                  'faq_a_dl': '{dl_ic} <b>Як завантажувати відео?</b>\n'
                              '\n'
                              '{n1} <b>Надішліть посилання просто боту.</b>\n'
                              '{n2} <b>Бот завантажить файл і надішле його вам.</b>\n'
                              '\n'
                              '{ok} <b>Підтримуються: TikTok, Instagram, YouTube (повні відео та Shorts), '
                              'Twitter (X), Facebook, Reddit, Twitch, Vimeo, SoundCloud, Threads та '
                              'інші.</b>\n'
                              '\n'
                              '{dl_ic} <b>{dl} завантажень на день безкоштовно (щоденний подарунок додає '
                              'ще).</b>\n'
                              '{warn} <b>Файли понад 50 МБ надіслати неможливо через ліміт Telegram.</b>',
                  'faq_a_v2a': '{v2a_ic} <b>Відео в MP3</b>\n'
                               '\n'
                               '{n1} <b>Надішліть боту будь-яке відео зі свого телефону.</b>\n'
                               '{n2} <b>Бот конвертує його в аудіофайл MP3 і надішле вам.</b>',
                  'faq_a_ads': '{ads_ic} <b>Як розмістити рекламу?</b>\n'
                               '\n'
                               '{n1} <b>Натисніть «Реклама та просування» в головному меню.</b>\n'
                               '{n2} <b>Надішліть допис, який хочете рекламувати.</b>\n'
                               '{n3} <b>Перегляньте ціни, повідомте адміністратору, який варіант вам '
                               'потрібен, і відкрийте способи оплати.</b>\n'
                               '{n4} <b>Після оплати надішліть скриншот платежу.</b>\n'
                               '\n'
                               '{clip} <b>У розділі «Мої оголошення» видно статус ваших оголошень.</b>',
                  'faq_a_pdf': '{photo} <b>Фото в PDF</b>\n'
                               '\n'
                               '{n1} <b>Натисніть «Фото ➝ PDF».</b>\n'
                               '{n2} <b>Надішліть свої фото (до {pdf_photos}).</b>\n'
                               '{n3} <b>Коли закінчите, оберіть якість:</b>\n'
                               '<b>• Оригінальна якість: фото як є (скриншоти та кольорові зображення)</b>\n'
                               '<b>• Скан: чорно-біле зображення, чисте, як зі сканера (фото документів і '
                               'книг)</b>\n'
                               '\n'
                               '{cal} <b>На день можна створити {pdf_daily} PDF.</b>',
                  'faq_a_fancy': '{pen} <b>Гарний текст</b>\n'
                                 '\n'
                                 '{n1} <b>Натисніть «Гарний текст».</b>\n'
                                 '{n2} <b>Надішліть своє ім’я або текст англійськими літерами (до '
                                 '{fancy_max} символів).</b>\n'
                                 '{n3} <b>Бот прикрасить його в багатьох стилях. Скопіюйте той, що '
                                 'сподобається.</b>\n'
                                 '\n'
                                 '{bulb} <b>Зручно для імен, біо та дописів у Telegram.</b>',
                  'faq_a_vm': '{mic1} <b>Голос ⇄ MP3</b>\n'
                              '\n'
                              '{hp} <b>Надішліть MP3 або аудіофайл ➝ він стане голосовим повідомленням.</b>\n'
                              '{mic1} <b>Надішліть голосове повідомлення ➝ воно стане файлом MP3; бот '
                              'попросить назву (/rnd — випадкова назва, /cancel — скасувати).</b>\n'
                              '\n'
                              '<b>До {mb} МБ і {mins} хв, {vm_daily} конвертацій на день.</b>',
                  'faq_a_cut': '{cut_btn} <b>Різак аудіо (рінгтон)</b>\n'
                               '\n'
                               '{n1} <b>Надішліть MP3, аудіофайл або голосове повідомлення.</b>\n'
                               '{n2} <b>Напишіть фрагмент для вирізання: 0:10-0:40 або 10-40 (одне число '
                               'вирізає від початку).</b>\n'
                               '{n3} <b>Ви отримаєте вирізаний фрагмент, а для фрагментів до 40 секунд — ще '
                               'й кнопку рінгтона для iPhone (.m4r).</b>\n'
                               '\n'
                               '<b>До {mb} МБ і {mins} хв, {cut_daily} вирізань на день.</b>',
                  'faq_a_qr': '{qr_tv} <b>Генератор QR-кодів</b>\n'
                              '\n'
                              '{n1} <b>Оберіть тип: посилання або текст, Wi-Fi, номер телефону, WhatsApp чи '
                              'Telegram.</b>\n'
                              '{n2} <b>Надішліть вміст і оберіть колір.</b>\n'
                              '{n3} <b>Ви отримаєте зображення QR-коду; «Файлом» зберігає повну якість.</b>\n'
                              '\n'
                              '{lock} <b>Паролі від Wi-Fi не зберігаються.</b>\n'
                              '<b>До {qr_max} символів, {qr_daily} QR-кодів на день.</b>',
                  'faq_a_stk': '{art} <b>Фото в стікер</b>\n'
                               '\n'
                               '{n1} <b>Надішліть фото.</b>\n'
                               '{n2} <b>Оберіть форму: усе фото, квадрат або коло.</b>\n'
                               '{n3} <b>Ви отримаєте стікер. Щоб додати його до власного набору стікерів, '
                               'натисніть «Файлом» і надішліть його до @Stickers.</b>\n'
                               '\n'
                               '<b>До {mb} МБ, {stk_daily} стікерів на день.</b>',
                  'faq_a_gift': '{gift} <b>Щоденний подарунок і ліміт завантажень</b>\n'
                                '\n'
                                '{dl_ic} <b>{dl} завантажень на день безкоштовно; ліміт оновлюється '
                                'щодня.</b>\n'
                                '{gift} <b>Натискайте «Щоденний подарунок» щодня: ви отримуєте +{gift_n} '
                                'додаткових завантажень.</b>\n'
                                '{fire} <b>Натискайте {days} днів поспіль — і отримаєте ще +{streak}.</b>',
                  'faq_a_inv': '{inv_ic} <b>Запрошуйте друзів і вигравайте</b>\n'
                               '\n'
                               '{n1} <b>Натисніть «Запросити друзів» і поділіться своїм посиланням.</b>\n'
                               '{n2} <b>Друзі, які приєдналися за вашим посиланням, зараховуються вам.</b>\n'
                               '{n3} <b>Три найкращі запрошувачі тижня отримують призи.</b>\n'
                               '\n'
                               '{wait} <b>Конкурс завершується в неділю о 21:00 (за часом Ефіопії), і '
                               'починається новий тиждень.</b>',
                  'faq_a_add': '{add_ic} <b>Додайте бота до чату</b>\n'
                               '\n'
                               '<b>Натисніть «Додати бота до чату» в головному меню, а потім оберіть '
                               'потрібну групу.</b>',
                  'faq_a_help': '{faq_tv} <b>Щось не працює?</b>\n'
                                '\n'
                                '{dl_ic} <b>Якщо завантаження не вдається:</b>\n'
                                '<b>• Перевірте, що посилання повне й правильне.</b>\n'
                                '<b>• Перевірте, що відео не приватне й не видалене.</b>\n'
                                '<b>• Перевірте, що ви не вичерпали сьогоднішній безкоштовний ліміт '
                                '({dl}).</b>\n'
                                '<b>• Файли понад 50 МБ надіслати неможливо.</b>\n'
                                '<b>• Трохи зачекайте й спробуйте ще раз.</b>\n'
                                '\n'
                                '<b>💎 Переваги Pro:</b>\n'
                                '<b>• Завантаження з YouTube</b>\n'
                                '<b>• Якість до 1080p (безкоштовно: до 720p)</b>\n'
                                '<b>• Відео в MP3 (до 100 МБ)</b>\n'
                                '<b>• Довгі відео та великі файли</b>\n'
                                '<b>• Вищі щоденні ліміти</b>\n'
                                '\n'
                                '<b>Докладніше читайте на каналі:</b>\n'
                                'https://t.me/Ads_poster1botChannel\n'
                                '\n'
                                '{chat} <b>Усе ще не виходить? Натисніть «Підтримка та допомога» і напишіть '
                                'адміністратору.</b>',
                  'vm_intro': '{mic1} <b>Голос ⇄ MP3</b> {hp} <b>| Голос</b> {mic2} <b>⇄ MP3</b>\n'
                              '\n'
                              '<b>Надішліть файл, бот визначить тип:</b>\n'
                              '{mic1} <b>Голосове повідомлення ➝ файл MP3</b>\n'
                              '\n'
                              '<b>До {mb} МБ і {mins} хв.</b>\n'
                              '\n'
                              '{hp} {again}{mic1}',
                  'vm_name': '{ok} <b>Ваше голосове повідомлення отримано!</b>\n'
                             '\n'
                             '{pen} <b>Введіть назву для файлу MP3:</b>\n'
                             '<b>або натисніть «Випадкова назва».</b>',
                  'vm_making': '{wait} <b>Працюю над цим...</b>',
                  'vm_done_mp3': '{done} <b>Ваш файл MP3 готовий</b> @{bot}\n\n{hp} {again}{mic1}',
                  'vm_done_voice': '{done} <b>Ваше голосове повідомлення готове</b> @{bot}\n'
                                   '\n'
                                   '{hp} {again}{mic1}',
                  'vm_big': '{cross} <b>Файл більший за {mb} МБ.</b>',
                  'vm_long': '{cross} <b>Тривалість перевищує {mins} хв.</b>',
                  'vm_resbig': '{cross} <b>Це аудіо задовге: результат був би більшим за 50 МБ (ліміт '
                               'Telegram).</b>',
                  'vm_notaudio': '<b>Надішліть, будь ласка, файл MP3 / аудіофайл або голосове '
                                 'повідомлення.</b>',
                  'vm_fail': '{cross} <b>Не вдалося конвертувати. Спробуйте інший файл.</b>',
                  'vm_limit': '{cross} <b>Ви використали це {limit} разів сьогодні.</b>\n'
                              '\n'
                              '<b>Спробуйте завтра (після півночі за часом Ефіопії).</b>',
                  'vm_again': 'Новий файл',
                  'vm_random': '🎲 Випадкова назва',
                  'vm_cancel': 'Скасувати',
                  'svc_fancy': 'Гарний текст',
                  'f_intro': '{pen} <b>Гарний текст</b>\n'
                             '\n'
                             '{art} <b>Зробіть своє ім’я гарним:</b>\n'
                             '\n'
                             '<b>Введіть своє ім’я або будь-який текст англійськими літерами.</b>\n'
                             '<b>Приклад: Mame ➝ 𝓜𝓪𝓶𝓮 · 𝐌𝐚𝐦𝐞 · мαмє · ᴍᴀᴍᴇ та багато інших....</b>\n'
                             '<b>Натисніть стиль, який вам подобається, щоб скопіювати його.</b> {hundred}',
                  'f_result': '{art} <b>Ось, будь ласка:</b>',
                  'f_tap': '{hundred} <b>Натисніть стиль, який вам подобається, щоб скопіювати його.</b>',
                  'f_nolatin': '<b>Амхарські літери не змінюються; для них доступні лише прикраси.</b>',
                  'f_long': '<b>Цей текст задовгий. Будь ласка, не більше {max} символів.</b>',
                  'f_again': 'Новий текст',
                  'f_back': 'Назад до інших сервісів',
                  'svc_gift': 'Щоденний подарунок',
                  'intro': '{photo} <b>Фото ➝</b> {pdf} <b>PDF</b>\n'
                           '\n'
                           '<b>Надішліть свої фото (до {max}).</b>\n'
                           '<b>Для найкращої якості надсилайте їх як файл (документ).</b>\n'
                           '<b>Коли закінчите, натисніть «Створити PDF».</b>',
                  'status': '{photo} <b>Отримано фото: {n} / {max}</b>\n'
                            '\n'
                            '<b>Можете надіслати ще або натиснути «Створити PDF».</b>',
                  'choose': '{pdf} <b>Оберіть тип PDF:</b>\n'
                            '\n'
                            '{photo} <b>Оригінальна якість — фото як є</b>\n'
                            '{pdf} <b>Скан — чорно-біле, яскраве й чітке (для документів)</b>',
                  'making': '{wait} <b>Ваш PDF створюється...</b>',
                  'ready': '{done} <b>Ваш PDF готовий — сторінок: {pages}</b>\n\n<b>@{bot}</b>',
                  'skipped': '\n<b>⚠️ Не вдалося прочитати файлів: {k} (пропущено).</b>',
                  'cancelled': '{trash} <b>Скасовано.</b>',
                  'too_many': '<b>⚠️ Максимум — {max} фото.</b>',
                  'too_big': '<b>⚠️ Цей файл більший за 20 МБ. Надішліть, будь ласка, менший.</b>',
                  'only_photos': '<b>⚠️ Надсилайте, будь ласка, лише фото.</b>',
                  'no_photos': 'Спершу надішліть кілька фото',
                  'expired': 'Сеанс завершився, почніть, будь ласка, знову',
                  'limit': '<b>⛔ Ви вичерпали сьогоднішній ліміт: {limit} PDF.</b>\n'
                           '\n'
                           '<b>Спробуйте завтра (оновлюється опівночі за часом Ефіопії).</b>',
                  'fail': '<b>💔 Не вдалося створити PDF. Надішліть фото ще раз.</b>',
                  'b_done': 'Створити PDF',
                  'b_undo': 'Видалити останнє',
                  'b_clear': 'Очистити все',
                  'b_cancel': 'Скасувати',
                  'b_orig': 'Оригінальна якість',
                  'b_scan': 'Скан (Ч/Б)',
                  'b_new': 'Новий PDF',
                  'b_share': 'Поділитися ботом 🚀',
                  'share_text': '🔥 Перетворюйте фото на PDF і безкоштовно завантажуйте відео! Спробуйте '
                                'цього бота:',
                  'gift_new': '{gift} <b>Щоденний подарунок</b>\n'
                              '\n'
                              '{ok} <b>Ви отримали +{amount} додаткових завантажень на сьогодні!</b>\n'
                              '\n'
                              '<b>🔥 Серія: день {day} / {days}</b>\n'
                              '<b>Кожного {days}-го дня поспіль ви отримуєте ще +{bonus}.</b>\n'
                              '\n'
                              '<b>📥 Сьогодні: {used} / {limit}</b>\n'
                              '<b>Повертайтеся завтра!</b>',
                  'gift_again': '{gift} <b>Щоденний подарунок</b>\n'
                                '\n'
                                '<b>Ви вже забрали сьогоднішній подарунок ✅</b>\n'
                                '\n'
                                '<b>🔥 Серія: день {day} / {days}</b>\n'
                                '<b>📥 Сьогодні: {used} / {limit}</b>\n'
                                '\n'
                                '<b>Повертайтеся завтра (після півночі за часом Ефіопії)!</b>'},
        'ads': {'intro': '[ad] <b>Реклама на каналі @mame_posts</b>\n'
                         '\n'
                         '⏱ <b>Як довго оголошення має триматися на каналі?</b>\n'
                         '\n'
                         '[down] Оберіть нижче',
                'pay_choose': '[card] <b>Оберіть спосіб оплати</b>\n'
                              '\n'
                              '⏱ Тривалість: <b>{hours} год</b>\n'
                              '[money] Ціна: <b>{price}</b>\n'
                              '\n'
                              '[down] Оберіть нижче',
                'pay_cbe': '[bank] <b>Commercial Bank of Ethiopia (CBE)</b>\n'
                           '<code>1000528274394</code>\n'
                           '\n'
                           'Mohammed Seid\n'
                           '\n'
                           '[money] Сума: <b>{price}</b>\n'
                           '\n'
                           '[cam] <b>Після оплати надішліть сюди скриншот платежу.</b>',
                'pay_tele': '[tele] <b>TELEBIRR</b>\n'
                            '<code>+251963266849</code>\n'
                            '\n'
                            '[money] Сума: <b>{price}</b>\n'
                            '\n'
                            '[cam] <b>Після оплати надішліть сюди скриншот платежу.</b>',
                'ask_post': '[ok] <b>Скриншот отримано!</b>\n'
                            '\n'
                            '[down] Тепер надішліть <b>допис</b>, який хочете рекламувати (текст, фото або '
                            'відео).',
                'ask_post_neg': '⏱ <b>12 годин — договірна ціна</b>\n'
                                '\n'
                                'Ціну ви узгодите з адміністратором.\n'
                                '\n'
                                '[down] Надішліть <b>допис</b>, який хочете рекламувати (текст, фото або '
                                'відео).',
                'received': '[ok] <b>Замовлення #{n} отримано!</b>\n'
                            '\n'
                            'Зачекайте, поки адміністратор перевірить вашу оплату та допис. Ми повідомимо '
                            'про результат тут.',
                'received_neg': '[ok] <b>Замовлення #{n} надіслано адміністратору!</b>\n'
                                '\n'
                                'Адміністратор зв’яжеться з вами, щоб узгодити ціну.',
                'scheduled': '[ok] <b>Ваше оголошення схвалено!</b>\n'
                             '\n'
                             '🗓 Його буде опубліковано: <b>{when}</b> (за часом Ефіопії)\n'
                             '⏱ Тривалість: <b>{hours} год</b>',
                'posted': '🎉 <b>Ваше оголошення вже на @mame_posts!</b>\n'
                          '\n'
                          '⏱ Тривалість: <b>{hours} год</b>\n'
                          '🔗 {link}\n'
                          '\n'
                          'Дякуємо!',
                'rejected': '❌ <b>Замовлення #{n} не схвалено.</b>\n'
                            '\n'
                            'Напишіть тут повідомлення, щоб дізнатися деталі в адміністратора.',
                'expired': '⏰ <b>Час вашого оголошення завершився</b> (замовлення #{n})\n'
                           '\n'
                           'Дякуємо! Щоб розмістити рекламу знову, натисніть «Реклама та просування» в меню.',
                'cancelled': '❎ <b>Скасовано.</b>',
                'bad_receipt': '❌ <b>Надішліть скриншот платежу як фото або натисніть «Скасувати».</b>',
                'session': '⌛ Сеанс завершився. Натисніть «Реклама та просування» в меню ще раз.',
                'dur12': '12 годин — 400 ETB',
                'dur24': '24 години — 500 ETB',
                'dur48': '48 годин — 700 ETB',
                'cbe': 'Commercial Bank (CBE)',
                'tele': 'TELEBIRR',
                'cancel': '❌ Скасувати',
                'back': '⬅️ Назад',
                'txid_checking': '[wait] <b>Перевіряємо вашу оплату...</b>',
                'txid_wait': '⏳ <b>Зачекайте, вашу оплату перевіряють.</b>',
                'scr_ok': '[ok] <b>Оплату отримано!</b>\n'
                          '\n'
                          '[down] Тепер надішліть <b>допис</b>, який хочете рекламувати (текст, фото або '
                          'відео).',
                'scr_notreceipt': '❌ <b>Це не схоже на квитанцію про оплату.</b>\n'
                                  '\n'
                                  'Надішліть скриншот платежу. (Залишилося спроб: {left})',
                'scr_wrong': '❌ <b>Схоже, платіж надійшов не на правильний рахунок.</b>\n'
                             '\n'
                             'Оплатіть на рахунок, указаний вище, і надішліть скриншот. (Залишилося спроб: '
                             '{left})',
                'scr_low': '❌ <b>Сплачена сума менша за ціну.</b>\n'
                           '\n'
                           'Сплатіть повну суму й надішліть скриншот. (Залишилося спроб: {left})',
                'scr_old': '❌ <b>Ця квитанція надто стара.</b>\n'
                           '\n'
                           'Надішліть скриншот платежу, який ви щойно здійснили. (Залишилося спроб: {left})',
                'scr_dup': '❌ <b>Цю квитанцію вже використано.</b>\n'
                           '\n'
                           'Якщо ви здійснили новий платіж, надішліть його скриншот. (Залишилося спроб: '
                           '{left})',
                'txid_blocked': '⛔ <b>Не вдалося підтвердити вашу оплату.</b>\n'
                                '\n'
                                'Якщо ви справді заплатили, надішліть скриншот квитанції сюди, у бота, і '
                                'адміністратор її перевірить.'},
        'x': {'share_btn': '🔗 Поділитися ботом 🚀',
              'share_text': 'Спробуйте цього класного бота-завантажувача!🔥',
              'max_video': '⚠️ <b>Максимальний розмір відео: {mb} МБ</b>',
              'join_alert': '❌ Спочатку підпишіться на канали!',
              'join_fail': '⚠️ Не вдалося перевірити підписку на канал.',
              'lang_na': 'Мова недоступна.',
              'placeholder': 'Надішліть посилання 🔗',
              'banned': '🚫 Вас заблоковано.',
              'none': 'немає',
              'st_title': 'Мій статус і статистика',
              'st_user': "Ім'я користувача",
              'st_msgs': 'Ваші повідомлення',
              'st_total': 'Користувачів бота',
              'st_active': 'Активність: висока',
              'today': 'Сьогодні:',
              'audio_cap': 'Витягнуте аудіо (MP3)|Завантажено через',
              'cmds': ['Запустити бота',
                       'Головне меню',
                       'Мій статус',
                       'Тарифи на рекламу',
                       'Способи оплати',
                       'Запросити друзів і виграти',
                       'Допомога та підтримка',
                       'Центр допомоги (FAQ)',
                       'Підключити Pro 💎']}},
 'zh': {'main': {'btn_add': '将机器人添加到聊天',
                 'btn_order': '广告与推广',
                 'btn_price': '价格与费率',
                 'btn_payment': '付款方式',
                 'btn_status': '我的状态与统计',
                 'btn_lang': 'Language | ቋንቋ',
                 'btn_support': '支持与帮助',
                 'btn_back': '返回菜单',
                 'done_msg': '✅ <b>完成！语言已设置。</b>',
                 'loading': '<tg-emoji emoji-id="5305254783542667121">⏳</tg-emoji> <b>加载中，请稍候...</b>',
                 'video_converted': '<tg-emoji emoji-id="5305534793935527938">🎵</tg-emoji> <b>已提取音频</b>\n'
                                    '\n'
                                    '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> '
                                    '<b>转换工具：</b>@{bot_username} & @mame_posts',
                 'video_downloaded': '🚀 <b>下载工具：</b>@{bot_username} & @mame_posts\n'
                                     '\n'
                                     '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>祝观看愉快！</b>',
                 'size_limit': '⚠️ <b>文件超过 50MB！已超出 Telegram 限制。</b>',
                 'fail_download': '💔 <b>无法下载文件！请检查链接是否公开。</b>',
                 'photo_download': '📸 <b>照片已下载</b>\n'
                                   '\n'
                                   '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> '
                                   '<b>下载工具：</b>@{bot_username}',
                 'welcome': '<b>机器人功能：</b> <tg-emoji emoji-id="5305739801314501775">ℹ️</tg-emoji>\n'
                            '\n'
                            '<tg-emoji emoji-id="5260726538302660868">✅</tg-emoji> <b>下载所有社交媒体视频，无水印，</b>\n'
                            '<tg-emoji emoji-id="5260726538302660868">✅</tg-emoji> <b>视频转音频，</b>\n'
                            '<tg-emoji emoji-id="5321004106494526877">🎤</tg-emoji> <b>语音 ⇄ MP3</b>\n'
                            '<tg-emoji emoji-id="5257974976094412956">🖼</tg-emoji> <b>照片 ➝ PDF</b>\n'
                            '<tg-emoji emoji-id="5884290437459480896">📸</tg-emoji> <b>二维码生成</b>\n'
                            '<tg-emoji emoji-id="5305789043114549850">✍️</tg-emoji> <b>花式文字</b>\n'
                            '<tg-emoji emoji-id="5039789890133296083">💰</tg-emoji> <b>每周比赛和奖品，</b>\n'
                            '<tg-emoji emoji-id="5041975203853239332">🎁</tg-emoji> <b>每日礼物。</b>\n'
                            '\n'
                            '<b>还有更多功能。</b> <tg-emoji emoji-id="5199785165735367039">⚡️</tg-emoji>',
                 'price': '<tg-emoji emoji-id="5447458260200214425">💰</tg-emoji> <b>广告费率</b>\n'
                          '\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 12 小时 — <b>面议，ETB</b>\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 24 小时 — <b>500 ETB</b>\n'
                          '<tg-emoji emoji-id="5199628545457923796">📌</tg-emoji> 48 小时 — <b>700 ETB</b>\n'
                          '\n'
                          '选择方案并前往付款方式 <tg-emoji emoji-id="5463249828450424568">🤝</tg-emoji>',
                 'order': '<tg-emoji emoji-id="5197304993920616826">📢</tg-emoji> <b>在 @mame_posts '
                          '频道投放广告</b>\n'
                          '\n'
                          '<tg-emoji emoji-id="5305634553140912174">👇</tg-emoji> 请在下方发送您的推广帖子并查看我们的费率 '
                          '<tg-emoji emoji-id="5305739801314501775">ℹ️</tg-emoji>',
                 'payment': '<tg-emoji emoji-id="5186349709169525403">💳</tg-emoji> <b>付款方式</b>\n'
                            '\n'
                            '<tg-emoji emoji-id="5961054379350955385">🏦</tg-emoji> <b>Commercial Bank of '
                            'Ethiopia (CBE)</b>\n'
                            '<code>1000528274394</code>\n'
                            '\n'
                            'Mohammed Seid\n'
                            '\n'
                            '<tg-emoji emoji-id="5960632377339285724">📱</tg-emoji> <b>TELEBIRR</b>\n'
                            '<code>+251963266849</code>\n'
                            '\n'
                            '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>付款后请发送收据截图！</b>',
                 'support': '<tg-emoji emoji-id="5305545479814161889">💬</tg-emoji> <b>支持与下载帮助</b>\n'
                            '\n'
                            '<tg-emoji emoji-id="5305655375142364109">📺</tg-emoji> <b>下载视频/照片：</b>发送 '
                            'TikTok、Instagram、Facebook、Reddit、Twitch、Vimeo、SoundCloud、Threads 等链接。\n'
                            '\n'
                            '<tg-emoji emoji-id="5305289658677108341">📹</tg-emoji> <b>视频转音频：</b>发送任意视频即可转换为 '
                            'MP3。\n'
                            '\n'
                            '<tg-emoji emoji-id="5949327894567195412">👩\u200d💻</tg-emoji> 您可以在此留言联系管理员。',
                 'msg_received': '✅ 已收到消息。如有需要，管理员会回复。',
                 'joined_ok': '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>您已加入频道。</b>\n'
                              '\n'
                              '请重新发送链接。',
                 'tg_limit': '⚠️ <b>Telegram 机器人无法下载超过 20MB 的视频。</b>',
                 'limit_reached': '⛔ <b>您已用完今天的额度：{limit} 次下载/转换。</b>\n\n请明天再试（埃塞俄比亚时间午夜重置）。',
                 'btn_invite': '邀请好友',
                 'btn_myads': '📋 我的广告',
                 'btn_services': '其他服务',
                 'btn_gift': '每日礼物',
                 'btn_cancel': '取消',
                 'btn_pdf': '照片 ➝ PDF',
                 'joined_pdf': '<tg-emoji emoji-id="5260463209562776385">✅</tg-emoji> <b>您已加入频道。</b>\n'
                               '\n'
                               '<b>请再次点击“照片 ➝ PDF”；如果已发送照片，请点击“生成 PDF”。</b>',
                 'price_users': '👥 已有 <b>{n}+ 位用户</b>在使用此机器人'},
        'force': ('<tg-emoji emoji-id="6034962180875490251">🔒</tg-emoji> <b>请先加入下方频道才能使用机器人！</b>\n'
                  '\n'
                  '1️⃣ <tg-emoji emoji-id="5267442591548320083">📢</tg-emoji> <b>点击“加入频道”：</b>\n'
                  '2️⃣ <tg-emoji emoji-id="5305749202997911340">✅</tg-emoji> <b>点击“我已加入”，然后重新发送链接！</b>',
                  '加入频道',
                  '我已加入'),
        'usage': ('今日使用', '剩余 {n} 天', '💎 需要更高额度？/pro'),
        'faq': '帮助中心',
        'yt': '▶️ <b>YouTube 下载仅限 Pro 会员。</b>\n\n💎 点击下方升级为 Pro。',
        'long': '⏱ <b>此视频超过 {mins} 分钟。</b>请尝试较短的视频。',
        'unsup': '⚠️ <b>抱歉，不支持此链接。</b>\n'
                 '\n'
                 '机器人只能下载受支持网站的视频，例如 TikTok、Instagram、YouTube、Facebook、Twitter (X) 和 Vimeo。\n'
                 '\n'
                 '❓ 更多帮助请点击“帮助中心”。',
        'dlx': {'checking': '🔎 <b>正在检查链接...</b>',
                'pick': '🎬 <b>{title}</b>\n⏱ {dur}\n\n<b>请选择画质 👇</b>\n<i>如果文件超过 {cap}，画质会自动降低。</i>',
                'yt_pro': '▶️ <b>YouTube 下载仅限 Pro 会员。</b>\n\n💎 Pro：高清画质、长视频和更高的每日额度。',
                'yt_fail': '⚠️ <b>目前无法访问 YouTube。</b>\n\n请稍后再试。（未扣除您的每日额度）',
                'live': '⚠️ <b>无法下载直播。</b>',
                'too_long': '⚠️ <b>此视频超过 {mins} 分钟，无法下载。</b>',
                'expired': '⏳ 已过期。请重新发送链接。',
                'busy': '⏳ 正在处理中，请稍候。',
                'lock': '🔒 高于 {h}p 的画质仅限 Pro 会员。',
                'lock_msg': '💎 <b>高清画质仅限 Pro 会员。</b>',
                'lock_btn': '🔒 {h}p · Pro',
                'down': 'ℹ️ <b>文件超过 {cap}，因此画质已降至 {h}p。</b>',
                'too_big': '⚠️ <b>文件超过 {cap}，无法发送。</b>\n\n请选择较低画质或 MP3。',
                'no_subs': 'ℹ️ 未找到此语言的字幕。',
                'thumb_fail': '⚠️ 无法获取缩略图。',
                'mp3': '🎵 MP3',
                'thumb': '🖼 缩略图',
                'cancel': '❌ 取消',
                'auto': '自动'},
        'growth': {'invite': '{gift} <b>邀请好友，赢取奖品！</b>\n'
                             '\n'
                             '<b>用您的链接邀请好友。每周前 3 名获奖：</b>\n'
                             '\n'
                             '{gold} <b>第 1 名 — {p1}</b>\n'
                             '{silver} <b>第 2 名 — {p2}</b>\n'
                             '{bronze} <b>第 3 名 — {p3}</b>\n'
                             '<b>第 4、5 名 — 赠送 1 天 💎 Pro</b>\n'
                             '\n'
                             '💎 <a href="https://t.me/Ads_poster1botChannel/15">Pro 权益</a>\n'
                             '\n'
                             '{linkp} <b>您的链接：</b>\n'
                             '<code>{link}</code>\n'
                             '\n'
                             '{users} <b>已邀请好友：{total}（本周：{week}）</b>\n'
                             '\n'
                             '{trophy} <b>本周前 {top} 名</b>\n'
                             '\n'
                             '{board}\n'
                             '\n'
                             '{pin} <b>您的排名：{myrank}</b>\n'
                             '{hourglass} <b>比赛结束时间：周日晚上 9:00（剩余：{left}）</b>',
                   'empty': '<b>还没有人邀请好友——来当第一个吧！🚀</b>',
                   'rank': '#{r}',
                   'people': '{n} 位好友',
                   'left': '{d}天{h}小时',
                   'card': '{n} ETB 卡',
                   'pro_gift': '+ {d} 天 💎 Pro',
                   'share_btn': '📤 分享我的链接',
                   'share_text': '🔥 免费下载任何视频！试试这个机器人：',
                   'joined': '🎉 <b>有新朋友通过您的链接加入了！</b>\n<b>{who}</b>\n\n<b>👥 累计邀请：{total}</b>',
                   'ann_title': '{trophy} <b>本周获奖者！</b>',
                   'ann_new': '🚀 <b>新的一周开始了！邀请好友赢大奖。</b>',
                   'invite_btn': '🎁 邀请好友',
                   'myads_title': '📋 <b>我的广告</b>',
                   'myads_none': '<b>您还没有广告。</b>',
                   'again': '🔄 再次下单',
                   'st': {'pending': '⏳ 等待管理员',
                          'scheduled': '🗓 已安排：{t}',
                          'posted': '🟢 展示至 {t}',
                          'expired': '✔️ 已结束',
                          'removed': '✔️ 已结束',
                          'rejected': '❌ 已拒绝',
                          'cancelled': '❌ 已取消'},
                   'hours': '小时'},
        'pro_support': '🆘 <b>付款支持</b>\n'
                       '\n'
                       '如果出现问题或您没有收到已付款的内容，请向管理员发送：\n'
                       '• Stars 数量和日期\n'
                       '• 您的 Telegram ID：<code>{uid}</code>\n'
                       '\n'
                       '我们会解决问题或为您退款。',
        'pro_refund': '↩️ <b>您的付款已退还。</b>Pro 已取消。',
        'pro': {'info': '{e_gem} <b>升级 Pro</b>\n\n<b>Pro 权益：</b>\n{lines}\n\n{status}\n\n请选择方案 👇',
                'l_dl': '{e_dl} 每天 {n} 次下载',
                'l_yt': '▶️ YouTube 下载',
                'l_hd': '{e_hd} 高清视频最高 {hd}p',
                'l_long': '⏱ 下载最长 {mins} 分钟的视频（最大 {gb} GB）',
                'l_v2a': '🎞➝{e_audio} 视频转音频最大 {mb}MB',
                'l_vm': '{e_audio} 语音 ⇄ MP3 最长 {mins} 分钟',
                'l_vm_big': '{e_audio} 语音 ⇄ MP3 最长 {mins} 分钟、最大 {mb}MB',
                'l_pdf': '{e_pdf} 照片 ➝ PDF 最多 {photos} 张',
                'l_qr': '{e_tools} 每天 {n} 个二维码',
                'l_stk': '{e_tools} 每天 {n} 张照片 ➝ 贴纸',
                'l_cut': '{e_tools} 无限音频剪辑',
                'l_prio': '{e_bolt} 优先极速下载',
                'active': '{e_ok} <b>您是 Pro 会员</b> — 有效期至 <b>{date}</b>',
                'free': '🆓 您目前使用免费方案。',
                'btn_star': '{days} 天 · {n} Stars',
                'btn_man': '{days} 天 · {n} ETB',
                'btn_back': '⬅️ 返回',
                'btn_cancel': '❌ 取消',
                'inv_title': 'Pro — {days} 天',
                'inv_desc': '{days} 天内享受更高的每日额度、高清视频和更长音频。',
                'man': '🏦 <b>手动付款 — {days} 天（{n} ETB）</b>\n'
                       '\n'
                       '🏦 <b>Commercial Bank of Ethiopia (CBE)</b>\n'
                       '<code>{cbe}</code>\n'
                       '{name}\n'
                       '\n'
                       '📱 <b>Telebirr</b>\n'
                       '<code>{tele}</code>\n'
                       '\n'
                       '✅ 付款后，请<b>在此发送收据截图。</b>\n'
                       '我们确认后会立即开通 Pro。',
                'man_wait': '✅ 已收到收据。我们会尽快确认并开通 Pro，您将收到通知。',
                'granted': '🎉 <b>Pro 已开通！</b>有效期至 <b>{date}</b>。查看 /status。',
                'rejected': '❌ 我们无法验证您的付款。如有误，请使用 /help。',
                'cancelled': '已取消。'},
        'pro_exp': ('⏳ <b>您的 Pro 将在 {n} 天后（{date}）到期。</b>\n\n立即续费，天数将叠加到当前到期日。',
                    '⌛ <b>您的 Pro 已到期。</b>\n\n请在下方续费，以重新获得高清画质和更高额度。'),
        'tools': {'svc_title': '{svc} <b>其他服务</b>\n\n<b>请选择服务：</b>',
                  'svc_pdf': '照片 ➝ PDF',
                  'svc_vm': '语音 ⇄ MP3',
                  'svc_qr': '二维码生成器',
                  'qr_title': '{qr_tv} <b>二维码生成器</b>\n\n<b>请选择二维码类型：</b>',
                  'qr_t_link': '🔗 链接或文字',
                  'qr_t_wifi': '📶 Wi-Fi',
                  'qr_t_phone': '📞 电话号码',
                  'qr_t_wa': '💬 WhatsApp',
                  'qr_t_tg': '✈️ Telegram',
                  'qr_ask_link': '{pen} <b>请发送链接或文字：</b>\n\n<b>最多 {max} 个字符。</b>',
                  'qr_ask_wifi': '{pen} <b>请发送 Wi-Fi 名称（SSID）：</b>',
                  'qr_ask_pass': '{pen} <b>请发送 Wi-Fi 密码：</b>\n'
                                 '\n'
                                 '<b>如果是开放网络，请发送 -</b>\n'
                                 '<b>🔒 密码不会被保存，机器人会删除您的消息。</b>',
                  'qr_ask_phone': '{pen} <b>请发送电话号码：</b>\n\n<b>示例：+251911234567</b>',
                  'qr_ask_wa': '{pen} <b>请发送 WhatsApp 号码：</b>\n\n<b>示例：+251911234567 或 0911234567</b>',
                  'qr_ask_tg': '{pen} <b>请发送 Telegram @用户名或 t.me 链接：</b>\n\n<b>示例：@mame_posts</b>',
                  'qr_long': '{cross} <b>文字太长了。最多 {max} 个字符。</b>',
                  'qr_bad_wifi': '{cross} <b>名称为空或超过 32 个字符。</b>',
                  'qr_bad_pass': '{cross} <b>密码必须为 8 到 63 个字符（开放网络请发送 -）。</b>',
                  'qr_bad_phone': '{cross} <b>这不是有效的电话号码，请重试。</b>',
                  'qr_bad_tg': '{cross} <b>这不是有效的 @用户名或 t.me 链接，请重试。</b>',
                  'qr_color': '{art} <b>请选择二维码颜色：</b>',
                  'qr_c_k': '⚫ 黑色',
                  'qr_c_b': '🔵 蓝色',
                  'qr_c_g': '🟢 绿色',
                  'qr_c_r': '🔴 红色',
                  'qr_making': '{wait} <b>正在处理...</b>',
                  'qr_done': '{done} <b>您的二维码已生成</b> @{bot}\n\n<b>⚠️ 扫描前请先检查链接。</b>',
                  'qr_b_file': '📎 以文件形式发送（保持画质）',
                  'qr_b_again': '新建二维码',
                  'qr_limit': '{cross} <b>您已用完今天 {limit} 个二维码的额度。请明天再试。</b>',
                  'qr_fail': '{cross} <b>无法生成二维码，请重试。</b>',
                  'svc_stk': '照片 ➝ 贴纸',
                  'stk_intro': '{art} <b>照片 ➝ 贴纸</b>\n'
                               '\n'
                               '<b>发送一张照片，我会把它变成贴纸（512px WebP）。</b>\n'
                               '\n'
                               '<b>照片必须小于 20MB。</b>',
                  'stk_style': '{art} <b>请选择贴纸形状：</b>',
                  'stk_s_full': '🖼 完整照片',
                  'stk_s_square': '⬛ 方形',
                  'stk_s_round': '⭕ 圆形',
                  'stk_making': '{wait} <b>正在处理...</b>',
                  'stk_done': '{done} <b>您的贴纸已生成</b> @{bot}\n'
                              '\n'
                              '<b>💡 要将其添加到您自己的贴纸包，请点击“以文件形式发送”，然后发送给 @Stickers。</b>',
                  'stk_b_file': '📎 以文件形式发送（用于 @Stickers）',
                  'stk_b_again': '新建贴纸',
                  'stk_big': '{cross} <b>这张照片超过 20MB，请发送较小的照片。</b>',
                  'stk_limit': '{cross} <b>您已用完今天 {limit} 个贴纸的额度。请明天再试。</b>',
                  'stk_fail': '{cross} <b>无法生成贴纸，请换一张照片试试。</b>',
                  'svc_cut': '音频剪辑 🎧',
                  'cut_intro': '{cut_tv} <b>音频剪辑 | 铃声</b>\n'
                               '\n'
                               '<b>发送 MP3、音频文件或语音消息，我会剪出您想要的片段。</b>\n'
                               '\n'
                               '<b>最大 {mb}MB，最长 {mins} 分钟。</b>',
                  'cut_len': ' （时长 {t}）',
                  'cut_ask': '{ok} <b>已收到您的文件{len}。</b>\n'
                             '\n'
                             '{pen} <b>请发送要剪切的片段（起点 - 终点）：</b>\n'
                             '<b>示例：0:10-0:40 或 10-40</b>\n'
                             '<b>只发一个数字（例如 30）则剪切前 30 秒。</b>',
                  'cut_bad': '{cross} <b>格式无效。请按以下格式填写：0:10-0:40 或 10-40</b>',
                  'cut_order': '{cross} <b>终点必须晚于起点，至少相差 1 秒。</b>',
                  'cut_out': '{cross} <b>终点超出了文件时长（{t}），请重试。</b>',
                  'cut_maxlen': '{cross} <b>剪切的片段最长为 {mins} 分钟。</b>',
                  'cut_big': '{cross} <b>该文件超过 {mb}MB，请发送较小的文件。</b>',
                  'cut_long': '{cross} <b>最长时长为 {mins} 分钟。</b>',
                  'cut_making': '{wait} <b>正在剪切...</b>',
                  'cut_done': '{done} <b>您的剪辑已完成</b>（{a} – {b}） @{bot}',
                  'cut_b_more': '✂️ 再剪一段',
                  'cut_b_ios': '📱 iPhone 铃声 (.m4r)',
                  'cut_b_again': '新文件',
                  'cut_limit': '{cross} <b>您已用完今天 {limit} 次剪辑的额度。请明天再试。</b>',
                  'cut_fail': '{cross} <b>无法剪切音频，请重新发送文件。</b>',
                  'faq_title': '{faq_tv} <b>帮助中心（常见问题）</b>\n\n<b>请选择主题：</b>',
                  'faq_try': '▶️ 试一试',
                  'faq_l_dl': '📥 下载',
                  'faq_list': '⬅ 返回列表',
                  'faq_l_v2a': '🎬 视频 → MP3',
                  'faq_l_ads': '📢 广告',
                  'faq_l_pdf': '🖼 照片 → PDF',
                  'faq_l_fancy': '✨ 花式文字',
                  'faq_l_vm': '🎙 语音 ⇄ MP3',
                  'faq_l_cut': '✂️ 音频剪辑',
                  'faq_l_qr': '📺 二维码',
                  'faq_l_stk': '🏷 贴纸',
                  'faq_l_gift': '🎁 礼物与额度',
                  'faq_l_inv': '👥 邀请好友',
                  'faq_l_add': '➕ 添加机器人',
                  'faq_l_help': '❗ 问题排查',
                  'faq_a_dl': '{dl_ic} <b>如何下载视频？</b>\n'
                              '\n'
                              '{n1} <b>直接把链接发给机器人。</b>\n'
                              '{n2} <b>机器人会下载并发回给您。</b>\n'
                              '\n'
                              '{ok} <b>支持：TikTok、Instagram、YouTube（长视频和 Shorts）、Twitter '
                              '(X)、Facebook、Reddit、Twitch、Vimeo、SoundCloud、Threads 等。</b>\n'
                              '\n'
                              '{dl_ic} <b>每天可免费下载 {dl} 次（每日礼物可增加更多）。</b>\n'
                              '{warn} <b>由于 Telegram 的限制，超过 50MB 的文件无法发送。</b>',
                  'faq_a_v2a': '{v2a_ic} <b>视频转 MP3</b>\n'
                               '\n'
                               '{n1} <b>把手机里的任意视频发给机器人。</b>\n'
                               '{n2} <b>机器人会将其转换为 MP3 音频文件并发回给您。</b>',
                  'faq_a_ads': '{ads_ic} <b>如何投放广告？</b>\n'
                               '\n'
                               '{n1} <b>点击主菜单中的“广告与推广”。</b>\n'
                               '{n2} <b>发送您想要推广的帖子。</b>\n'
                               '{n3} <b>查看价格，告诉管理员您选择的方案，并打开付款方式。</b>\n'
                               '{n4} <b>付款后，请发送付款截图。</b>\n'
                               '\n'
                               '{clip} <b>“我的广告”会显示您广告的状态。</b>',
                  'faq_a_pdf': '{photo} <b>照片转 PDF</b>\n'
                               '\n'
                               '{n1} <b>点击“照片 ➝ PDF”。</b>\n'
                               '{n2} <b>发送您的照片（最多 {pdf_photos} 张）。</b>\n'
                               '{n3} <b>完成后，请选择画质：</b>\n'
                               '<b>• 原始画质：保持照片原样（截图和彩色图片）</b>\n'
                               '<b>• 扫描：像扫描仪一样清晰的黑白效果（文档和书籍的照片）</b>\n'
                               '\n'
                               '{cal} <b>每天可生成 {pdf_daily} 个 PDF。</b>',
                  'faq_a_fancy': '{pen} <b>花式文字</b>\n'
                                 '\n'
                                 '{n1} <b>点击“花式文字”。</b>\n'
                                 '{n2} <b>用英文字母发送您的名字或文字（最多 {fancy_max} 个字符）。</b>\n'
                                 '{n3} <b>机器人会以多种样式为其装饰，复制您喜欢的即可。</b>\n'
                                 '\n'
                                 '{bulb} <b>适用于 Telegram 昵称、个人简介和帖子。</b>',
                  'faq_a_vm': '{mic1} <b>语音 ⇄ MP3</b>\n'
                              '\n'
                              '{hp} <b>发送 MP3 或音频文件 ➝ 转换为语音消息。</b>\n'
                              '{mic1} <b>发送语音消息 ➝ 转换为 MP3；机器人会询问文件名（/rnd 使用随机名称，/cancel 取消）。</b>\n'
                              '\n'
                              '<b>最大 {mb}MB，最长 {mins} 分钟，每天可转换 {vm_daily} 次。</b>',
                  'faq_a_cut': '{cut_btn} <b>音频剪辑（铃声）</b>\n'
                               '\n'
                               '{n1} <b>发送 MP3、音频文件或语音消息。</b>\n'
                               '{n2} <b>写下要剪切的片段：0:10-0:40 或 10-40（只写一个数字则从开头剪切）。</b>\n'
                               '{n3} <b>您会收到剪好的片段；40 秒以内的剪辑还会附带 iPhone 铃声 (.m4r) 按钮。</b>\n'
                               '\n'
                               '<b>最大 {mb}MB，最长 {mins} 分钟，每天可剪辑 {cut_daily} 次。</b>',
                  'faq_a_qr': '{qr_tv} <b>二维码生成器</b>\n'
                              '\n'
                              '{n1} <b>选择类型：链接或文字、Wi-Fi、电话号码、WhatsApp 或 Telegram。</b>\n'
                              '{n2} <b>发送内容并选择颜色。</b>\n'
                              '{n3} <b>您会收到二维码图片；“以文件形式发送”可保持完整画质。</b>\n'
                              '\n'
                              '{lock} <b>Wi-Fi 密码不会被保存。</b>\n'
                              '<b>最多 {qr_max} 个字符，每天可生成 {qr_daily} 个二维码。</b>',
                  'faq_a_stk': '{art} <b>照片转贴纸</b>\n'
                               '\n'
                               '{n1} <b>发送一张照片。</b>\n'
                               '{n2} <b>选择形状：完整照片、方形或圆形。</b>\n'
                               '{n3} <b>您会收到贴纸。要将其添加到您自己的贴纸包，请点击“以文件形式发送”，然后发送给 @Stickers。</b>\n'
                               '\n'
                               '<b>最大 {mb}MB，每天可生成 {stk_daily} 个贴纸。</b>',
                  'faq_a_gift': '{gift} <b>每日礼物与下载额度</b>\n'
                                '\n'
                                '{dl_ic} <b>每天可免费下载 {dl} 次；额度每天更新。</b>\n'
                                '{gift} <b>每天点击“每日礼物”：可额外获得 +{gift_n} 次下载。</b>\n'
                                '{fire} <b>连续点击 {days} 天，还可再获得 +{streak} 次。</b>',
                  'faq_a_inv': '{inv_ic} <b>邀请好友，赢取奖品</b>\n'
                               '\n'
                               '{n1} <b>点击“邀请好友”并分享您的链接。</b>\n'
                               '{n2} <b>通过您的链接加入的好友会计入您的邀请数。</b>\n'
                               '{n3} <b>每周邀请人数前 3 名的用户将获得奖品。</b>\n'
                               '\n'
                               '{wait} <b>比赛于周日晚上 9:00（埃塞俄比亚时间）结束，随后开始新的一周。</b>',
                  'faq_a_add': '{add_ic} <b>将机器人添加到聊天</b>\n\n<b>点击主菜单中的“将机器人添加到聊天”，然后选择您想要的群组。</b>',
                  'faq_a_help': '{faq_tv} <b>遇到问题了吗？</b>\n'
                                '\n'
                                '{dl_ic} <b>如果下载失败：</b>\n'
                                '<b>• 请检查链接是否完整且正确。</b>\n'
                                '<b>• 请检查视频是否为私密或已被删除。</b>\n'
                                '<b>• 请检查您是否已用完今天的免费额度（{dl}）。</b>\n'
                                '<b>• 超过 50MB 的文件无法发送。</b>\n'
                                '<b>• 请稍等片刻后重试。</b>\n'
                                '\n'
                                '<b>💎 Pro 权益：</b>\n'
                                '<b>• YouTube 下载</b>\n'
                                '<b>• 最高 1080p 画质（免费版：最高 720p）</b>\n'
                                '<b>• 视频转 MP3（最大 100MB）</b>\n'
                                '<b>• 长视频和大文件</b>\n'
                                '<b>• 更高的每日额度</b>\n'
                                '\n'
                                '<b>详细说明请查看频道：</b>\n'
                                'https://t.me/Ads_poster1botChannel\n'
                                '\n'
                                '{chat} <b>仍然无法解决？请点击“支持与帮助”并联系管理员。</b>',
                  'vm_intro': '{mic1} <b>语音 ⇄ MP3</b> {hp} <b>| 语音</b> {mic2} <b>⇄ MP3</b>\n'
                              '\n'
                              '<b>发送文件，机器人会自动识别类型：</b>\n'
                              '{mic1} <b>语音消息 ➝ MP3 文件</b>\n'
                              '\n'
                              '<b>最大 {mb}MB，最长 {mins} 分钟。</b>\n'
                              '\n'
                              '{hp} {again}{mic1}',
                  'vm_name': '{ok} <b>已收到您的语音消息！</b>\n\n{pen} <b>请输入 MP3 文件的名称：</b>\n<b>或点击“随机名称”。</b>',
                  'vm_making': '{wait} <b>正在处理...</b>',
                  'vm_done_mp3': '{done} <b>您的 MP3 文件已就绪</b> @{bot}\n\n{hp} {again}{mic1}',
                  'vm_done_voice': '{done} <b>您的语音消息已就绪</b> @{bot}\n\n{hp} {again}{mic1}',
                  'vm_big': '{cross} <b>文件超过 {mb}MB。</b>',
                  'vm_long': '{cross} <b>时长超过 {mins} 分钟。</b>',
                  'vm_resbig': '{cross} <b>此音频太长：转换结果将超过 50MB（Telegram 限制）。</b>',
                  'vm_notaudio': '<b>请发送 MP3 / 音频文件或语音消息。</b>',
                  'vm_fail': '{cross} <b>无法转换，请换一个文件试试。</b>',
                  'vm_limit': '{cross} <b>您今天已使用 {limit} 次。</b>\n\n<b>请明天再试（埃塞俄比亚时间午夜之后）。</b>',
                  'vm_again': '新文件',
                  'vm_random': '🎲 随机名称',
                  'vm_cancel': '取消',
                  'svc_fancy': '花式文字',
                  'f_intro': '{pen} <b>花式文字</b>\n'
                             '\n'
                             '{art} <b>让您的名字更好看：</b>\n'
                             '\n'
                             '<b>请输入您的名字或任意英文字母文字。</b>\n'
                             '<b>示例：Mame ➝ 𝓜𝓪𝓶𝓮 · 𝐌𝐚𝐦𝐞 · мαмє · ᴍᴀᴍᴇ 等等....</b>\n'
                             '<b>点击您喜欢的样式即可复制。</b> {hundred}',
                  'f_result': '{art} <b>给您：</b>',
                  'f_tap': '{hundred} <b>点击您喜欢的样式即可复制。</b>',
                  'f_nolatin': '<b>阿姆哈拉字母不会改变，只会为其添加装饰。</b>',
                  'f_long': '<b>文字太长了，请控制在 {max} 个字符以内。</b>',
                  'f_again': '新文字',
                  'f_back': '返回其他服务',
                  'svc_gift': '每日礼物',
                  'intro': '{photo} <b>照片 ➝</b> {pdf} <b>PDF</b>\n'
                           '\n'
                           '<b>请发送您的照片（最多 {max} 张）。</b>\n'
                           '<b>为获得最佳画质，请以文件（文档）形式发送。</b>\n'
                           '<b>完成后，请点击“生成 PDF”。</b>',
                  'status': '{photo} <b>已收到照片：{n} / {max}</b>\n\n<b>您可以继续发送，或点击“生成 PDF”。</b>',
                  'choose': '{pdf} <b>请选择 PDF 类型：</b>\n'
                            '\n'
                            '{photo} <b>原始画质 — 保持照片原样</b>\n'
                            '{pdf} <b>扫描 — 黑白，明亮清晰（适用于文档）</b>',
                  'making': '{wait} <b>正在生成您的 PDF...</b>',
                  'ready': '{done} <b>您的 PDF 已就绪 — 共 {pages} 页</b>\n\n<b>@{bot}</b>',
                  'skipped': '\n<b>⚠️ 有 {k} 个文件无法读取（已跳过）。</b>',
                  'cancelled': '{trash} <b>已取消。</b>',
                  'too_many': '<b>⚠️ 最多 {max} 张照片。</b>',
                  'too_big': '<b>⚠️ 该文件超过 20MB，请发送较小的文件。</b>',
                  'only_photos': '<b>⚠️ 请只发送照片。</b>',
                  'no_photos': '请先发送一些照片',
                  'expired': '会话已过期，请重新开始',
                  'limit': '<b>⛔ 您已用完今天 {limit} 个 PDF 的额度。</b>\n\n<b>请明天再试（埃塞俄比亚时间午夜重置）。</b>',
                  'fail': '<b>💔 无法生成 PDF，请重新发送照片。</b>',
                  'b_done': '生成 PDF',
                  'b_undo': '删除最后一张',
                  'b_clear': '全部清除',
                  'b_cancel': '取消',
                  'b_orig': '原始画质',
                  'b_scan': '扫描（黑白）',
                  'b_new': '新建 PDF',
                  'b_share': '分享机器人 🚀',
                  'share_text': '🔥 免费将照片转为 PDF 并下载视频！试试这个机器人：',
                  'gift_new': '{gift} <b>每日礼物</b>\n'
                              '\n'
                              '{ok} <b>您今天获得了 +{amount} 次额外下载！</b>\n'
                              '\n'
                              '<b>🔥 连续签到：第 {day} / {days} 天</b>\n'
                              '<b>每连续第 {days} 天，您还可再获得 +{bonus} 次。</b>\n'
                              '\n'
                              '<b>📥 今日：{used} / {limit}</b>\n'
                              '<b>明天再来哦！</b>',
                  'gift_again': '{gift} <b>每日礼物</b>\n'
                                '\n'
                                '<b>您今天已经领取过礼物了 ✅</b>\n'
                                '\n'
                                '<b>🔥 连续签到：第 {day} / {days} 天</b>\n'
                                '<b>📥 今日：{used} / {limit}</b>\n'
                                '\n'
                                '<b>明天再来（埃塞俄比亚时间午夜之后）！</b>'},
        'ads': {'intro': '[ad] <b>在 @mame_posts 频道投放广告</b>\n\n⏱ <b>您的广告要在频道中展示多长时间？</b>\n\n[down] 请在下方选择',
                'pay_choose': '[card] <b>请选择付款方式</b>\n'
                              '\n'
                              '⏱ 时长：<b>{hours} 小时</b>\n'
                              '[money] 价格：<b>{price}</b>\n'
                              '\n'
                              '[down] 请在下方选择',
                'pay_cbe': '[bank] <b>Commercial Bank of Ethiopia (CBE)</b>\n'
                           '<code>1000528274394</code>\n'
                           '\n'
                           'Mohammed Seid\n'
                           '\n'
                           '[money] 金额：<b>{price}</b>\n'
                           '\n'
                           '[cam] <b>付款后，请在此发送付款截图。</b>',
                'pay_tele': '[tele] <b>TELEBIRR</b>\n'
                            '<code>+251963266849</code>\n'
                            '\n'
                            '[money] 金额：<b>{price}</b>\n'
                            '\n'
                            '[cam] <b>付款后，请在此发送付款截图。</b>',
                'ask_post': '[ok] <b>已收到截图！</b>\n\n[down] 现在请发送您想要推广的<b>帖子</b>（文字、照片或视频）。',
                'ask_post_neg': '⏱ <b>12 小时 — 面议</b>\n\n您将与管理员商定价格。\n\n[down] 请发送您想要推广的<b>帖子</b>（文字、照片或视频）。',
                'received': '[ok] <b>已收到订单 #{n}！</b>\n\n请稍候，管理员正在核对您的付款和帖子。我们会在此告知您结果。',
                'received_neg': '[ok] <b>订单 #{n} 已发送给管理员！</b>\n\n管理员会联系您商定价格。',
                'scheduled': '[ok] <b>您的广告已通过审核！</b>\n'
                             '\n'
                             '🗓 发布时间：<b>{when}</b>（埃塞俄比亚时间）\n'
                             '⏱ 时长：<b>{hours} 小时</b>',
                'posted': '🎉 <b>您的广告现已在 @mame_posts 上线！</b>\n\n⏱ 时长：<b>{hours} 小时</b>\n🔗 {link}\n\n谢谢您！',
                'rejected': '❌ <b>订单 #{n} 未通过审核。</b>\n\n请在此留言，向管理员询问详情。',
                'expired': '⏰ <b>您的广告时间已结束</b>（订单 #{n}）\n\n谢谢您！如需再次投放广告，请点击菜单中的“广告与推广”。',
                'cancelled': '❎ <b>已取消。</b>',
                'bad_receipt': '❌ <b>请以照片形式发送付款截图，或点击“取消”。</b>',
                'session': '⌛ 会话已过期。请再次点击菜单中的“广告与推广”。',
                'dur12': '12 小时 — 400 ETB',
                'dur24': '24 小时 — 500 ETB',
                'dur48': '48 小时 — 700 ETB',
                'cbe': 'Commercial Bank (CBE)',
                'tele': 'TELEBIRR',
                'cancel': '❌ 取消',
                'back': '⬅️ 返回',
                'txid_checking': '[wait] <b>正在核对您的付款...</b>',
                'txid_wait': '⏳ <b>请稍候，正在核对您的付款。</b>',
                'scr_ok': '[ok] <b>已收到付款！</b>\n\n[down] 现在请发送您想要推广的<b>帖子</b>（文字、照片或视频）。',
                'scr_notreceipt': '❌ <b>这看起来不像付款凭证。</b>\n\n请发送付款截图。（剩余尝试次数：{left}）',
                'scr_wrong': '❌ <b>该付款似乎没有付到正确的账户。</b>\n\n请向上方显示的账户付款，并发送截图。（剩余尝试次数：{left}）',
                'scr_low': '❌ <b>付款金额低于价格。</b>\n\n请支付全额并发送截图。（剩余尝试次数：{left}）',
                'scr_old': '❌ <b>此凭证已过期（时间太久）。</b>\n\n请发送您刚刚完成的付款的截图。（剩余尝试次数：{left}）',
                'scr_dup': '❌ <b>此凭证已被使用过。</b>\n\n如果您重新付款了，请发送新付款的截图。（剩余尝试次数：{left}）',
                'txid_blocked': '⛔ <b>我们无法验证您的付款。</b>\n\n如果您确实已付款，请在此机器人中发送您的凭证截图，管理员会进行核实。'},
        'x': {'share_btn': '🔗 分享机器人 🚀',
              'share_text': '试试这个超棒的下载机器人！🔥',
              'max_video': '⚠️ <b>视频最大大小：{mb}MB</b>',
              'join_alert': '❌ 请先加入频道！',
              'join_fail': '⚠️ 无法验证频道成员身份。',
              'lang_na': '该语言不可用。',
              'placeholder': '发送链接 🔗',
              'banned': '🚫 您已被封禁。',
              'none': '无',
              'st_title': '我的状态与统计',
              'st_user': '用户名',
              'st_msgs': '您的消息数',
              'st_total': '机器人用户数',
              'st_active': '活跃度：活跃',
              'today': '今天：',
              'audio_cap': '已提取音频 (MP3)|下载工具：',
              'cmds': ['启动机器人',
                       '主菜单',
                       '查看我的状态',
                       '广告费率',
                       '付款方式',
                       '邀请好友赢奖品',
                       '帮助与支持',
                       '帮助中心 (FAQ)',
                       '升级 Pro 💎']}}}


def extend(table, section, key=None):
    """Add the extra languages to a {lang: ...} table. Missing keys fall back to English."""
    base = table.get("en")
    for code in LANGS:
        part = DATA[code].get(section)
        if key is not None and isinstance(part, dict):
            part = part.get(key)
        if isinstance(base, dict):
            merged = dict(base)
            if isinstance(part, dict):
                merged.update(part)
            table[code] = merged
        else:
            table[code] = part if part else base


def x(lang, key, default):
    """A runtime string for the extra languages; am / en / ar keep the original text."""
    return DATA[lang]["x"][key] if lang in DATA else default
