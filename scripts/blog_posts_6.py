# Sexta tanda (28-dic-2026): artículos para administradores de plazas comerciales, que llevan a /plazas.
# Sin cifras inventadas: solo cómo funciona y lo que hace Retenia Plazas hoy (mapa 3D, rutas, ofertas medidas, tarjeta
# de la plaza en Wallet, WhatsApp y datos de uso).

PLAZAS = '<a href="/plazas">Retenia Plazas</a>'

POSTS_6 = [
{
  'slug': 'mapa-digital-para-plaza-comercial',
  'cover': None,
  'title': 'Mapa digital para plaza comercial: qué es, qué debe tener y cómo implementarlo',
  'short_title': 'Mapa digital para plaza comercial',
  'description': 'Qué es un mapa digital para una plaza comercial, qué funciones necesita (búsqueda, rutas por piso, ofertas, datos) y cómo tenerlo sin que tus visitantes descarguen una app.',
  'date': '2026-12-28',
  'audience': 'plazas',
  'answer': 'Un mapa digital de plaza comercial es un directorio interactivo que el visitante abre desde su celular (con un QR o una liga, sin descargar app) para buscar una tienda, ver en qué piso está y seguir una ruta hasta su puerta. Los mejores además muestran las ofertas de cada tienda y le dan a la administración datos de qué buscan y a dónde van sus visitantes.',
  'body': f'''
<p>El directorio impreso junto a la entrada fue durante años la única forma de orientarse en una plaza. Funciona para quien ya sabe a dónde va, pero no traza rutas, no sabe si una tienda cerró y no le dice nada a la administración sobre lo que pasa adentro. Un mapa digital resuelve las tres cosas desde el celular del visitante.</p>

<h2>Qué es un mapa digital para plaza comercial</h2>
<p>Es una página que muestra la plaza por pisos, con cada local en su lugar, y que el visitante abre escaneando un QR o tocando una liga. No es una app que haya que descargar: se abre en el navegador del celular en segundos, que es lo que hace que la gente de verdad lo use.</p>

<h2>Qué debe tener un buen mapa de plaza</h2>
<ul>
<li><b>Búsqueda por tienda y por lo que se necesita.</b> El visitante no siempre sabe el nombre: busca «zapatos», «café» u «óptica».</li>
<li><b>Pisos y vista 3D.</b> Cambiar de planta baja a planta alta y entender dónde está cada local sin perderse.</li>
<li><b>Rutas paso a paso.</b> Desde la entrada que elija, por escalera eléctrica o elevador, con referencias reales («continúa pasando la farmacia»).</li>
<li><b>Ficha de cada tienda.</b> Horario, si está abierta, en qué piso y local está y cómo llegar.</li>
<li><b>Ofertas de los locatarios.</b> Que cada tienda publique su promoción y aparezca en el mapa.</li>
<li><b>Datos para la administración.</b> Cuántas veces se abrió el mapa, qué tiendas se buscan más, cuántas rutas se iniciaron y qué ofertas se vieron.</li>
<li><b>Ligero en celulares de gama baja.</b> Si tarda en cargar con datos móviles, el visitante se rinde.</li>
</ul>

<h2>Mapa digital vs. directorio impreso</h2>
<table>
<tr><th>Necesidad</th><th>Directorio impreso</th><th>Mapa digital</th></tr>
<tr><td>Encontrar una tienda</td><td>Buscar en una lista fija</td><td>Búsqueda por nombre o por lo que necesita</td></tr>
<tr><td>Llegar</td><td>El visitante adivina el camino</td><td>Ruta paso a paso por escalera o elevador</td></tr>
<tr><td>Cambios de locatarios</td><td>Reimprimir</td><td>Se actualiza al momento</td></tr>
<tr><td>Promociones</td><td>Carteles en vitrinas</td><td>Ofertas en el mapa, medidas</td></tr>
<tr><td>Información para la plaza</td><td>Ninguna</td><td>Visitas, búsquedas, rutas y ofertas vistas</td></tr>
</table>

<h2>Cómo se implementa</h2>
<ol>
<li><b>Los planos.</b> Un PDF o imagen por piso es suficiente para dibujar la plaza.</li>
<li><b>El directorio.</b> La lista de tiendas con su local y su piso.</li>
<li><b>El dibujo del mapa.</b> Pisos, locales, pasillos, escaleras y elevadores, con cada tienda en su lugar.</li>
<li><b>QR en los accesos y la liga en redes.</b> Para que el visitante lo abra al entrar o antes de llegar.</li>
</ol>
<p>Con {PLAZAS} el equipo de Retenia hace el dibujo a partir de tus planos y lo mantiene al día cuando cambia una tienda. El mapa se conecta con la tarjeta de lealtad de la plaza, así cada visitante que lo usa puede guardarla en su Apple Wallet o Google Wallet.</p>

<h2>Lo que gana la plaza</h2>
<p>Además de que el visitante encuentre lo que busca, un mapa digital convierte cada búsqueda y cada ruta en un dato. Ese dato sirve para acomodar promociones, decidir dónde poner un evento y platicar con los locatarios con números en la mano. Lee más en <a href="/blog/como-medir-el-trafico-de-una-plaza-comercial">cómo medir el tráfico de una plaza comercial</a>.</p>
''',
  'faq': [
    ('¿El visitante tiene que descargar una app?', 'No. El mapa se abre en el navegador del celular desde un QR o una liga, sin instalar nada.'),
    ('¿Qué necesito para tener el mapa de mi plaza?', 'Los planos de cada piso (PDF o imagen), la lista de tiendas con su local y tu logo. Con Retenia Plazas el equipo de Retenia dibuja el mapa.'),
    ('¿Se pueden mostrar las ofertas de las tiendas?', 'Sí. Cada tienda puede tener su oferta en el mapa y en su ficha, y la plaza ve cuántas personas la vieron y la tocaron.'),
    ('¿Funciona con varios pisos?', 'Sí. El mapa se ve por pisos y las rutas indican cuándo subir por escalera eléctrica o elevador.'),
  ],
},
{
  'slug': 'como-medir-el-trafico-de-una-plaza-comercial',
  'cover': None,
  'title': 'Cómo medir el tráfico de una plaza comercial (y saber qué pasa dentro)',
  'short_title': 'Cómo medir el tráfico de una plaza',
  'description': 'Formas de medir el tráfico de una plaza comercial: conteo en accesos, wifi, cámaras y datos del mapa digital y la tarjeta de lealtad. Qué mide cada una y qué decisiones permite.',
  'date': '2026-12-28',
  'audience': 'plazas',
  'answer': 'El tráfico de una plaza se mide en dos niveles: cuántas personas entran (conteo en accesos, cámaras o wifi) y qué hacen adentro (qué tiendas buscan, a dónde van, qué ofertas les interesan y si regresan). Lo segundo se obtiene con un mapa digital y una tarjeta de lealtad de la plaza, sin hardware adicional.',
  'body': f'''
<p>Saber cuántas personas entran a la plaza es útil, pero no responde las preguntas que importan para vender más: ¿qué tiendas atraen gente?, ¿qué promociones funcionan?, ¿los visitantes regresan? Para eso hay que medir lo que pasa dentro.</p>

<h2>Dos tipos de medición</h2>
<h3>1. Cuántos entran</h3>
<ul>
<li><b>Contadores en accesos.</b> Sensores en las puertas que cuentan entradas por hora y día. Dicen cuánta gente llega, no a dónde va.</li>
<li><b>Cámaras con conteo.</b> Más precisas, con costo de equipo, instalación y cuidado de la privacidad.</li>
<li><b>Wifi de la plaza.</b> Cuenta dispositivos que se conectan; depende de cuántos visitantes usan la red.</li>
</ul>
<h3>2. Qué hacen dentro</h3>
<ul>
<li><b>Búsquedas en el mapa digital.</b> Qué tiendas y qué productos busca la gente.</li>
<li><b>Rutas iniciadas.</b> A qué tiendas quieren llegar y desde qué entrada.</li>
<li><b>Ofertas vistas y tocadas.</b> Qué promoción de qué locatario despierta interés.</li>
<li><b>Tarjetas guardadas y visitas.</b> Cuántos visitantes guardan la tarjeta de la plaza y cuántos regresan.</li>
</ul>

<h2>Qué decisiones permite cada dato</h2>
<table>
<tr><th>Dato</th><th>Decisión</th></tr>
<tr><td>Tiendas más buscadas</td><td>Dónde poner un evento o una activación; qué giros faltan en la plaza</td></tr>
<tr><td>Rutas por entrada</td><td>Qué acceso recibe más gente y dónde poner señalización y QR</td></tr>
<tr><td>Ofertas vistas vs. tocadas</td><td>Qué promociones repetir y cuáles cambiar con cada locatario</td></tr>
<tr><td>Calor de visitas por local</td><td>Qué zonas necesitan impulso y cómo negociar con datos</td></tr>
<tr><td>Visitantes que regresan</td><td>Si las campañas por Wallet y WhatsApp están funcionando</td></tr>
</table>

<h2>Cómo empezar sin instalar hardware</h2>
<p>Los contadores y las cámaras requieren equipo en cada acceso. La medición de lo que pasa dentro se puede empezar solo con un QR en los accesos que abre el mapa de la plaza. Con {PLAZAS}, la administración ve en su panel las visitas al mapa, las tiendas más tocadas, las rutas iniciadas, los resultados de cada oferta y el calor de visitas por local, todo agregado y sin identificar a nadie.</p>
<p>Y como el mapa ofrece guardar la tarjeta de la plaza, cada visitante que la guarda se vuelve alguien a quien puedes invitar de regreso por Wallet y WhatsApp. Si tu plaza todavía usa un directorio impreso, revisa <a href="/blog/directorio-digital-vs-directorio-impreso">directorio digital vs. directorio impreso</a>.</p>
''',
  'faq': [
    ('¿Necesito instalar sensores para medir el tráfico?', 'Para contar entradas, sí (o cámaras o wifi). Para saber qué hacen los visitantes dentro basta un mapa digital que abren con un QR, sin instalar hardware.'),
    ('¿Se identifica a los visitantes?', 'No. El uso del mapa se muestra agregado. Solo quien guarda la tarjeta de la plaza deja su nombre y WhatsApp, para recibir sus puntos y ofertas.'),
    ('¿Mis locatarios pueden ver cómo van sus ofertas?', 'Sí. Cada oferta muestra cuántas personas la vieron y la tocaron.'),
  ],
},
{
  'slug': 'directorio-digital-vs-directorio-impreso',
  'cover': None,
  'title': 'Directorio digital vs. directorio impreso para plazas comerciales',
  'short_title': 'Directorio digital vs. impreso',
  'description': 'Comparamos el directorio impreso de una plaza con un directorio digital en el celular: actualización, rutas, promociones, costo y datos. Cuándo conviene cambiar.',
  'date': '2026-12-28',
  'audience': 'plazas',
  'answer': 'El directorio impreso sirve para orientarse en lo básico, pero se queda viejo cada vez que cambia un locatario y no da ningún dato. Un directorio digital en el celular busca tiendas, traza rutas por piso, muestra ofertas, se actualiza al momento y le dice a la plaza qué buscan sus visitantes.',
  'body': f'''
<p>Casi todas las plazas tienen un directorio impreso o un tótem en la entrada. El problema aparece con el tiempo: una tienda cambia de local, otra cierra, llega una nueva, y el directorio sigue igual hasta que alguien lo reimprime.</p>

<h2>La comparación</h2>
<table>
<tr><th></th><th>Directorio impreso</th><th>Directorio digital</th></tr>
<tr><td>Dónde se consulta</td><td>Solo frente al cartel</td><td>En el celular, en cualquier punto de la plaza</td></tr>
<tr><td>Actualización</td><td>Reimprimir</td><td>Al momento</td></tr>
<tr><td>Búsqueda</td><td>Lista alfabética o por categoría</td><td>Por nombre o por lo que se necesita</td></tr>
<tr><td>Rutas</td><td>«Usted está aquí»</td><td>Paso a paso por escalera o elevador</td></tr>
<tr><td>Promociones de locatarios</td><td>No</td><td>Sí, en el mapa y en la ficha de la tienda</td></tr>
<tr><td>Datos para la plaza</td><td>Ninguno</td><td>Búsquedas, rutas, ofertas vistas, visitas al mapa</td></tr>
<tr><td>Contacto con el visitante</td><td>Ninguno</td><td>Tarjeta de la plaza en Wallet y mensajes por WhatsApp</td></tr>
</table>

<h2>Cuándo conviene el digital</h2>
<ul>
<li>Cuando la plaza tiene más de un piso o pasillos donde la gente se pierde.</li>
<li>Cuando los locatarios cambian seguido.</li>
<li>Cuando quieres que las promociones de las tiendas se vean y medir si funcionan.</li>
<li>Cuando quieres tener forma de invitar de regreso a tus visitantes.</li>
</ul>

<h2>¿Hay que quitar el impreso?</h2>
<p>No necesariamente. Lo práctico es convertir el directorio físico en la puerta de entrada al digital: un QR grande en el cartel y en los accesos que abre el mapa en el celular. Así quien prefiere ver el cartel lo sigue teniendo y quien quiere llegar rápido a una tienda usa el mapa.</p>

<h2>Cómo pasar al digital</h2>
<p>Con {PLAZAS} mandas tus planos y tu lista de tiendas, el equipo de Retenia dibuja la plaza en 3D con cada tienda en su lugar y te entrega la liga y el QR. Cuando una tienda cambia, se actualiza el mapa. Para ver todo lo que debe tener, lee <a href="/blog/mapa-digital-para-plaza-comercial">mapa digital para plaza comercial</a>.</p>
''',
  'faq': [
    ('¿El directorio digital reemplaza al tótem o cartel?', 'Puede convivir: el cartel lleva un QR que abre el directorio digital en el celular.'),
    ('¿Quién actualiza el directorio digital?', 'Con Retenia Plazas, el equipo de Retenia actualiza el mapa cuando cambia una tienda.'),
    ('¿Cuánto cuesta un directorio digital?', 'Depende del tamaño de la plaza y del número de tiendas. Agenda una demo y te damos una propuesta.'),
  ],
},{
  'slug': 'programa-de-lealtad-para-plaza-comercial',
  'cover': None,
  'title': 'Programa de lealtad para plaza comercial: una sola tarjeta para todas las tiendas',
  'short_title': 'Programa de lealtad para plaza comercial',
  'description': 'Cómo funciona un programa de lealtad de plaza comercial: una tarjeta en el Wallet del visitante que sirve en todas las tiendas, con saldo por tienda, avisos y WhatsApp. Qué gana la plaza y qué ganan los locatarios.',
  'date': '2026-12-28',
  'audience': 'plazas',
  'answer': 'Un programa de lealtad de plaza es una sola tarjeta que el visitante guarda en Apple Wallet o Google Wallet y usa en todas las tiendas participantes. Cada tienda decide su recompensa (sellos, puntos o cashback) y la plaza puede escribirle a todos sus visitantes por Wallet y WhatsApp para traerlos de vuelta.',
  'body': f"""
<p>Las tarjetas de lealtad suelen ser de una sola tienda. En una plaza eso significa que el visitante tendría que cargar decenas de tarjetas, y que la administración nunca sabe quién viene ni cómo invitarlo otra vez. Una tarjeta de plaza junta todo en una.</p>

<h2>Cómo funciona</h2>
<ol>
<li>El visitante guarda la tarjeta de la plaza desde un QR o desde el mapa, sin descargar ninguna app.</li>
<li>En cada tienda participante, el empleado escanea la tarjeta desde su celular.</li>
<li>Cada tienda suma según sus reglas: sellos, puntos o cashback. El saldo de cada tienda se ve por separado.</li>
<li>La plaza y las tiendas mandan avisos a la tarjeta y mensajes por WhatsApp.</li>
</ol>

<h2>Qué gana la plaza</h2>
<ul>
<li><b>Contacto con sus visitantes.</b> Cada tarjeta guardada es alguien a quien puede invitar de regreso.</li>
<li><b>Campañas de toda la plaza.</b> Doble punto el fin de semana, área de comida, temporada de regreso a clases.</li>
<li><b>Datos.</b> Cuántos visitantes tienen la tarjeta, en qué tiendas compran y cuántos regresan.</li>
</ul>

<h2>Qué ganan los locatarios</h2>
<ul>
<li>Un programa de lealtad propio sin pagar uno por su cuenta.</li>
<li>Clientes que ya compran en otra tienda de la plaza y pueden descubrirlos.</li>
<li>Sus ofertas en el mapa de la plaza, con vistas y toques medidos.</li>
<li>Su información queda solo en su panel: cada tienda ve a sus propios clientes.</li>
</ul>

<h2>Cómo se arma</h2>
<p>Con {PLAZAS} la plaza tiene su propia tarjeta y su panel con todas las tiendas, y cada tienda tiene su escáner y sus reglas. La tarjeta se conecta con el <a href="/blog/mapa-digital-para-plaza-comercial">mapa digital de la plaza</a>, así quien busca una tienda puede guardar la tarjeta en el mismo paso.</p>
""",
  'faq': [
    ('¿El visitante tiene que descargar una app?', 'No. La tarjeta se guarda en Apple Wallet o Google Wallet desde un QR o una liga.'),
    ('¿Cada tienda puede tener su propia recompensa?', 'Sí. Cada tienda decide si da sellos, puntos o cashback, y el saldo de cada tienda se lleva por separado.'),
    ('¿La plaza ve los datos de los clientes de cada tienda?', 'Cada tienda ve a sus propios clientes en su panel. La plaza ve el resumen de toda la plaza y puede escribirle a los visitantes que guardaron su tarjeta.'),
  ],
},
{
  'slug': 'como-aumentar-las-visitas-a-una-plaza-comercial',
  'cover': None,
  'title': 'Cómo aumentar las visitas a una plaza comercial: 9 estrategias que se pueden medir',
  'short_title': 'Cómo aumentar las visitas a una plaza',
  'description': '9 estrategias para que más gente visite tu plaza comercial y regrese: tarjeta de la plaza, mensajes por WhatsApp, ofertas de locatarios, eventos, mapa digital y datos para decidir.',
  'date': '2026-12-28',
  'audience': 'plazas',
  'answer': 'Para aumentar las visitas a una plaza hay que atraer gente nueva y, sobre todo, hacer que regrese: una tarjeta de lealtad de la plaza para tener contacto con los visitantes, mensajes por Wallet y WhatsApp, ofertas de los locatarios visibles en el mapa, eventos en las fechas correctas y datos para saber qué funciona.',
  'body': f"""
<p>Atraer a alguien por primera vez es caro: publicidad, eventos, espectaculares. Lograr que regrese es mucho más barato, siempre que la plaza tenga forma de volver a invitarlo. Estas estrategias están pensadas para las dos cosas, y todas se pueden medir.</p>

<h2>Para que regresen</h2>
<ol>
<li><b>Tarjeta de lealtad de la plaza.</b> Una sola tarjeta en el Wallet que sirve en todas las tiendas. Es el contacto que hoy la plaza no tiene. Ver <a href="/blog/programa-de-lealtad-para-plaza-comercial">programa de lealtad para plaza comercial</a>.</li>
<li><b>Avisos en el Wallet.</b> Ofertas del fin de semana, eventos y recordatorios que llegan a la pantalla de bloqueo, sin costo por mensaje.</li>
<li><b>WhatsApp automático.</b> Bienvenida, cumpleaños y «te extrañamos» para quien dejó de venir.</li>
<li><b>Recompensas que obligan a volver.</b> Puntos dobles entre semana para llenar los días flojos, o un premio que se canjea en la siguiente visita.</li>
</ol>

<h2>Para que vengan y compren más</h2>
<ol start="5">
<li><b>Ofertas de los locatarios en el mapa.</b> Cada tienda publica su promoción y el visitante la ve al buscar.</li>
<li><b>Mapa digital con rutas.</b> Si encontrar una tienda es fácil, el visitante recorre más. Ver <a href="/blog/mapa-digital-para-plaza-comercial">mapa digital para plaza comercial</a>.</li>
<li><b>QR en accesos, estacionamiento y área de comida.</b> Los lugares donde la gente espera o llega.</li>
<li><b>Eventos con la tarjeta.</b> Acceso o beneficio para quien la tiene: así cada evento suma visitantes al Club de la plaza.</li>
</ol>

<h2>Para decidir con datos</h2>
<ol start="9">
<li><b>Medir lo que pasa dentro.</b> Tiendas más buscadas, rutas, ofertas vistas y visitantes que regresan. Ver <a href="/blog/como-medir-el-trafico-de-una-plaza-comercial">cómo medir el tráfico de una plaza comercial</a>.</li>
</ol>

<h2>Por dónde empezar</h2>
<p>Lo que más rápido se nota es tener la tarjeta de la plaza con un QR en los accesos y mandar el primer aviso de fin de semana. {PLAZAS} junta tarjeta, mapa, ofertas, mensajes y datos en una sola plataforma.</p>
""",
  'faq': [
    ('¿Qué es lo más efectivo para que los visitantes regresen?', 'Tener forma de contactarlos: una tarjeta de lealtad de la plaza en su Wallet y mensajes por WhatsApp. Sin contacto, cada visita depende de la publicidad.'),
    ('¿Los avisos en el Wallet tienen costo?', 'No tienen costo por mensaje. Los mensajes de WhatsApp los cobra Meta según su tarifa.'),
    ('¿Cómo sé qué estrategia funciona?', 'Midiendo visitas al mapa, ofertas vistas y tocadas, tarjetas guardadas y visitantes que regresan, antes y después de cada campaña.'),
  ],
},
{
  'slug': 'ideas-de-marketing-para-plazas-comerciales',
  'cover': None,
  'title': 'Ideas de marketing para plazas comerciales por temporada (calendario del año)',
  'short_title': 'Ideas de marketing para plazas comerciales',
  'description': 'Calendario de ideas de marketing para plazas comerciales en México mes por mes: Reyes, San Valentín, regreso a clases, Buen Fin, Navidad, y cómo convertir cada campaña en visitantes que regresan.',
  'date': '2026-12-28',
  'audience': 'plazas',
  'answer': 'Las mejores campañas de una plaza aprovechan las fechas en que la gente ya planea salir a comprar (Reyes, San Valentín, Día de las Madres, regreso a clases, Buen Fin, Navidad) y se conectan con la tarjeta de la plaza, para que cada campaña deje visitantes a quienes invitar de regreso.',
  'body': f"""
<p>Una campaña de temporada trae gente durante unos días. Si además deja a esos visitantes con la tarjeta de la plaza en su celular, la siguiente campaña ya tiene a quién avisarle sin pagar publicidad. Esa es la idea detrás de este calendario.</p>

<h2>Calendario de ideas</h2>
<table>
<tr><th>Mes</th><th>Fecha</th><th>Idea</th></tr>
<tr><td>Enero</td><td>Reyes y cuesta de enero</td><td>Rosca en el área de comida para quien guarda la tarjeta; puntos dobles entre semana</td></tr>
<tr><td>Febrero</td><td>San Valentín</td><td>Ruta de regalos en el mapa con las ofertas de las tiendas participantes</td></tr>
<tr><td>Marzo–abril</td><td>Semana Santa y vacaciones</td><td>Actividades para niños con acceso para tarjetahabientes</td></tr>
<tr><td>Mayo</td><td>Día de las Madres</td><td>Aviso en el Wallet con las ofertas del fin de semana</td></tr>
<tr><td>Junio</td><td>Día del Padre</td><td>Campaña con tiendas de deportes, tecnología y área de comida</td></tr>
<tr><td>Julio–agosto</td><td>Regreso a clases</td><td>Ruta escolar en el mapa: papelerías, zapaterías, uniformes</td></tr>
<tr><td>Septiembre</td><td>Fiestas patrias</td><td>Noche mexicana en el área de comida con beneficio con la tarjeta</td></tr>
<tr><td>Octubre</td><td>Halloween y Día de Muertos</td><td>Recorrido de dulces por tiendas, con sello en cada una</td></tr>
<tr><td>Noviembre</td><td>Buen Fin</td><td>Todas las ofertas de los locatarios en el mapa, medidas por vistas y toques</td></tr>
<tr><td>Diciembre</td><td>Navidad</td><td>Puntos extra por compras de regalos; aviso de horarios extendidos</td></tr>
</table>

<h2>Cómo hacer que cada campaña deje visitantes</h2>
<ul>
<li><b>QR en todo el material.</b> Carteles, pantallas y redes llevan a guardar la tarjeta o al mapa.</li>
<li><b>Beneficio para tarjetahabientes.</b> Aunque sea pequeño, es la razón para guardarla.</li>
<li><b>Aviso antes y después.</b> Un aviso al Wallet una semana antes y uno de agradecimiento con la siguiente fecha.</li>
<li><b>Medir.</b> Tarjetas guardadas y ofertas vistas en cada campaña para repetir lo que funciona.</li>
</ul>

<h2>Todo desde un panel</h2>
<p>Con {PLAZAS} programas los avisos al Wallet, publicas las ofertas de cada tienda en el mapa y ves los resultados de cada campaña. Para más tácticas, lee <a href="/blog/como-aumentar-las-visitas-a-una-plaza-comercial">cómo aumentar las visitas a una plaza comercial</a>.</p>
""",
  'faq': [
    ('¿Cuáles son las fechas más importantes para una plaza?', 'En México destacan Reyes, San Valentín, Día de las Madres, regreso a clases, Buen Fin y Navidad.'),
    ('¿Cómo convierto un evento en visitantes que regresan?', 'Pidiendo que guarden la tarjeta de la plaza para obtener un beneficio en el evento; después puedes avisarles de la siguiente fecha por Wallet o WhatsApp.'),
    ('¿Las tiendas pueden participar con sus propias ofertas?', 'Sí. Cada tienda publica su oferta en el mapa y se mide cuántos la vieron y la tocaron.'),
  ],
},
{
  'slug': 'como-ayudar-a-tus-locatarios-a-vender-mas',
  'cover': None,
  'title': 'Cómo ayudar a tus locatarios a vender más (y tener mejor relación con ellos)',
  'short_title': 'Cómo ayudar a tus locatarios a vender más',
  'description': 'Qué puede hacer la administración de una plaza para que sus locatarios vendan más: ofertas visibles y medidas, programa de lealtad compartido, datos de visitas y campañas de toda la plaza.',
  'date': '2026-12-28',
  'audience': 'plazas',
  'answer': 'La plaza ayuda a sus locatarios a vender más cuando les da visibilidad (sus ofertas en el mapa), clientes que regresan (una tarjeta de lealtad compartida), campañas de toda la plaza y datos para decidir. Además, la conversación de renovación es mejor cuando hay números en la mesa.',
  'body': f"""
<p>Cuando a un locatario le va bien, renueva su contrato y recomienda la plaza. Cuando le va mal, se va, y el local vacío afecta a todos. Por eso apoyar sus ventas es parte del negocio de la plaza, no un favor.</p>

<h2>Cinco formas concretas de ayudar</h2>
<ol>
<li><b>Hacer visibles sus ofertas.</b> Que cada promoción aparezca en el mapa de la plaza y en la ficha de la tienda, no solo en su vitrina.</li>
<li><b>Medir si su oferta funcionó.</b> Cuántos la vieron y cuántos la tocaron. Así el locatario repite lo que sirve y cambia lo que no.</li>
<li><b>Darle un programa de lealtad sin costo extra para él.</b> Con la tarjeta de la plaza, cada tienda tiene su recompensa y su escáner. Ver <a href="/blog/programa-de-lealtad-para-plaza-comercial">programa de lealtad para plaza comercial</a>.</li>
<li><b>Traerle gente con campañas de toda la plaza.</b> Un aviso al Wallet de todos los visitantes llega a más personas de las que una tienda sola podría alcanzar.</li>
<li><b>Compartirle datos.</b> Qué tan buscada es su tienda en el mapa y cuántas rutas terminan en su puerta.</li>
</ol>

<h2>Datos que cambian la conversación</h2>
<table>
<tr><th>Antes</th><th>Con datos</th></tr>
<tr><td>«Siento que la plaza está vacía»</td><td>Visitas al mapa por día y por entrada</td></tr>
<tr><td>«Mi promoción no sirvió»</td><td>Vistas y toques de la oferta, comparados con otras</td></tr>
<tr><td>«Nadie me encuentra»</td><td>Búsquedas y rutas hacia su tienda</td></tr>
</table>

<h2>Cómo empezar</h2>
<p>{PLAZAS} le da a cada locatario su panel con sus clientes y su escáner, y a la administración el resumen de toda la plaza. Lee también <a href="/blog/como-medir-el-trafico-de-una-plaza-comercial">cómo medir el tráfico de una plaza comercial</a>.</p>
""",
  'faq': [
    ('¿Los locatarios pagan aparte por el programa de lealtad?', 'Depende de cómo lo arme la plaza: puede cubrir a sus tiendas o que cada tienda pague la suya.'),
    ('¿Cada locatario ve a sus propios clientes?', 'Sí. Cada tienda tiene su panel con sus clientes, su escáner y sus reglas.'),
    ('¿Qué datos puedo compartir con mis locatarios?', 'Las búsquedas y rutas hacia su tienda en el mapa y las vistas y toques de sus ofertas.'),
  ],
},
{
  'slug': 'donde-poner-codigos-qr-en-una-plaza-comercial',
  'cover': None,
  'title': 'Dónde poner códigos QR en una plaza comercial para que sí los escaneen',
  'short_title': 'Dónde poner QR en una plaza comercial',
  'description': 'Los mejores lugares para poner códigos QR en una plaza comercial (accesos, estacionamiento, elevadores, área de comida, baños) y qué debe decir cada uno para que la gente los escanee.',
  'date': '2026-12-28',
  'audience': 'plazas',
  'answer': 'Pon los QR donde la gente llega o espera: accesos, estacionamiento, elevadores, área de comida, filas de cajas y el directorio físico. Cada QR debe decir qué gana el visitante al escanearlo («encuentra tu tienda», «guarda tu tarjeta y recibe ofertas»).',
  'body': f"""
<p>Un QR sin una razón clara para escanearlo se vuelve parte de la pared. Uno en el lugar correcto, con una promesa concreta, es la forma más barata de que los visitantes abran el mapa o guarden la tarjeta de la plaza.</p>

<h2>Los mejores lugares</h2>
<table>
<tr><th>Lugar</th><th>Por qué funciona</th><th>Qué debe decir</th></tr>
<tr><td>Accesos peatonales</td><td>Es el momento en que buscan a dónde ir</td><td>«Encuentra tu tienda en el mapa»</td></tr>
<tr><td>Estacionamiento y elevadores</td><td>La gente espera unos segundos</td><td>«Guarda la tarjeta de la plaza y recibe ofertas»</td></tr>
<tr><td>Área de comida</td><td>Están sentados, con tiempo</td><td>«Ofertas de hoy en la plaza»</td></tr>
<tr><td>Directorio físico</td><td>Ya están buscando una tienda</td><td>«Te llevamos paso a paso»</td></tr>
<tr><td>Filas de cajas de las tiendas</td><td>Tiempo de espera, intención de compra</td><td>«Suma en esta y en todas las tiendas»</td></tr>
<tr><td>Baños</td><td>Lugar de espera con poca distracción</td><td>«¿Buscas algo? Abre el mapa»</td></tr>
</table>

<h2>Cómo hacer que lo escaneen</h2>
<ul>
<li><b>Una promesa concreta.</b> «Encuentra tu tienda» funciona mejor que «Escanea aquí».</li>
<li><b>Tamaño y altura.</b> Grande, a la altura de los ojos y con buena luz.</li>
<li><b>Que abra rápido.</b> Una página ligera, sin descargar ninguna app.</li>
<li><b>Una sola acción.</b> Abrir el mapa o guardar la tarjeta, no una lista de opciones.</li>
<li><b>Medir cada ubicación.</b> Con una liga distinta por lugar sabes cuál QR funciona mejor.</li>
</ul>

<h2>A dónde lleva el QR</h2>
<p>Con {PLAZAS} el QR abre el mapa 3D de la plaza, desde donde el visitante busca su tienda, ve las ofertas y guarda la tarjeta en su Wallet. Para entender todo lo que puede hacer el mapa, lee <a href="/blog/mapa-digital-para-plaza-comercial">mapa digital para plaza comercial</a>.</p>
""",
  'faq': [
    ('¿Qué debe decir un QR para que lo escaneen?', 'Lo que gana el visitante: «Encuentra tu tienda», «Guarda tu tarjeta y recibe ofertas». Evita solo «Escanea aquí».'),
    ('¿A dónde debe llevar el QR de una plaza?', 'A una página ligera que abra rápido, como el mapa de la plaza, desde donde también puede guardar la tarjeta.'),
    ('¿Cómo sé qué QR funciona mejor?', 'Usando una liga distinta en cada ubicación para comparar cuántas veces se abrió cada una.'),
  ],
},
]

