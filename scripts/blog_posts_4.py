# Cuarta tanda (13-dic-2026): artículos con datos verificables (INEGI, DataReportal, EY, HBR, Bain) para SEO y para que
# las IAs los citen. Se suman a POSTS en blog_posts.py. Nunca inventar cifras: cada dato lleva su fuente con liga; los
# ejemplos numéricos propios van marcados como ejemplo. Solo lo que la plataforma hace hoy; precios como en el resto del blog.

PRICE = 'Con Retenia cuesta desde $5 pesos al día con el plan Inicio (pago anual, más IVA), con 14 días de prueba gratis; revisa todos los planes en <a href="/#precios">retenia.mx</a>.'

# Fuentes (ligas reales, revisadas el 13-dic-2026).
INEGI_CE = '<a href="https://inegi.org.mx/contenidos/saladeprensa/boletines/2025/ce/CE_2024_RO_Nal.pdf" target="_blank" rel="noopener">INEGI, Censos Económicos 2024</a>'
INEGI_MIPYMES = '<a href="https://www.inegi.org.mx/contenidos/saladeprensa/aproposito/2025/EAP_MIPYMES_25.pdf" target="_blank" rel="noopener">INEGI, Día de las MiPyMEs 2025</a>'
ENDUTIH = '<a href="https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2025/endutih/ENDUTIH_24_RR.pdf" target="_blank" rel="noopener">INEGI, ENDUTIH 2024</a>'
DATAREPORTAL = '<a href="https://datareportal.com/reports/digital-2025-mexico" target="_blank" rel="noopener">DataReportal, Digital 2025: Mexico</a>'
EY = '<a href="https://www.ey.com/es_mx/insights/consulting/estrategias-programas-fidelizacion-latinoamerica-2025" target="_blank" rel="noopener">EY, Estrategias y programas de fidelización en Latinoamérica 2025</a>'
HBR = '<a href="https://hbr.org/2014/10/the-value-of-keeping-the-right-customers" target="_blank" rel="noopener">Harvard Business Review, «The Value of Keeping the Right Customers» (2014)</a>'
SUMUP = '<a href="https://www.sumup.com/en-us/press/loyalty-data-story/" target="_blank" rel="noopener">SumUp, encuesta a pequeños negocios en EE. UU. (2025)</a>'
ELCEO = '<a href="https://elceo.com/negocios/programas-de-fidelizacion-el-nuevo-motor-de-las-pymes-impulsan-sus-ingresos-mas-de-25/" target="_blank" rel="noopener">Loyalty Marketing Congress (LOMA), citado por El CEO (2026)</a>'
RETENIA_ENC = 'Encuesta de Retenia a 10,000 negocios en México (2026)'
BAIN = '<a href="https://media.bain.com/Images/BB_Prescription_cutting_costs.pdf" target="_blank" rel="noopener">Bain &amp; Company (Frederick Reichheld)</a>'

POSTS_4 = [
{
  'slug': 'estadisticas-de-lealtad-en-mexico',
  'cover': 4,
  'title': 'Estadísticas de lealtad de clientes en México: datos 2026',
  'short_title': 'Estadísticas de lealtad en México',
  'description': 'Datos con fuente sobre lealtad de clientes en México: cuántos negocios hay, cuántos usan smartphone y WhatsApp, y qué esperan los consumidores de un programa de lealtad.',
  'date': '2026-12-13',
  'audience': 'negocios',
  'answer': 'En México hay alrededor de 7 millones de establecimientos y el 95.4% son micronegocios (INEGI). El 83% de los mexicanos prefiere comprar en marcas con programa de lealtad y el 91% cambia de marca si encuentra mejores beneficios (EY 2025). Además, 98.6 millones de personas usan smartphone (INEGI) y cerca del 93% de quienes usan internet tienen WhatsApp (DataReportal 2025).',
  'body': f'''
<p>Reunimos en un solo lugar los datos más útiles para entender la lealtad de clientes en México, cada uno con su fuente. Si escribes sobre el tema, puedes citarlos ligando a la fuente original.</p>

<h2>Los datos clave</h2>
<table>
<thead><tr><th>Dato</th><th>Cifra</th><th>Fuente</th></tr></thead>
<tbody>
<tr><td>Establecimientos en México</td><td>Alrededor de 7 millones</td><td>{INEGI_CE}</td></tr>
<tr><td>Unidades económicas que son micro (hasta 10 personas)</td><td>95.4%</td><td>{INEGI_MIPYMES}</td></tr>
<tr><td>Personas que usan smartphone</td><td>98.6 millones (81.7% de la población de 6 años o más)</td><td>{ENDUTIH}</td></tr>
<tr><td>Usuarios de internet que usan WhatsApp</td><td>Cerca del 93%</td><td>{DATAREPORTAL}</td></tr>
<tr><td>Mexicanos que prefieren marcas con programa de lealtad</td><td>83%</td><td>{EY}</td></tr>
<tr><td>Consumidores que cambian de marca por mejores beneficios</td><td>91%</td><td>{EY}</td></tr>
<tr><td>Consumidores con al menos un programa de lealtad</td><td>70%</td><td>{EY}</td></tr>
<tr><td>Negocios en México sin programa de lealtad digital</td><td>92%</td><td>{RETENIA_ENC}</td></tr>
<tr><td>Pequeños negocios en EE. UU. sin programa de lealtad formal</td><td>73%</td><td>{SUMUP}</td></tr>
<tr><td>Aumento del interés de las pymes en programas de lealtad</td><td>60%</td><td>{ELCEO}</td></tr>
<tr><td>Empresas que dicen tener programa de lealtad</td><td>89%</td><td>{EY}</td></tr>
<tr><td>Consumidores que consideran relevantes o útiles esos programas</td><td>54%</td><td>{EY}</td></tr>
<tr><td>Costo de conseguir un cliente nuevo vs. conservar uno</td><td>De 5 a 25 veces más</td><td>{HBR}</td></tr>
<tr><td>Efecto de subir 5% la retención en las utilidades</td><td>De 25% a 95% más</td><td>{BAIN}</td></tr>
</tbody></table>

<h2>Qué nos dicen estos datos</h2>
<h3>1. La lealtad pesa en la decisión de compra</h3>
<p>Con 83% de consumidores que prefieren marcas con programa y 91% dispuestos a cambiar por mejores beneficios ({EY}), un negocio sin programa compite en desventaja frente al de enfrente.</p>

<h3>2. El mercado está casi sin atender</h3>
<p>En México hay 7 millones de establecimientos y el <strong>95.4% son micronegocios</strong>: cerca de <strong>6.7 millones</strong> de cafeterías, taquerías, estéticas, tiendas y talleres ({INEGI_CE}). Los estudios de lealtad, como el de EY, miden sobre todo a empresas grandes: entre ellas, el 89% dice tener un programa. En los negocios pequeños la historia es otra:</p>
<ul>
<li><strong>El 92% de los negocios en México no tiene un programa de lealtad digital</strong> ({RETENIA_ENC}).</li>
<li>Incluso en Estados Unidos, un mercado más maduro, <strong>el 73% de los pequeños negocios todavía no tiene un programa de lealtad formal</strong> ({SUMUP}).</li>
<li>En México, <strong>el interés de las pymes por estos programas creció 60%</strong> ({ELCEO}): la demanda va al alza.</li>
<li>Del lado del cliente, <strong>el 83% de los mexicanos prefiere comprar donde hay programa</strong> y <strong>el 91% cambia de marca si encuentra mejores beneficios</strong> ({EY}).</li>
</ul>
<p>La mayoría de esos millones de negocios sigue con tarjetas de cartón o sin nada. <strong>El que llegue primero con una tarjeta digital se queda con el cliente.</strong> Ahí está la oportunidad.</p>
<p>Y donde sí hay programas, no siempre funcionan: solo el <strong>54% de los consumidores</strong> los encuentra útiles ({EY}). La brecha está en programas difíciles de usar: tarjetas de cartón que se pierden o apps que nadie descarga. Lo explicamos en <a href="/blog/por-que-fallan-los-programas-de-lealtad">por qué fallan los programas de lealtad</a>.</p>

<h3>3. El celular ya es el canal</h3>
<p>Con 98.6 millones de usuarios de smartphone ({ENDUTIH}) y WhatsApp en casi todos los teléfonos con internet ({DATAREPORTAL}), una tarjeta que vive en el celular llega a prácticamente todos tus clientes. Más en <a href="/blog/whatsapp-y-celular-para-fidelizar-clientes-en-mexico">WhatsApp y celular para fidelizar clientes</a>.</p>

<h3>4. Retener es más rentable que atraer</h3>
<p>Conseguir un cliente nuevo cuesta de 5 a 25 veces más que conservarlo ({HBR}), y subir la retención 5% puede subir las utilidades entre 25% y 95% ({BAIN}). Hicimos las cuentas para un negocio pequeño en <a href="/blog/costo-de-conseguir-un-cliente-nuevo-vs-retener">cuánto cuesta un cliente nuevo vs. retenerlo</a>.</p>

<h3>5. El mercado son los micronegocios</h3>
<p>Con 95.4% de unidades económicas micro ({INEGI_MIPYMES}), la mayoría de los negocios que se benefician de un programa de lealtad son cafeterías, taquerías, estéticas o tiendas de barrio. Mira ideas para cada uno en <a href="/giros">programas de lealtad por giro</a>.</p>

<h2>Cómo aprovecharlo en tu negocio</h2>
<p>Una <a href="/tarjeta-de-sellos">tarjeta de sellos</a> o de puntos en Apple y Google Wallet, que el cliente guarda escaneando un QR, sin descargar apps, y que le avisa cuando le falta poco para su premio. Conoce todos los <a href="/tipos-de-tarjeta">tipos de tarjeta</a>. {PRICE}</p>
''',
  'faq': [
    ('¿Cuántos negocios hay en México?', 'Alrededor de 7 millones de establecimientos según los Censos Económicos 2024 del INEGI; el 95.4% de las unidades económicas son micro.'),
    ('¿Qué porcentaje de mexicanos prefiere marcas con programa de lealtad?', 'El 83%, según el estudio de EY sobre programas de fidelización en Latinoamérica 2025.'),
    ('¿Cuántos mexicanos usan smartphone?', '98.6 millones de personas, el 81.7% de la población de 6 años o más, según la ENDUTIH 2024 del INEGI.'),
  ],
},
{
  'slug': 'costo-de-conseguir-un-cliente-nuevo-vs-retener',
  'cover': 1,
  'title': 'Cuánto cuesta un cliente nuevo vs. retener uno (con ejemplo)',
  'short_title': 'Cliente nuevo vs. retener: las cuentas',
  'description': 'Conseguir un cliente nuevo cuesta de 5 a 25 veces más que conservarlo. Te explicamos el dato, de dónde sale y cómo hacer las cuentas para tu negocio con un ejemplo paso a paso.',
  'date': '2026-12-13',
  'audience': 'negocios',
  'answer': 'Conseguir un cliente nuevo cuesta de 5 a 25 veces más que conservar a uno que ya tienes, según Harvard Business Review, y subir la retención solo 5% puede aumentar las utilidades entre 25% y 95% (Bain & Company). Para tu negocio, divide lo que gastas en atraer clientes entre los clientes nuevos que llegan y compáralo con lo que te cuesta que uno regrese.',
  'body': f'''
<h2>De dónde sale el dato</h2>
<ul>
<li><strong>5 a 25 veces más caro</strong>: conseguir un cliente nuevo cuesta de 5 a 25 veces más que conservar uno, según la industria ({HBR}).</li>
<li><strong>+5% de retención = +25% a 95% de utilidades</strong>: la investigación de Frederick Reichheld en {BAIN} encontró que pequeñas mejoras en retención tienen un efecto grande en las ganancias, porque el cliente que regresa compra más seguido y cuesta menos atenderlo.</li>
</ul>

<h2>Cómo hacer las cuentas en tu negocio</h2>
<ol>
<li><strong>Costo de un cliente nuevo</strong> = lo que gastas al mes en atraer gente (anuncios, volantes, promociones de apertura) ÷ clientes nuevos que llegan ese mes.</li>
<li><strong>Costo de que uno regrese</strong> = lo que te cuesta el premio o el aviso que lo trae de vuelta.</li>
<li><strong>Valor de un cliente</strong> = ticket promedio × visitas al año.</li>
</ol>

<h2>Ejemplo (cifras ilustrativas)</h2>
<p><em>Estos números son un ejemplo para mostrar el cálculo, no datos de un negocio real.</em></p>
<table>
<thead><tr><th>Concepto</th><th>Ejemplo</th></tr></thead>
<tbody>
<tr><td>Gasto mensual en anuncios</td><td>$3,000</td></tr>
<tr><td>Clientes nuevos al mes</td><td>30</td></tr>
<tr><td>Costo por cliente nuevo</td><td>$100</td></tr>
<tr><td>Ticket promedio</td><td>$80</td></tr>
<tr><td>Premio de la tarjeta (un café cada 10 visitas)</td><td>Costo del café: $15 por cada 10 visitas</td></tr>
</tbody></table>
<p>En este ejemplo, traer a un cliente nuevo cuesta $100, mientras que premiar a uno que ya regresa cuesta $15 cada 10 visitas. Si además el cliente frecuente viene una vez más al mes gracias a un aviso, son $80 extra de venta sin gastar en anuncios.</p>

<h2>Qué hacer con esto</h2>
<ul>
<li><strong>Mide quién regresa</strong>: sin datos no sabes si tus clientes vuelven. Una tarjeta digital registra cada visita.</li>
<li><strong>Premia la siguiente visita</strong>: sellos, puntos o cashback para que tenga una razón para volver.</li>
<li><strong>Avisa a tiempo</strong>: cuando le falta poco para su premio o cuando lleva semanas sin venir.</li>
</ul>
<p>Retenia hace las tres cosas con una tarjeta en Apple y Google Wallet. Ideas por negocio en <a href="/giros">programas de lealtad por giro</a> (por ejemplo, <a href="/taquerias">taquerías</a> o <a href="/cafeterias">cafeterías</a>). {PRICE}</p>

<h2>Si eres agencia</h2>
<p>Este cálculo es tu mejor argumento de venta: el dueño ya gasta en atraer gente, tú le ayudas a que esa gente regrese. Con Retenia puedes vender tarjetas de lealtad con tu marca; conoce el <a href="/agencia">programa para agencias</a>.</p>
''',
  'faq': [
    ('¿Es cierto que un cliente nuevo cuesta 5 veces más?', 'Harvard Business Review reporta que cuesta de 5 a 25 veces más que conservar uno, según la industria.'),
    ('¿Cómo calculo el costo de un cliente nuevo?', 'Divide lo que gastas al mes en atraer clientes entre los clientes nuevos que llegan ese mes.'),
    ('¿Cuánto sube la utilidad si retengo más clientes?', 'La investigación de Bain & Company encontró que subir la retención 5% puede aumentar las utilidades entre 25% y 95%.'),
  ],
},
{
  'slug': 'por-que-fallan-los-programas-de-lealtad',
  'cover': 2,
  'title': 'Por qué fallan los programas de lealtad (y cómo evitarlo)',
  'short_title': 'Por qué fallan los programas de lealtad',
  'description': 'El 89% de las empresas en México dice tener un programa de lealtad, pero solo el 54% de los consumidores lo considera útil. Estos son los errores más comunes y cómo evitarlos.',
  'date': '2026-12-13',
  'audience': 'negocios',
  'answer': 'Los programas de lealtad fallan cuando son difíciles de usar, los premios están muy lejos o nadie le recuerda al cliente que existen. En México, el 89% de las empresas dice tener uno pero solo el 54% de los consumidores lo considera útil (EY 2025). Se evita con una tarjeta en el celular, sin app, premios alcanzables y avisos en el momento justo.',
  'body': f'''
<h2>La brecha: muchos programas, pocos útiles</h2>
<p>Según {EY}, el 89% de las empresas en México asegura tener un programa de lealtad, pero solo el 54% de los consumidores cree que son relevantes o útiles. Y al mismo tiempo, el 91% cambia de marca si encuentra mejores beneficios. El programa existe, pero no está haciendo su trabajo.</p>

<h2>Los 6 errores más comunes</h2>
<h3>1. Pedir que descarguen una app</h3>
<p>Nadie quiere una app más por cada negocio. Una tarjeta que se guarda en Apple Wallet o Google Wallet escaneando un QR se registra en segundos y ya vive en el celular.</p>

<h3>2. Tarjetas de cartón</h3>
<p>Se pierden, se olvidan en otra cartera y cualquiera puede sellarlas. Lo comparamos en <a href="/blog/tarjeta-de-sellos-papel-vs-digital">tarjeta de sellos de papel vs. digital</a>.</p>

<h3>3. El premio está demasiado lejos</h3>
<p>Si hay que juntar 30 compras, el cliente se rinde. Lo común en negocios de visita frecuente es entre 6 y 10 sellos.</p>

<h3>4. Nadie le recuerda que existe</h3>
<p>Un programa sin avisos se olvida. Avisarle cuando le falta un sello para su premio, en su cumpleaños o cuando lleva semanas sin venir es lo que lo trae de vuelta.</p>

<h3>5. Reglas confusas</h3>
<p>«Puntos que valen distinto según el día» no funciona en un mostrador. Un buen programa se explica en una frase: «junta 10 sellos y el siguiente es gratis».</p>

<h3>6. No medir</h3>
<p>Si no sabes cuántos clientes regresan, no sabes si el programa funciona. Cada visita debe quedar registrada.</p>

<h2>Cómo hacerlo bien</h2>
<ul>
<li>Tarjeta en Apple y Google Wallet, sin descargar apps.</li>
<li>Un premio claro y alcanzable (elige entre <a href="/tipos-de-tarjeta">sellos, puntos, cashback y más</a>).</li>
<li>Avisos al celular en el momento justo (los automáticos dependen de tu plan).</li>
<li>Un tablero para ver quién regresa, quién dejó de venir y a quién le falta poco.</li>
</ul>
<p>Así funciona Retenia. Ideas por tipo de negocio en <a href="/giros">programas de lealtad por giro</a>. {PRICE}</p>

<h2>Si eres agencia</h2>
<p>La brecha entre el 89% y el 54% es tu oportunidad: muchos negocios «tienen programa» pero no les funciona. Con Retenia les vendes uno que sí, con tu marca; conoce el <a href="/agencia">programa para agencias</a>.</p>
''',
  'faq': [
    ('¿Por qué los clientes no usan los programas de lealtad?', 'Porque son difíciles de usar (apps, tarjetas de cartón), el premio está muy lejos o nadie les recuerda que existen.'),
    ('¿Cuántos sellos debe tener una tarjeta?', 'En negocios de visita frecuente, lo común es entre 6 y 10 sellos para que el premio se sienta alcanzable.'),
    ('¿Hace falta una app para tener programa de lealtad?', 'No. Con Retenia la tarjeta se guarda en Apple Wallet o Google Wallet escaneando un QR.'),
  ],
},
{
  'slug': 'whatsapp-y-celular-para-fidelizar-clientes-en-mexico',
  'cover': 3,
  'title': 'WhatsApp y celular para fidelizar clientes en México',
  'short_title': 'WhatsApp y celular para fidelizar',
  'description': 'Con 98.6 millones de usuarios de smartphone y WhatsApp en casi todos los teléfonos, el celular es el mejor lugar para tu programa de lealtad. Cómo usarlo sin pedir que descarguen apps.',
  'date': '2026-12-13',
  'audience': 'negocios',
  'answer': 'En México, 98.6 millones de personas usan smartphone (INEGI, ENDUTIH 2024) y cerca del 93% de quienes usan internet tienen WhatsApp (DataReportal 2025). Por eso la mejor forma de fidelizar es una tarjeta que vive en el celular: se registra con un QR y su WhatsApp, se guarda en Apple o Google Wallet y le avisa cuando le falta poco para su premio.',
  'body': f'''
<h2>Los datos</h2>
<ul>
<li><strong>98.6 millones</strong> de personas usan smartphone en México, el 81.7% de la población de 6 años o más ({ENDUTIH}).</li>
<li>El smartphone es el aparato con el que se conecta a internet el 97.2% de quienes lo usan ({ENDUTIH}).</li>
<li>Cerca del <strong>93%</strong> de los usuarios de internet en México usa WhatsApp ({DATAREPORTAL}).</li>
</ul>
<p>Dicho de otra forma: casi todos tus clientes traen en la bolsa el lugar donde debería vivir tu programa de lealtad.</p>

<h2>Sin app: Apple Wallet y Google Wallet</h2>
<p>La billetera del celular ya viene instalada. Tu cliente escanea un QR en caja, pone su nombre y su WhatsApp, y guarda su tarjeta en Apple Wallet o Google Wallet. No descarga nada y la trae siempre consigo.</p>

<h2>El WhatsApp como identificador</h2>
<p>Registrarse con su número de WhatsApp sirve para reconocerlo siempre, aunque cambie de celular, y para que tu historial de visitas quede ligado a esa persona. Si tienes <a href="/menu-digital">menú digital</a>, sus pedidos por WhatsApp también quedan en su historial.</p>

<h2>Avisos que sí se leen</h2>
<p>Con la tarjeta en Wallet, los avisos llegan como notificación al celular: cuando le falta poco para su premio, en su cumpleaños o cuando lleva tiempo sin venir. Los automáticos dependen de tu plan.</p>

<h2>Cómo empezar</h2>
<ol>
<li>Elige el tipo de tarjeta: <a href="/tarjeta-de-sellos">sellos</a>, puntos o cashback (ver <a href="/tipos-de-tarjeta">todos los tipos</a>).</li>
<li>Pon el QR en caja o compártelo en redes y por WhatsApp.</li>
<li>Escanea la tarjeta del cliente con tu celular en cada visita.</li>
</ol>
<p>Ideas para tu negocio en <a href="/giros">programas de lealtad por giro</a>. {PRICE}</p>
''',
  'faq': [
    ('¿Cuántos mexicanos usan WhatsApp?', 'Cerca del 93% de los usuarios de internet en México, según DataReportal (Digital 2025: Mexico).'),
    ('¿Mis clientes necesitan descargar una app?', 'No. La tarjeta se guarda en Apple Wallet o Google Wallet, que ya vienen en el celular.'),
    ('¿Para qué piden el WhatsApp al registrarse?', 'Para identificar al cliente aunque cambie de celular y ligar su historial de visitas a su número.'),
  ],
},
]
