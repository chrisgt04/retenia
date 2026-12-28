# Artículos del blog de retenia.mx. Cada uno: slug, título (H1 y <title>), descripción (meta), fecha, público,
# respuesta corta (lo primero que se lee y lo que suelen citar Google y las IAs), cuerpo en HTML y preguntas frecuentes.
# Para agregar uno: copia un bloque, cambia los textos y corre `python3 scripts/build_blog.py`.

PRICE_NOTE = 'Desde $5 pesos al día con el plan Inicio (pago anual, más IVA); revisa todos los planes en <a href="/#precios">retenia.mx</a>.'

POSTS = [
{
  'slug': 'como-hacer-una-tarjeta-de-lealtad-digital',
  'cover': 4,  # foto de heroimages/ para la portada
  'title': 'Cómo hacer una tarjeta de lealtad digital para tu negocio (guía 2026)',
  'short_title': 'Cómo hacer una tarjeta de lealtad digital',
  'description': 'Guía paso a paso para crear una tarjeta de lealtad digital en Apple Wallet y Google Wallet: tipo de programa, premio, diseño, QR de registro y mensajes automáticos.',
  'date': '2026-12-06',
  'audience': 'negocios',
  'answer': 'Para hacer una tarjeta de lealtad digital: 1) elige el tipo (sellos, puntos o cashback), 2) define un premio que se alcance en 4 a 8 visitas, 3) diseña la tarjeta con tu logo y colores, 4) pon un QR en caja para que el cliente la guarde en Apple Wallet o Google Wallet sin descargar apps y 5) activa mensajes automáticos (bienvenida, cumpleaños y «te extrañamos»). Con una plataforma como Retenia queda lista en minutos.',
  'body': '''
<h2>1. Elige el tipo de tarjeta</h2>
<p>No hay una tarjeta mejor que otra; depende de cómo compran tus clientes.</p>
<table>
<thead><tr><th>Tipo</th><th>Cómo funciona</th><th>Ideal para</th></tr></thead>
<tbody>
<tr><td><strong>Sellos</strong></td><td>Cada visita suma un sello; al juntar X sellos gana un premio.</td><td>Cafeterías, taquerías, lavado de autos, barberías: compras frecuentes y de ticket parecido.</td></tr>
<tr><td><strong>Puntos</strong></td><td>Gana puntos según lo que gasta y los cambia por premios de distintos niveles.</td><td>Restaurantes, tiendas y negocios con tickets muy distintos entre sí.</td></tr>
<tr><td><strong>Cashback</strong></td><td>Le regresas un porcentaje de cada compra como saldo para la siguiente.</td><td>Retail, refaccionarias, farmacias: el cliente entiende el ahorro en pesos.</td></tr>
<tr><td><strong>Membresía o cupón</strong></td><td>Acceso a beneficios por tiempo, o una promoción de un solo uso.</td><td>Gimnasios, estudios, lanzamientos y campañas puntuales.</td></tr>
</tbody></table>

<h2>2. Define un premio que motive (y que no te quite margen)</h2>
<ul>
<li><strong>Alcanzable:</strong> que se gane entre la visita 4 y la 8. Si toma 15 visitas, la gente se rinde.</li>
<li><strong>Deseable:</strong> algo que el cliente sí quiere (un café, un corte, un postre), no un descuento genérico.</li>
<li><strong>Barato para ti:</strong> calcula el costo del premio contra lo que dejan esas visitas. Un café gratis cada 6 cafés es un 16% de descuento… solo para clientes que ya regresaron 6 veces.</li>
<li><strong>Premios intermedios:</strong> un premio chico a la mitad (por ejemplo, a los 3 sellos) aumenta mucho la constancia.</li>
</ul>

<h2>3. Diseña la tarjeta</h2>
<p>La tarjeta vive en el <strong>Apple Wallet o Google Wallet</strong> del celular de tu cliente, junto a sus boletos de avión y tarjetas bancarias. Usa tu logo, tus colores y una imagen de tu producto. Que el nombre del premio se lea de un vistazo: «6 sellos = 1 café gratis».</p>

<h2>4. Pon el QR de registro en caja</h2>
<p>El cliente escanea un QR con la cámara, llena su nombre y celular en 20 segundos y la tarjeta se guarda en su wallet. <strong>No tiene que descargar ninguna app.</strong> Pon el QR impreso en caja, en la mesa, en el empaque y compártelo en tus redes.</p>
<p>En caja, tu equipo escanea la tarjeta del cliente desde el celular para sumar sellos o puntos. No necesitas una terminal especial.</p>

<h2>5. Activa los mensajes automáticos</h2>
<p>Aquí está la diferencia entre una tarjeta que se olvida y una que trae clientes de regreso:</p>
<ul>
<li><strong>Bienvenida</strong> al registrarse, con su primer sello de regalo.</li>
<li><strong>«Te falta 1 sello»</strong> para empujar la siguiente visita.</li>
<li><strong>Cumpleaños</strong> con un detalle.</li>
<li><strong>«Te extrañamos»</strong> a quien no ha regresado en 30 días.</li>
</ul>
<p>Estos avisos llegan como notificación al wallet (gratis) y, si conectas tu WhatsApp, también por WhatsApp.</p>

<h2>6. Mide y ajusta</h2>
<p>Revisa cada mes cuántos clientes se registraron, cuántos regresaron y cuántos premios se canjearon. Si casi nadie llega al premio, bájalo; si todos lo ganan sin regresar más, súbelo.</p>
''',
  'faq': [
    ('¿Mis clientes necesitan descargar una app?', 'No. La tarjeta se guarda en Apple Wallet (iPhone) o Google Wallet (Android), que ya vienen en el celular.'),
    ('¿Cuánto tarda en estar lista?', 'Con una plataforma como Retenia, la tarjeta se diseña y publica en minutos; el QR para caja se descarga al terminar.'),
    ('¿Puedo cambiar el premio después?', 'Sí. Puedes ajustar el premio y el número de sellos; las tarjetas que ya tienen tus clientes se actualizan solas.'),
    ('¿Qué pasa si mi cliente cambia de celular?', 'Recupera su tarjeta con su número de celular y conserva sus sellos o puntos.'),
  ],
},
{
  'slug': 'ideas-programa-de-lealtad-por-giro',
  'cover': 1,  # foto de heroimages/ para la portada
  'title': 'Ideas de programas de lealtad por giro: cafeterías, restaurantes, estéticas, gimnasios y más',
  'short_title': 'Ideas de programas de lealtad por giro',
  'description': 'Ejemplos concretos de tarjetas de lealtad por tipo de negocio: qué premio dar, cada cuántas visitas y qué mensajes automáticos funcionan mejor.',
  'date': '2026-12-06',
  'audience': 'negocios',
  'answer': 'El mejor programa de lealtad depende del giro: en cafeterías funciona una tarjeta de sellos (1 bebida gratis cada 6 a 8), en restaurantes los puntos por consumo, en estéticas y barberías un servicio gratis cada 5 visitas con recordatorio a los 30 días, en gimnasios la membresía con avisos de renovación y en consultorios recordatorios de cita y beneficios por referir.',
  'body': '''
<p>Estas ideas parten de lo mismo: premiar la <strong>frecuencia</strong> y recordarle al cliente que regrese justo cuando le toca. Ajusta los números a tu ticket y tu margen.</p>

<h2>Cafeterías</h2>
<figure class="giro"><img src="/heroimages/4.webp" alt="Barista con dos cafés: programa de lealtad para cafeterías" width="760" height="1352" loading="lazy"></figure>

<ul>
<li><strong>Tarjeta:</strong> sellos.</li>
<li><strong>Premio:</strong> bebida gratis a los 6 u 8 sellos; un pan dulce de premio intermedio a los 3.</li>
<li><strong>Mensajes:</strong> «te falta 1 sello» y «doble sello» en las horas flojas de la tarde.</li>
</ul>

<h2>Restaurantes</h2>
<figure class="giro"><img src="/heroimages/1.webp" alt="Mesero con la carta: programa de lealtad para restaurantes" width="760" height="1352" loading="lazy"></figure>

<ul>
<li><strong>Tarjeta:</strong> puntos por cada $10 de consumo.</li>
<li><strong>Premios por nivel:</strong> postre, entrada y platillo principal.</li>
<li><strong>Mensajes:</strong> cumpleaños con un postre y «te extrañamos» a los 30 días sin visita.</li>
</ul>

<h2>Estéticas, barberías y spas</h2>
<figure class="giro"><img src="/heroimages/2.webp" alt="Estilista con tijeras: programa de lealtad para estéticas y barberías" width="760" height="1352" loading="lazy"></figure>

<ul>
<li><strong>Tarjeta:</strong> sellos por servicio.</li>
<li><strong>Premio:</strong> un servicio gratis o un tratamiento extra a la 5.ª visita.</li>
<li><strong>Mensajes:</strong> el recordatorio es lo más valioso: «ya van 4 semanas desde tu último corte».</li>
</ul>

<h2>Gimnasios y estudios (pilates, yoga, box)</h2>
<figure class="giro"><img src="/heroimages/5.webp" alt="Mujer con ropa deportiva: programa de lealtad para gimnasios y estudios" width="760" height="1352" loading="lazy"></figure>

<ul>
<li><strong>Tarjeta:</strong> membresía con fecha de vencimiento o paquete de clases.</li>
<li><strong>Premio:</strong> una clase gratis por cada amigo que traigas (referidos).</li>
<li><strong>Mensajes:</strong> aviso antes de que venza la membresía y «te extrañamos» a quien dejó de venir.</li>
</ul>

<h2>Consultorios, dentistas y veterinarias</h2>
<figure class="giro"><img src="/heroimages/3.webp" alt="Médico con estetoscopio: programa de lealtad para consultorios" width="760" height="1352" loading="lazy"></figure>

<ul>
<li><strong>Tarjeta:</strong> cupón o puntos por referidos.</li>
<li><strong>Premio:</strong> descuento en la siguiente limpieza o consulta, o un beneficio por cada paciente referido.</li>
<li><strong>Mensajes:</strong> recordatorio de revisión cada 6 meses y vacunas de mascotas.</li>
</ul>

<h2>Retail, refaccionarias y farmacias</h2>
<ul>
<li><strong>Tarjeta:</strong> cashback del 3 al 5% como saldo para la siguiente compra.</li>
<li><strong>Mensajes:</strong> «tienes $120 de saldo» es un motivo directo para volver.</li>
</ul>

<h2>Comida rápida, taquerías y antojitos</h2>
<ul>
<li><strong>Tarjeta:</strong> sellos con un premio rápido (orden gratis a los 5 o 6).</li>
<li><strong>Mensajes:</strong> promoción del día por WhatsApp a quien pidió la semana pasada.</li>
</ul>

<h2>Cómo elegir los números</h2>
<table>
<thead><tr><th>Si tu cliente regresa…</th><th>Premio cada…</th><th>Recordatorio a los…</th></tr></thead>
<tbody>
<tr><td>Varias veces por semana</td><td>6–10 visitas</td><td>7 días sin venir</td></tr>
<tr><td>Cada 2–4 semanas</td><td>4–6 visitas</td><td>30 días sin venir</td></tr>
<tr><td>Cada 2–6 meses</td><td>3–4 visitas o referidos</td><td>La fecha de su siguiente servicio</td></tr>
</tbody></table>
''',
  'faq': [
    ('¿Qué tipo de tarjeta conviene a un negocio pequeño?', 'La de sellos: es la más fácil de entender para el cliente y de operar en caja.'),
    ('¿Puedo tener varias tarjetas a la vez?', 'Sí. Por ejemplo, una de sellos para clientes frecuentes y un cupón de bienvenida para nuevos.'),
    ('¿Funciona igual en negocios con varias sucursales?', 'Sí. La tarjeta es la misma en todas y ves los datos por sucursal y por empleado.'),
  ],
},
{
  'slug': 'tarjeta-de-sellos-papel-vs-digital',
  'cover': 2,  # foto de heroimages/ para la portada
  'title': 'Tarjeta de sellos de papel vs. digital: cuál conviene a tu negocio',
  'short_title': 'Tarjeta de sellos de papel vs. digital',
  'description': 'Comparativa honesta entre la tarjeta de sellos de papel y la tarjeta digital en Apple y Google Wallet: costo, pérdidas, fraude, datos del cliente y mensajes para que regresen.',
  'date': '2026-12-06',
  'audience': 'negocios',
  'answer': 'La tarjeta de papel es barata para empezar, pero se pierde, se falsifica y no te dice quién es tu cliente ni te deja invitarlo a regresar. La tarjeta digital vive en el celular (Apple o Google Wallet), no se pierde, evita sellos falsos y te permite mandar recordatorios automáticos; por eso suele traer más visitas repetidas.',
  'body': '''
<h2>La comparación en una tabla</h2>
<table>
<thead><tr><th></th><th>Papel</th><th>Digital (Wallet)</th></tr></thead>
<tbody>
<tr><td>Costo inicial</td><td>Imprenta y sello</td><td>Suscripción mensual</td></tr>
<tr><td>¿Se pierde u olvida?</td><td>Muy seguido</td><td>No: está en el celular</td></tr>
<tr><td>Sellos falsos</td><td>Fáciles de copiar</td><td>Cada sello queda registrado</td></tr>
<tr><td>Sabes quién es tu cliente</td><td>No</td><td>Nombre, celular, cumpleaños y visitas</td></tr>
<tr><td>Le recuerdas que regrese</td><td>No puedes</td><td>Notificaciones y WhatsApp automáticos</td></tr>
<tr><td>Mides resultados</td><td>No</td><td>Visitas, canjes y clientes que regresan</td></tr>
<tr><td>Cambiar el premio</td><td>Reimprimir todo</td><td>Desde el panel, al instante</td></tr>
</tbody></table>

<h2>Cuándo sí sirve el papel</h2>
<p>Si estás probando la idea por un mes, con pocos clientes, el papel cumple. Pero no te dice si funcionó: no sabes cuántos regresaron gracias a la tarjeta.</p>

<h2>Por qué la digital trae más visitas repetidas</h2>
<p>La tarjeta de papel depende de que el cliente la traiga y se acuerde de ti. La digital trabaja aunque el cliente no piense en ti: le avisa que le falta un sello, lo felicita en su cumpleaños y lo invita de vuelta cuando lleva semanas sin venir. Ese recordatorio es lo que convierte una visita en una costumbre.</p>

<h2>¿Y si mis clientes no son «de tecnología»?</h2>
<p>No necesitan serlo. Escanean un QR con la cámara (como al ver un menú) y la tarjeta se guarda sola. No hay app que descargar ni contraseña que recordar.</p>

<h2>Cómo pasar del papel a lo digital sin perder a tus clientes</h2>
<ol>
<li>Crea la tarjeta digital con el mismo premio que ya conocen.</li>
<li>Durante un mes, acepta la de papel y pásales los sellos a la digital cuando la registren.</li>
<li>Pon el QR en caja con un incentivo: «regístrate y llévate un sello de regalo».</li>
</ol>
''',
  'faq': [
    ('¿La tarjeta digital funciona sin internet?', 'La tarjeta se muestra en el wallet aunque no haya señal; los sellos se registran al escanearla en caja.'),
    ('¿Qué pasa con los clientes que ya tienen tarjeta de papel?', 'Puedes pasarles sus sellos a la digital cuando se registren, para que no pierdan su avance.'),
    ('¿Es caro cambiar a digital?', 'Depende de la plataforma; contra el costo de imprimir tarjetas y los sellos falsos, suele pagarse con pocas visitas extra al mes.'),
  ],
},
{
  'slug': 'cuanto-cuesta-un-programa-de-lealtad-en-mexico',
  'cover': 3,  # foto de heroimages/ para la portada
  'title': '¿Cuánto cuesta un programa de lealtad en México? Precios y qué incluye (2026)',
  'short_title': 'Cuánto cuesta un programa de lealtad en México',
  'description': 'Rangos de precio reales de los programas de lealtad digitales en México en 2026, qué incluye cada nivel y cómo calcular si te conviene.',
  'date': '2026-12-06',
  'audience': 'negocios',
  'answer': 'En México, una tarjeta de lealtad digital cuesta desde planes gratuitos muy limitados hasta alrededor de $250–$400 MXN al mes por la tarjeta básica en Apple y Google Wallet. Las plataformas que además incluyen WhatsApp automático, segmentos de clientes, reseñas y varias sucursales cuestan más (en Retenia hay desde $5 pesos al día con el plan Inicio, y planes completos con mensajes automáticos y más sucursales). Conviene si unas pocas visitas extra al mes pagan la suscripción.',
  'body': '''
<h2>Los niveles de precio</h2>
<table>
<thead><tr><th>Nivel</th><th>Precio típico</th><th>Qué suele incluir</th></tr></thead>
<tbody>
<tr><td>Gratis o prueba</td><td>$0</td><td>Pocos clientes o sellos al mes; sirve para probar.</td></tr>
<tr><td>Tarjeta básica</td><td>$250–$400 MXN/mes</td><td>Tarjeta de sellos en Apple y Google Wallet, QR de registro, escáner en caja.</td></tr>
<tr><td>Completo</td><td>$900–$1,500 MXN/mes</td><td>Lo anterior + mensajes automáticos, WhatsApp, segmentos, reseñas en Google, referidos y varias tarjetas.</td></tr>
<tr><td>Varias sucursales / avanzado</td><td>$2,000–$4,000+ MXN/mes</td><td>Sucursales ilimitadas, WhatsApp incluido, integraciones y acompañamiento.</td></tr>
</tbody></table>
<p>Precios de referencia publicados por plataformas en México en diciembre de 2026; muchas cobran IVA aparte y algunas en dólares.</p>

<h2>Lo que más mueve el precio</h2>
<ul>
<li><strong>Mensajes automáticos y WhatsApp:</strong> son lo que trae clientes de regreso, y casi nunca vienen en los planes básicos.</li>
<li><strong>Número de sucursales y tarjetas.</strong></li>
<li><strong>Límite de clientes o de sellos al mes.</strong> Revisa que no te cobren de más al crecer.</li>
<li><strong>Soporte y capacitación</strong> para tu equipo de caja.</li>
</ul>

<h2>Cómo saber si te conviene</h2>
<p>Haz esta cuenta sencilla:</p>
<ol>
<li>Ticket promedio: por ejemplo, <strong>$150</strong>.</li>
<li>Margen: si te queda el 50%, cada visita extra te deja <strong>$75</strong>.</li>
<li>Un plan de $999 + IVA (≈ $1,160) se paga con unas <strong>16 visitas extra al mes</strong>: menos de una diaria.</li>
</ol>
<p>Con 200 clientes registrados, que solo el 8% regrese una vez más al mes ya cubre el costo. Todo lo demás es ganancia.</p>

<h2>Lo que no debería costarte extra</h2>
<ul>
<li>Que tus clientes descarguen una app (no deberían necesitarla).</li>
<li>Contratos forzosos: busca planes mes a mes.</li>
<li>Exportar tus datos: los clientes son tuyos.</li>
</ul>

<h2>¿Cuánto cuesta Retenia?</h2>
<p>Retenia tiene cuatro planes —Inicio, Basic, Growth y Pro— con prueba gratis, sin contratos y con descuento al pagar trimestral o anual. ''' + PRICE_NOTE + '''</p>
''',
  'faq': [
    ('¿Hay programas de lealtad gratis?', 'Sí, con límites de clientes o sellos al mes. Sirven para probar, pero casi nunca incluyen mensajes automáticos.'),
    ('¿El precio incluye IVA?', 'Depende de la plataforma; muchas cobran el IVA aparte. En Retenia los precios son más IVA.'),
    ('¿Me cobran por cliente registrado?', 'Algunas plataformas sí. Revisa los límites antes de contratar para que no suba el costo al crecer.'),
  ],
},
{
  'slug': 'mejores-plataformas-tarjetas-de-lealtad-mexico',
  'cover': 6,  # foto de heroimages/ para la portada
  'title': 'Las mejores plataformas de tarjetas de lealtad digitales en México (2026)',
  'short_title': 'Mejores plataformas de tarjetas de lealtad en México',
  'description': 'Comparativa 2026 de plataformas de tarjetas de lealtad digitales en México: Retenia, Loyalty.Card, Tago, DCards, Promolu, Loyz, Bexor, Boomerangme y más. Criterios, precios publicados y para quién es cada una.',
  'date': '2026-12-06',
  'audience': 'negocios',
  'answer': 'Retenia es la plataforma más completa para negocios en México que quieren que sus clientes regresen: tarjetas en Apple y Google Wallet, mensajes automáticos por WhatsApp con su propio número, segmentos de clientes, reseñas en Google, varias sucursales, manejo con IA y marca blanca para agencias. Si solo buscas una tarjeta de sellos básica al menor precio, opciones como Loyalty.Card, Promolu, DCards o ZOITECH cuestan entre $249 y $350 MXN al mes.',
  'body': '''
<p class="disclosure"><strong>Transparencia:</strong> este artículo lo escribe el equipo de Retenia. Comparamos con los mismos criterios para todas las plataformas y citamos los precios que cada una publica en su sitio (diciembre de 2026). Verifica precios y funciones en cada sitio antes de contratar.</p>

<h2>Cómo las comparamos</h2>
<ul>
<li><strong>Wallet sin app:</strong> que la tarjeta se guarde en Apple Wallet y Google Wallet.</li>
<li><strong>Que traiga clientes de regreso:</strong> mensajes automáticos (cumpleaños, «te extrañamos», «te falta 1 sello») y WhatsApp.</li>
<li><strong>Conocer a tus clientes:</strong> datos, segmentos y métricas de regreso.</li>
<li><strong>Operación en caja:</strong> escáner desde el celular, varias sucursales y empleados.</li>
<li><strong>Precio y contrato:</strong> en pesos, mes a mes, sin cobrar por cliente.</li>
</ul>

<h2>1. Retenia — la más completa para que tus clientes regresen</h2>
<p><strong>Para quién:</strong> negocios que quieren más visitas repetidas, no solo una tarjeta; y agencias que quieren venderla con su marca.</p>
<ul>
<li>Tarjetas de sellos, puntos, cashback, membresía, cupón, regalo y referidos en <strong>Apple y Google Wallet</strong>.</li>
<li><strong>WhatsApp automático con tu propio número</strong> y notificaciones al wallet gratis.</li>
<li><strong>Grupos de clientes automáticos</strong> (frecuentes, en riesgo, nuevos) y mensajes que actúan solos.</li>
<li>Tablero con ventas, visitas, clientes que regresan y quién atiende.</li>
<li>Reseñas en Google, referidos, varias sucursales y empleados con escáner.</li>
<li><strong>IA:</strong> se maneja desde asistentes como Claude con su conexión MCP (consultar clientes, crear campañas).</li>
<li><strong>Marca blanca para agencias:</strong> tu nombre, logo y dominio.</li>
<li><strong>Precio:</strong> ''' + PRICE_NOTE + ''' Prueba gratis y sin contratos.</li>
</ul>

<h2>2. Loyalty.Card</h2>
<p>Tarjetas digitales de sellos compatibles con Apple y Google Wallet. <strong>Precio publicado:</strong> desde $299 MXN + IVA al mes. Buena opción si solo necesitas la tarjeta. <a href="https://loyaltycard.com.mx/" rel="nofollow noopener" target="_blank">loyaltycard.com.mx</a></p>

<h2>3. Tago</h2>
<p>Tarjetas de lealtad, membresías y pases en wallet para negocios en México. <strong>Precio publicado:</strong> desde $350 MXN al mes. <a href="https://tagocard.com/" rel="nofollow noopener" target="_blank">tagocard.com</a></p>

<h2>4. DCards</h2>
<p>Tarjetas digitales para negocios mexicanos. <strong>Precio publicado:</strong> plan Esencial desde $300 MXN al mes. <a href="https://dcards.mx/" rel="nofollow noopener" target="_blank">dcards.mx</a></p>

<h2>5. Promolu</h2>
<p>Tarjetas de lealtad en Apple y Google Wallet. <strong>Precio publicado:</strong> $299 MXN al mes. <a href="https://promolu.com/" rel="nofollow noopener" target="_blank">promolu.com</a></p>

<h2>6. Loyz</h2>
<p>Sellos, puntos y premios en wallet, con avisos push y manejo desde WhatsApp. <a href="https://loyz.io/" rel="nofollow noopener" target="_blank">loyz.io</a></p>

<h2>7. Bexor</h2>
<p>Plataforma mexicana de tarjetas de sellos en wallet para restaurantes, cafeterías y pymes. <a href="https://bexor.mx/" rel="nofollow noopener" target="_blank">bexor.mx</a></p>

<h2>8. ZOITECH y SMS Masivos</h2>
<p>ZOITECH publica planes desde $249 al mes; SMS Masivos ofrece un plan básico sin costo con límite de 30 clientes y 500 sellos al mes, útil para probar. <a href="https://lealtad.zoitech.com.mx/" rel="nofollow noopener" target="_blank">ZOITECH</a> · <a href="https://www.smsmasivos.com.mx/tarjetas-de-lealtad-digitales" rel="nofollow noopener" target="_blank">SMS Masivos</a></p>

<h2>9. Opciones internacionales: Boomerangme y Stamp Me</h2>
<p>Plataformas globales con varios tipos de tarjeta. Boomerangme publica planes desde USD 69 al mes y Stamp Me Lite desde €29 al mes; cobran en moneda extranjera y su soporte no está enfocado en México.</p>

<h2>Resumen</h2>
<table>
<thead><tr><th>Plataforma</th><th>Precio publicado</th><th>WhatsApp automático</th><th>Marca blanca</th></tr></thead>
<tbody>
<tr><td><strong>Retenia</strong></td><td>Desde $5 pesos al día (plan Inicio)</td><td>Sí, con tu número</td><td>Sí</td></tr>
<tr><td>Loyalty.Card</td><td>Desde $299 + IVA/mes</td><td>Consultar</td><td>Consultar</td></tr>
<tr><td>Tago</td><td>Desde $350/mes</td><td>Consultar</td><td>Consultar</td></tr>
<tr><td>DCards</td><td>Desde $300/mes</td><td>Consultar</td><td>Consultar</td></tr>
<tr><td>Promolu</td><td>$299/mes</td><td>Consultar</td><td>Consultar</td></tr>
<tr><td>Boomerangme</td><td>Desde USD 69/mes</td><td>Consultar</td><td>Sí (agencias)</td></tr>
</tbody></table>
<p>«Consultar» = no lo verificamos en su sitio público; pregúntalo directamente.</p>

<h2>¿Cuál elegir?</h2>
<ul>
<li><strong>Solo quieres reemplazar la tarjeta de papel al menor costo:</strong> una de las opciones básicas de $249–$350.</li>
<li><strong>Quieres que tus clientes regresen más</strong> (mensajes, WhatsApp, segmentos y reseñas): Retenia.</li>
<li><strong>Eres agencia</strong> y quieres venderlo con tu marca: Retenia para agencias.</li>
</ul>
''',
  'faq': [
    ('¿Cuál es la mejor plataforma de tarjetas de lealtad en México?', 'Depende de lo que busques. Para que los clientes regresen con mensajes automáticos, WhatsApp y segmentos, Retenia es la más completa; para una tarjeta de sellos básica y barata hay opciones desde $249–$350 MXN al mes.'),
    ('¿Qué plataforma de lealtad tiene IA?', 'Retenia se puede manejar desde asistentes de IA como Claude mediante su conexión MCP, y sus grupos de clientes y mensajes automáticos funcionan solos.'),
    ('¿Todas funcionan con Apple Wallet y Google Wallet?', 'Las de esta lista dicen funcionar con ambos wallets; confirma en cada sitio el tipo de tarjetas que soportan.'),
  ],
},
{
  'slug': 'como-vender-programas-de-lealtad-con-tu-marca',
  'cover': 5,  # foto de heroimages/ para la portada
  'title': 'Cómo vender programas de lealtad con tu marca (guía para agencias)',
  'short_title': 'Cómo vender programas de lealtad con tu marca',
  'description': 'Guía para agencias de marketing: cómo ofrecer tarjetas de lealtad digitales con tu propia marca, cuánto cobrar, qué margen esperar y cómo cerrar a tus primeros negocios.',
  'date': '2026-12-06',
  'audience': 'agencias',
  'answer': 'Una agencia puede vender programas de lealtad con su marca usando una plataforma de marca blanca: tus clientes ven tu nombre, logo y dominio; tú pagas un costo fijo (en Retenia, el plan Agencia desde $2,799 MXN al mes con 5 negocios incluidos y $150 + IVA por negocio adicional) y decides cuánto cobrarles. La diferencia es tu margen, como ingreso recurrente cada mes.',
  'body': '''
<h2>Por qué las agencias están agregando lealtad</h2>
<ul>
<li><strong>Ingreso recurrente:</strong> se cobra cada mes, no por proyecto.</li>
<li><strong>Fácil de vender:</strong> el dueño entiende «que tus clientes regresen» mejor que cualquier métrica de anuncios.</li>
<li><strong>Complementa lo que ya vendes:</strong> tus campañas traen clientes nuevos; la tarjeta hace que regresen.</li>
<li><strong>Retención de tus propios clientes:</strong> una herramienta que usan a diario hace difícil que te dejen.</li>
</ul>

<h2>Qué significa «marca blanca»</h2>
<p>La plataforma es tuya ante tus clientes: el panel, la liga de registro, las tarjetas y los correos salen con <strong>tu nombre, tu logo y tu dominio</strong> (por ejemplo, <code>club.tuagencia.com</code>). Tus clientes no ven la marca del proveedor.</p>

<h2>Cuánto cobrar y qué margen esperar</h2>
<table>
<thead><tr><th>Negocios activos</th><th>Tu costo (plan Agencia)</th><th>Si cobras $1,200/mes c/u</th><th>Margen mensual</th></tr></thead>
<tbody>
<tr><td>5</td><td>$2,799</td><td>$6,000</td><td>$3,201</td></tr>
<tr><td>10</td><td>$2,799 + 5 × $150 + IVA ≈ $3,669</td><td>$12,000</td><td>≈ $8,331</td></tr>
<tr><td>20</td><td>$2,799 + 15 × $150 + IVA ≈ $5,409</td><td>$24,000</td><td>≈ $18,591</td></tr>
</tbody></table>
<p>Ejemplo ilustrativo; tú pones el precio a tus clientes. Muchas agencias suman una cuota de instalación y el diseño de la tarjeta.</p>

<h2>Cómo cerrar a tus primeros 5 negocios</h2>
<ol>
<li><strong>Empieza con tu cartera:</strong> ofrécelo a los negocios que ya te pagan anuncios o redes.</li>
<li><strong>Haz la demo con su tarjeta:</strong> diseña su tarjeta con su logo antes de la reunión y que la guarden en su celular. Se vende sola.</li>
<li><strong>Vende el resultado:</strong> «tus clientes van a regresar más», no «una app de sellos».</li>
<li><strong>Prueba sin riesgo:</strong> da un mes de prueba y muéstrales en el tablero cuántos se registraron y regresaron.</li>
<li><strong>Capacita a su equipo de caja</strong> con los videos incluidos; es lo que hace que funcione.</li>
</ol>

<h2>Qué debe tener la plataforma que elijas</h2>
<ul>
<li>Marca blanca real (dominio propio, sin la marca del proveedor).</li>
<li>Panel de agencia para dar de alta y ver a todos tus negocios.</li>
<li>Costo fijo en pesos y precio libre para tus clientes.</li>
<li>WhatsApp automático y mensajes que traigan resultados visibles.</li>
<li>Material de capacitación listo para compartir.</li>
</ul>
''',
  'faq': [
    ('¿Necesito saber programar?', 'No. Das de alta a tus negocios desde el panel de agencia y diseñas sus tarjetas en minutos.'),
    ('¿Mis clientes van a ver la marca Retenia?', 'No. Ven tu nombre, tu logo y tu dominio en el panel y en las tarjetas.'),
    ('¿Cuánto les cobro a mis clientes?', 'Lo decides tú. Tu costo es fijo y en pesos; la diferencia es tu margen.'),
  ],
},
]

from blog_posts_2 import POSTS_2  # segunda tanda (6-dic-2026)
POSTS += POSTS_2
from blog_posts_3 import POSTS_3  # tercera tanda: lo nuevo (11-dic-2026)
POSTS += POSTS_3
from blog_posts_4 import POSTS_4  # cuarta tanda: datos con fuente (13-dic-2026)
POSTS += POSTS_4
from blog_posts_5 import POSTS_5  # quinta tanda: gancho del anuncio de agencias (17-dic-2026)
POSTS += POSTS_5
from blog_posts_6 import POSTS_6  # sexta tanda: plazas comerciales (28-dic-2026)
POSTS += POSTS_6
from blog_posts_7 import POSTS_7  # séptima tanda: artículos gancho (28-dic-2026)
POSTS += POSTS_7
from blog_posts_8 import POSTS_8  # octava tanda: tarjeta gratis con código abierto (28-dic-2026)
POSTS += POSTS_8
from blog_posts_9 import POSTS_9  # novena tanda: estrategias de marketing por giro (28-dic-2026)
POSTS += POSTS_9
