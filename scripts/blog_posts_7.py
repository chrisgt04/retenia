# Séptima tanda (28-dic-2026): artículos gancho (para anuncios y redes) con un dato fuerte arriba y una sola acción.
# Solo datos con fuente que ya usa el blog (INEGI, EY 2025, DataReportal 2025, HBR, Bain, encuesta de Retenia 2026).
# Los ejemplos con números propios se marcan como ejemplo; los precios de agencia son los de /agencia.
from blog_posts_5 import STYLE, SCRIPT, card

REGISTRO = 'https://club.retenia.mx/registro?origen=blog'


def mid(text, href, label):
    return f'<div class="rx-mid"><p>{text}</p><a href="{href}">{label}</a></div>'


POSTS_7 = [
{
  'slug': 'el-91-por-ciento-de-tus-clientes-se-iria-con-la-competencia',
  'cover': 4,
  'title': 'El 91% de tus clientes se iría con la competencia por un mejor beneficio',
  'short_title': 'El 91% se iría con la competencia',
  'description': 'Según EY, el 91% de los consumidores en México cambia de marca si encuentra mejores beneficios. Qué significa para tu negocio y cómo darles una razón para quedarse sin bajar precios.',
  'date': '2026-12-28',
  'audience': 'negocios',
  'answer': 'El 91% de los consumidores en México cambia de marca si encuentra mejores beneficios y el 83% prefiere comprar donde hay programa de lealtad (EY 2025). No se trata de bajar precios: se trata de que tu cliente tenga algo que perder si se va, como los sellos o el saldo de su tarjeta.',
  'body': STYLE + f'''
<div class="rx-kpis">
<div class="rx-kpi"><b>91%</b><span>cambia de marca por mejores beneficios</span></div>
<div class="rx-kpi"><b>83%</b><span>prefiere marcas con programa de lealtad</span></div>
<div class="rx-kpi"><b>92%</b><span>de los negocios no tiene lealtad digital</span></div>
</div>
<p class="rx-src">Fuentes: EY, estudio de lealtad 2025; encuesta de Retenia a 10,000 negocios (2026).</p>

<h2>Tu cliente no es infiel: no tiene razón para quedarse</h2>
<p>Si en tu negocio y en el de enfrente pasa exactamente lo mismo cada vez que compra, el cliente elige por cercanía, por precio o por antojo. Nueve de cada diez cambian en cuanto alguien les ofrece algo mejor. La buena noticia: casi ningún negocio pequeño se lo está ofreciendo.</p>

<h2>Lo que hace que alguien se quede</h2>
<div class="rx-grid">
{card('🎯', 'Algo que perder', 'Si lleva 7 de 10 sellos, regresar contigo vale más que probar otro lugar.')}
{card('📱', 'Que no lo olvide', 'La tarjeta vive en su celular y le avisa cuando le falta poco para su premio.')}
{card('💬', 'Que lo extrañes', 'Un «te extrañamos» por WhatsApp cuando lleva semanas sin venir.')}
{card('⚡', 'Que sea fácil', 'Sin app, sin cartoncito que se pierde: un QR y su número.')}
</div>

<h2>No necesitas bajar precios</h2>
<p>Un descuento lo copia cualquiera mañana. Un cliente que ya va a la mitad de su tarjeta no se va por $5 de diferencia. Por eso la lealtad funciona mejor que una promoción permanente: premias a quien regresa, no a todos.</p>
''' + mid('Dale a tus clientes una razón para quedarse hoy mismo.', REGISTRO, 'Crear mi tarjeta gratis') + '''
<h2>Cómo empezar en 10 minutos</h2>
<div class="rx-step"><b>1</b><p><b>Elige tu premio.</b> Algo que tu cliente quiera y que se alcance en 6 a 10 visitas.</p></div>
<div class="rx-step"><b>2</b><p><b>Diseña tu tarjeta.</b> Con tu logo y colores; se guarda en Apple o Google Wallet.</p></div>
<div class="rx-step"><b>3</b><p><b>Pon el QR en caja.</b> Tu cliente se registra con su WhatsApp y empieza a sumar.</p></div>
<p>Si quieres los números completos, revisa las <a href="/blog/estadisticas-de-lealtad-en-mexico">estadísticas de lealtad en México</a>.</p>
''',
  'faq': [
    ('¿De dónde sale el 91%?', 'Del estudio de lealtad de EY 2025 en México: el 91% de los consumidores cambia de marca si encuentra mejores beneficios.'),
    ('¿Tengo que dar descuentos para que no se vayan?', 'No. Un programa de lealtad premia a quien regresa; un descuento se lo das a todos y la competencia lo copia.'),
    ('¿Cuánto cuesta tener una tarjeta de lealtad digital?', 'En Retenia, desde $5 pesos al día con el plan Inicio (pago anual, más IVA), con prueba gratis.'),
  ],
},
{
  'slug': 'retener-5-por-ciento-mas-clientes-puede-subir-tus-utilidades-95',
  'cover': 1,
  'title': 'Retener 5% más clientes puede subir tus utilidades hasta 95%: así se hace en un negocio pequeño',
  'short_title': 'Retener 5% más puede subir tus utilidades 95%',
  'description': 'Bain & Company encontró que subir 5% la retención puede aumentar las utilidades entre 25% y 95%. Qué significa para una cafetería, una estética o un gimnasio, con un ejemplo en pesos.',
  'date': '2026-12-28',
  'audience': 'negocios',
  'answer': 'Subir la retención de clientes solo 5% puede aumentar las utilidades entre 25% y 95% (Bain & Company), porque el cliente que regresa ya no cuesta conseguirlo y suele comprar más. Conseguir uno nuevo cuesta de 5 a 25 veces más que conservarlo (Harvard Business Review).',
  'body': STYLE + f'''
<div class="rx-chart"><h4>Conseguir un cliente nuevo cuesta hasta 25× más que conservarlo</h4>
<div class="rx-row"><div class="l"><span>Conservar a un cliente</span><b>1×</b></div><div class="rx-bar"><i style="width:4%"></i></div></div>
<div class="rx-row"><div class="l"><span>Conseguir uno nuevo (mínimo)</span><b>5×</b></div><div class="rx-bar"><i class="d" style="width:20%"></i></div></div>
<div class="rx-row"><div class="l"><span>Conseguir uno nuevo (máximo)</span><b>25×</b></div><div class="rx-bar"><i class="k" style="width:100%"></i></div></div>
<p class="rx-src">Fuentes: Harvard Business Review; Bain & Company.</p>
</div>

<h2>Por qué tan poco mueve tanto</h2>
<p>Cada cliente que regresa es una venta que no te costó publicidad. Además, quien ya confía en ti prueba más cosas y te recomienda. Por eso un cambio pequeño en cuántos regresan se nota mucho en lo que te queda al final del mes.</p>

<h2>Un ejemplo en pesos (ilustrativo)</h2>
<p>Imagina una cafetería con 400 clientes distintos al mes y un ticket promedio de $90. Si gracias a su tarjeta 5% de ellos (20 personas) regresa dos veces más al mes, son 40 visitas extra: <b>$3,600 al mes en ventas que no costaron publicidad</b>. Cambia los números por los de tu negocio: la cuenta es clientes × % que regresa × visitas extra × ticket.</p>
<div class="rx-chart"><h4>Ventas extra al mes según cuántos regresan (ejemplo: 400 clientes, $90 de ticket, 2 visitas extra)</h4>
<div class="rx-row"><div class="l"><span>5% regresa más</span><b>$3,600</b></div><div class="rx-bar"><i style="width:33%"></i></div></div>
<div class="rx-row"><div class="l"><span>10% regresa más</span><b>$7,200</b></div><div class="rx-bar"><i style="width:66%"></i></div></div>
<div class="rx-row"><div class="l"><span>15% regresa más</span><b>$10,800</b></div><div class="rx-bar"><i style="width:100%"></i></div></div>
<p class="rx-src">Ejemplo ilustrativo; los resultados dependen de cada negocio.</p>
</div>
''' + mid('Empieza a medir cuántos clientes te regresan.', REGISTRO, 'Crear mi tarjeta gratis') + '''
<h2>Tres palancas para subir la retención</h2>
<div class="rx-grid">
''' + card('🎁', 'Un premio alcanzable', 'Que se gane en 6 a 10 visitas, no en 30.') + card('🔔', 'Recordarle que existe', 'Avisos al celular cuando le falta 1 sello o cuando su premio está listo.') + card('💬', 'Ir por los que se fueron', 'Un mensaje automático a quien lleva semanas sin venir.') + '''
</div>
<p>Para entender la diferencia de costos con más detalle, lee <a href="/blog/costo-de-conseguir-un-cliente-nuevo-vs-retener">cuánto cuesta conseguir un cliente nuevo vs. retenerlo</a>.</p>
''',
  'faq': [
    ('¿Es real que 5% más de retención sube 95% las utilidades?', 'Es el rango que encontró Bain & Company: entre 25% y 95%, según la industria. En un negocio pequeño el efecto depende de su margen y su ticket.'),
    ('¿Cómo sé cuántos clientes me regresan?', 'Con una tarjeta de lealtad digital: cada visita queda registrada y ves cuántos regresan cada mes.'),
    ('¿Qué hago con los clientes que dejaron de venir?', 'Mandarles un aviso automático de «te extrañamos» con un motivo para volver, como un sello extra.'),
  ],
},
{
  'slug': 'por-que-tus-clientes-no-regresan',
  'cover': 2,
  'title': 'Por qué tus clientes no regresan (y no es por el precio)',
  'short_title': 'Por qué tus clientes no regresan',
  'description': 'La mayoría de los clientes que no regresan no se fueron enojados: simplemente se olvidaron de ti. Las 5 razones reales y cómo resolver cada una sin bajar precios.',
  'date': '2026-12-28',
  'audience': 'negocios',
  'answer': 'Casi siempre tus clientes no regresan porque se olvidan de ti, no porque estén molestos: no tienen una razón para volver ni nadie se los recuerda. Se resuelve con un motivo para regresar (un premio por visitas), un recordatorio en su celular y un mensaje cuando dejan de venir.',
  'body': STYLE + f'''
<p>Piensa en el último lugar al que dejaste de ir. Probablemente no pasó nada malo: solo dejaste de pensar en él. A tus clientes les pasa lo mismo, y es lo más fácil de arreglar.</p>

<h2>Las 5 razones reales</h2>
<div class="rx-step"><b>1</b><p><b>Se olvidan de ti.</b> Entre el trabajo, el tráfico y las redes, tu negocio sale de su cabeza. <i>Solución:</i> que tu tarjeta viva en su celular y le recuerde.</p></div>
<div class="rx-step"><b>2</b><p><b>No tienen razón para volver.</b> Si cada visita es igual, cualquier otro lugar sirve. <i>Solución:</i> un premio que se acerca con cada visita.</p></div>
<div class="rx-step"><b>3</b><p><b>El premio está demasiado lejos.</b> «Junta 30 visitas» no motiva a nadie. <i>Solución:</i> premios de 6 a 10 visitas y premios intermedios.</p></div>
<div class="rx-step"><b>4</b><p><b>Nadie los extraña.</b> Se fueron y nadie se dio cuenta. <i>Solución:</i> un «te extrañamos» automático a las pocas semanas.</p></div>
<div class="rx-step"><b>5</b><p><b>El cartoncito se perdió.</b> La tarjeta de papel se queda en otra cartera. <i>Solución:</i> una tarjeta en Apple o Google Wallet. Ver <a href="/blog/tarjeta-de-sellos-papel-vs-digital">papel vs. digital</a>.</p></div>

<div class="rx-kpis">
<div class="rx-kpi"><b>98.6 M</b><span>usan smartphone en México</span></div>
<div class="rx-kpi"><b>93%</b><span>de los internautas usa WhatsApp</span></div>
<div class="rx-kpi"><b>83%</b><span>prefiere marcas con lealtad</span></div>
</div>
<p class="rx-src">Fuentes: INEGI, ENDUTIH 2024; DataReportal 2025; EY 2025.</p>
''' + mid('Que tus clientes no se olviden de ti.', REGISTRO, 'Crear mi tarjeta gratis') + '''
<h2>Lo que no funciona</h2>
<p>Bajar precios atrae a quien busca lo más barato, y ese cliente se va en cuanto alguien baja más. Publicar más en redes ayuda a que te conozcan, pero no llega a quien ya te compró. Lo que trae de vuelta es un recordatorio directo en su celular con un motivo concreto.</p>
<p>Si ya tienes un programa y no funciona, revisa <a href="/blog/por-que-fallan-los-programas-de-lealtad">por qué fallan los programas de lealtad</a>.</p>
''',
  'faq': [
    ('¿Por qué un cliente satisfecho no regresa?', 'Porque se olvida o no tiene una razón para elegirte otra vez. La satisfacción no basta si no hay un motivo ni un recordatorio.'),
    ('¿Cada cuánto debo escribirle a un cliente que no ha regresado?', 'Un primer aviso a las pocas semanas de su última visita, según qué tan seguido compra en tu giro, y un segundo una semana después.'),
    ('¿Necesito una app para mis clientes?', 'No. Una tarjeta en Apple o Google Wallet se guarda con un QR, sin descargar nada.'),
  ],
},
{
  'slug': 'cuanto-gana-una-agencia-vendiendo-tarjetas-de-lealtad',
  'cover': 5,
  'title': 'Cuánto puede ganar una agencia vendiendo tarjetas de lealtad (con números)',
  'short_title': 'Cuánto gana una agencia con tarjetas de lealtad',
  'description': 'Haz la cuenta: costo fijo de la plataforma, precio que cobras a cada negocio y margen mensual según cuántos clientes tengas. Ejemplos con 5, 15 y 30 negocios.',
  'date': '2026-12-28',
  'audience': 'agencias',
  'answer': 'La ganancia de una agencia es lo que cobra a sus negocios menos un costo fijo de plataforma. Con Retenia el plan Agencia cuesta $2,799 al mes con 5 negocios incluidos y el Ilimitado $3,499; si cobras, por ejemplo, $899 al mes por negocio, con 15 negocios facturas $13,485 y te quedan cerca de $10,000 al mes de margen antes de impuestos.',
  'body': STYLE + f'''
<div class="rx-chips"><span>$2,799</span><span>$3,499</span><span>Tu precio</span></div>
<p>El modelo es simple: pagas un costo fijo en pesos por la plataforma, le cobras a cada negocio lo que tú decidas y la diferencia es tu ingreso recurrente cada mes.</p>

<h2>La cuenta con ejemplos</h2>
<p>Supongamos que cobras <b>$899 al mes por negocio</b> (el precio lo pones tú). Montos antes de IVA e impuestos.</p>
<div class="rx-chart"><h4>Margen mensual de ejemplo</h4>
<div class="rx-row"><div class="l"><span>5 negocios · plan Agencia ($2,799)</span><b>$1,696</b></div><div class="rx-bar"><i style="width:7%"></i></div></div>
<div class="rx-row"><div class="l"><span>15 negocios · plan Ilimitado ($3,499)</span><b>$9,986</b></div><div class="rx-bar"><i style="width:42%"></i></div></div>
<div class="rx-row"><div class="l"><span>30 negocios · plan Ilimitado ($3,499)</span><b>$23,471</b></div><div class="rx-bar"><i class="k" style="width:100%"></i></div></div>
<p class="rx-src">Ejemplo ilustrativo: ingreso = negocios × $899; menos el plan. Con el plan Agencia, del 6.º negocio en adelante se suman $150 por negocio. No incluye cobros de instalación.</p>
</div>

<h2>Lo que más mueve tu margen</h2>
<div class="rx-grid">
{card('💲', 'Tu precio', 'Lo decides tú. Muchas agencias cobran además una instalación única.')}
{card('📈', 'Cuántos negocios', 'Desde unos 10 negocios conviene el plan Ilimitado: el costo ya no crece.')}
{card('🔁', 'Que no se vayan', 'Un negocio que ve clientes regresar renueva solo; por eso importa el tablero que ven.')}
</div>

<h2>¿Hay mercado?</h2>
<div class="rx-kpis">
<div class="rx-kpi"><b>7 M</b><span>negocios en México</span></div>
<div class="rx-kpi"><b>95.4%</b><span>son micronegocios</span></div>
<div class="rx-kpi"><b>92%</b><span>sin lealtad digital</span></div>
</div>
<p class="rx-src">Fuentes: INEGI, Censos Económicos 2024; encuesta de Retenia a 10,000 negocios (2026).</p>
''' + mid('Haz la cuenta con tus números en una llamada de 30 minutos.', '/agencia/agendar?utm_source=blog&utm_medium=articulo&utm_campaign=cuanto-gana-agencia', 'Agendar llamada') + '''
<p>Para ver qué incluye y cómo arrancar, lee <a href="/blog/como-empezar-un-negocio-de-tarjetas-de-lealtad">cómo empezar tu propio negocio de tarjetas de lealtad</a>.</p>
''' + SCRIPT,
  'faq': [
    ('¿Cuánto cuesta la plataforma para una agencia?', 'El plan Agencia cuesta $2,799 al mes más IVA con 5 negocios incluidos ($150 más IVA por cada negocio adicional) y el plan Ilimitado $3,499 al mes más IVA.'),
    ('¿Cuánto le cobro a cada negocio?', 'Lo decides tú. El ejemplo usa $899 al mes, pero puedes cobrar más, menos o agregar una instalación.'),
    ('¿Los negocios ven la marca Retenia?', 'No. Ven tu nombre, tu logo y tu dominio.'),
  ],
},
{
  'slug': 'el-89-por-ciento-dice-tener-programa-de-lealtad-solo-54-lo-usa',
  'cover': 3,
  'title': 'El 89% de las empresas dice tener programa de lealtad, pero solo al 54% de los clientes le sirve',
  'short_title': '89% tiene programa, a 54% le sirve',
  'description': 'Según EY, casi todas las empresas en México tienen programa de lealtad, pero apenas la mitad de los consumidores lo considera útil. Qué separa a los programas que funcionan de los que se ignoran.',
  'date': '2026-12-28',
  'audience': 'negocios',
  'answer': 'El 89% de las empresas en México dice tener un programa de lealtad, pero solo el 54% de los consumidores lo considera útil (EY 2025). La diferencia está en tres cosas: que sea fácil de usar (en el celular, sin app), que el premio se alcance pronto y que le recuerde al cliente que existe.',
  'body': STYLE + f'''
<div class="rx-chart"><h4>La brecha de la lealtad en México</h4>
<div class="rx-row"><div class="l"><span>Empresas que dicen tener programa</span><b>89%</b></div><div class="rx-bar"><i class="k" style="width:89%"></i></div></div>
<div class="rx-row"><div class="l"><span>Consumidores que lo consideran útil</span><b>54%</b></div><div class="rx-bar"><i class="d" style="width:54%"></i></div></div>
<p class="rx-src">Fuente: EY, estudio de lealtad 2025.</p>
</div>

<h2>Tener un programa no es lo mismo que tener clientes leales</h2>
<p>Muchos programas existen solo en papel: un cartoncito que nadie trae, una app que nadie descarga o puntos que nunca alcanzan para nada. El cliente no lo odia; simplemente lo ignora.</p>

<h2>Lo que hacen distinto los que sí funcionan</h2>
<div class="rx-grid">
{card('📱', 'Viven en el celular', 'En Apple o Google Wallet, sin descargar app. Siempre a la mano.')}
{card('🎯', 'Premio cercano', 'Se alcanza en pocas visitas y hay premios intermedios en el camino.')}
{card('🔔', 'Se recuerdan solos', 'Avisan cuando falta 1 sello, cuando el premio está listo y cuando el cliente deja de venir.')}
{card('⚡', 'En caja tarda segundos', 'El empleado escanea desde su celular; nada de buscar en una lista.')}
</div>
''' + mid('Ten un programa que tus clientes sí usen.', REGISTRO, 'Crear mi tarjeta gratis') + '''
<h2>Cómo saber si el tuyo funciona</h2>
<ul>
<li>¿Cuántos clientes se registraron este mes?</li>
<li>¿Cuántos regresaron al menos una vez?</li>
<li>¿Cuántos premios se canjearon?</li>
</ul>
<p>Si no puedes responder estas tres preguntas, no estás midiendo tu programa. Lee más en <a href="/blog/por-que-fallan-los-programas-de-lealtad">por qué fallan los programas de lealtad</a>.</p>
''',
  'faq': [
    ('¿De dónde salen el 89% y el 54%?', 'Del estudio de lealtad de EY 2025 en México.'),
    ('¿Por qué los clientes no usan los programas de lealtad?', 'Porque son difíciles de usar, el premio está muy lejos o nadie les recuerda que existen.'),
    ('¿Qué indicadores debo revisar?', 'Clientes registrados, clientes que regresan y premios canjeados cada mes.'),
  ],
},
]
