# Novena tanda (28-dic-2026): «Estrategias de marketing para <giro>» para los 10 giros de giros_3.py. Cada artículo compara
# las estrategias de siempre (anuncios, volantes, descuentos, redes) y concluye que lo que más rinde es un programa de lealtad,
# porque trabaja con los clientes que ya tienes. Solo datos con fuente (EY 2025, Bain, HBR); los ejemplos se marcan como ejemplo.
from blog_posts_5 import STYLE
from blog_posts_7 import REGISTRO, mid

DATA = '''<div class="rx-kpis">
<div class="rx-kpi"><b>91%</b><span>cambia de marca por mejores beneficios</span></div>
<div class="rx-kpi"><b>83%</b><span>prefiere comprar donde hay programa de lealtad</span></div>
<div class="rx-kpi"><b>5 a 25×</b><span>más caro conseguir un cliente que conservarlo</span></div>
</div>
<p class="rx-src">Fuentes: EY, estudio de lealtad 2025 (México); Harvard Business Review.</p>'''

# (slug del giro, nombre en plural, «tu X», cliente, cover, fechas clave, estrategias [(título, texto)], idea de programa, faq extra)
G = [
 ('bares-y-cervecerias', 'bares y cervecerías', 'tu bar', 'cliente', 1, 'partidos importantes, quincenas, viernes de fin de mes y temporada navideña',
  [('Noches temáticas', 'Trivia, karaoke o música en vivo un día fijo de la semana crean costumbre: la gente sabe que «el jueves hay algo».'),
   ('Partidos en pantalla', 'Los partidos importantes llenan cualquier bar. Avisa con anticipación a quienes ya te visitan y aparta mesas.'),
   ('Alianzas con vecinos', 'Una pizzería o taquería cercana puede mandar clientes a cambio de que tú recomiendes la suya.'),
   ('Cumpleaños', 'Quien festeja trae a sus amigos. Un regalo de cumpleaños hace que el festejo sea en tu bar y no en otro.'),
   ('Días flojos con incentivo', 'En vez de bajar precios todo el día, premia solo a quien viene el martes o el miércoles.')],
  'sellos por visita («10 visitas = una ronda de cortesía»), regalo de cumpleaños y sello doble los días flojos',
  [('¿Qué día conviene hacer promociones en un bar?', 'Los días más flojos (normalmente de lunes a miércoles). Los fines de semana se llenan solos; ahí no hace falta descuento.')]),
 ('pizzerias', 'pizzerías', 'tu pizzería', 'cliente', 2, 'partidos, quincenas, viernes y regreso a clases',
  [('Pedido directo', 'Cada pedido que llega por una app de entregas paga comisión. Dale a tus clientes una razón para pedirte directo por teléfono o WhatsApp.'),
   ('Combos para compartir', 'Pizza + refresco + postre para la familia sube el ticket sin bajar tu precio por pizza.'),
   ('Viernes de pizza', 'Muchas familias piden pizza el fin de semana. Un recordatorio el viernes en la tarde llega justo cuando están decidiendo.'),
   ('Reseñas en Google', 'Quien busca «pizza cerca de mí» elige por estrellas. Pide reseña a los clientes contentos.'),
   ('Cumpleaños y fiestas', 'Las fiestas infantiles y reuniones piden varias pizzas a la vez: ofrece un paquete y un regalo de cumpleaños.')],
  'sellos por pizza («8 pizzas = 1 gratis»), sumando también los pedidos a domicilio por teléfono',
  [('¿Cómo quito clientes a las apps de entrega?', 'Con un beneficio que solo tienen al pedirte directo, como sumar sellos a su tarjeta en cada pedido por teléfono o WhatsApp.')]),
 ('farmacias', 'farmacias independientes', 'tu farmacia', 'cliente', 3, 'temporada de frío y lluvias, regreso a clases y quincenas',
  [('Atención que conoce al cliente', 'La gran ventaja de una farmacia de barrio es el trato: saber quién es cada cliente y qué suele necesitar.'),
   ('Productos de temporada a la vista', 'En temporada de frío o de lluvias, acomoda al frente lo que más se busca.'),
   ('Servicio a domicilio', 'Muchos clientes mayores agradecen pedir por WhatsApp y recibir en casa.'),
   ('Recordatorio de compra mensual', 'Hay clientes que compran lo mismo cada mes: un recordatorio a tiempo evita que lo compren en otro lado.'),
   ('Monedero propio', 'Las cadenas fidelizan con monedero electrónico. Tu farmacia puede ofrecer lo mismo con tu nombre.')],
  'cashback en cada compra (por ejemplo 3%), con saldo visible en el celular y aviso cuando tiene saldo por usar',
  [('¿Cómo compite una farmacia independiente con las cadenas?', 'Con trato personal y un programa de lealtad propio (puntos o cashback) que premie cada compra, igual que el monedero de las cadenas.')]),
 ('florerias', 'florerías', 'tu florería', 'cliente', 4, '14 de febrero, 10 de mayo, Día de Muertos, Navidad y aniversarios',
  [('Preventa de fechas fuertes', 'Abre pedidos para el 14 de febrero y el 10 de mayo con semanas de anticipación: ordenas tu compra de flor y aseguras ventas.'),
   ('Catálogo por WhatsApp', 'Fotos claras con precio facilitan el pedido de quien no puede ir a la tienda.'),
   ('Suscripción de flores', 'Oficinas, restaurantes y clientes frecuentes pueden recibir un arreglo cada semana o cada mes.'),
   ('Recordatorio de fechas', 'Quien compró para un aniversario volverá a necesitarlo el próximo año. Avísale antes.'),
   ('Alianzas con eventos', 'Salones de fiestas, organizadores de bodas y funerarias recomiendan florerías de confianza.')],
  'cashback en cada arreglo (por ejemplo 5%), con avisos antes del 14 de febrero y el 10 de mayo',
  [('¿Cuándo debo anunciar el 10 de mayo?', 'Dos o tres semanas antes, a tus clientes de años anteriores, para que aparten su arreglo antes de buscar en otro lado.')]),
 ('spas', 'spas y centros de masajes', 'tu spa', 'cliente', 5, 'Día de las Madres, San Valentín, Navidad y cumpleaños',
  [('Paquetes de sesiones', 'Vender 5 sesiones por adelantado asegura que el cliente regrese y te da flujo de efectivo.'),
   ('Tarjetas de regalo', 'Un masaje es uno de los regalos favoritos en Día de las Madres y Navidad. Véndelos como tarjeta de regalo.'),
   ('Membresía mensual', 'Un masaje incluido al mes con precio especial convierte una visita ocasional en un hábito.'),
   ('Reseñas después de la sesión', 'Quien sale relajado es el mejor momento para pedir una reseña en Google.'),
   ('Recordatorio de la siguiente cita', 'Un aviso a las 4 semanas de la última sesión trae de vuelta a quien se le olvidó agendar.')],
  'sellos por sesión («6 sesiones = 1 gratis»), paquetes o membresía en la tarjeta y recordatorio de la siguiente cita',
  [('¿Paquetes o membresía para un spa?', 'Paquetes si tus clientes vienen de forma irregular; membresía mensual si quieres que vengan cada mes. Con Retenia puedes tener ambos.')]),
 ('escuelas-y-academias', 'escuelas y academias', 'tu academia', 'alumno', 6, 'inscripciones de enero y agosto, vacaciones de verano y fin de cursos',
  [('Clase muestra gratis', 'Quitar el riesgo de la primera clase es la forma más fácil de convertir a un interesado en alumno.'),
   ('Presentaciones y recitales', 'Un recital de música o una muestra de baile trae a familias completas que se convierten en nuevos alumnos.'),
   ('Cursos de verano', 'Llenan los meses en que bajan las inscripciones y dejan alumnos para el siguiente ciclo.'),
   ('Alumnos que traen alumnos', 'El mejor alumno nuevo viene recomendado por uno actual. Prémialo.'),
   ('Evitar bajas', 'Detectar a quien dejó de venir y escribirle a tiempo cuesta menos que conseguir un alumno nuevo.')],
  'paquetes de clases o membresía mensual en el celular del alumno, tarjeta de referidos y aviso a quien deja de venir',
  [('¿Cómo evito que los alumnos abandonen?', 'Detecta a quien lleva 2 semanas sin venir y escríbele. Una tarjeta digital te muestra quién dejó de asistir.')]),
 ('carnicerias', 'carnicerías', 'tu carnicería', 'cliente', 7, 'temporada de carne asada, quincenas, fiestas patrias y fin de año',
  [('Paquetes para asar', 'Un paquete armado (arrachera, chorizo, cebollitas) facilita la compra y sube el ticket.'),
   ('Pedidos por WhatsApp', 'Muchos clientes prefieren pedir y pasar a recoger ya listo.'),
   ('Cortes de temporada', 'En fiestas patrias y fin de año, anuncia con anticipación los cortes especiales.'),
   ('Asesoría de cortes', 'Recomendar el corte ideal para cada platillo es algo que el súper no ofrece.'),
   ('Premiar la compra semanal', 'Tus mejores clientes compran cada semana: dales una razón para no cambiarse al súper.')],
  'puntos o cashback por monto (por ejemplo 3%), con avisos de paquetes para asar el fin de semana',
  [('¿Qué promoción funciona en una carnicería?', 'Paquetes para asar el fin de semana y un programa de puntos o cashback que premie la compra de cada semana.')]),
 ('ferreterias', 'ferreterías y tlapalerías', 'tu ferretería', 'cliente', 1, 'temporada de lluvias (impermeabilizante), fin de año y regreso de vacaciones',
  [('Cuidar a los maestros', 'Plomeros, electricistas y albañiles compran muchas veces al mes y recomiendan dónde comprar a sus clientes.'),
   ('Asesoría en mostrador', 'Saber qué pieza necesita alguien es la ventaja de la ferretería de barrio sobre las grandes tiendas.'),
   ('Temporadas', 'Antes de lluvias, impermeabilizante; en fin de año, pintura. Anuncia con anticipación.'),
   ('Pedidos por WhatsApp', 'Un maestro en obra agradece pedir por mensaje y pasar a recoger.'),
   ('Crédito y saldo', 'Un saldo a favor por compras anteriores es una razón poderosa para regresar.')],
  'cashback por compra (por ejemplo 2%) y una tarjeta especial para maestros con más beneficios',
  [('¿Cómo fidelizo a los maestros que me compran?', 'Con una tarjeta propia para ellos que les dé más cashback y mensajes solo para ellos.')]),
 ('papelerias', 'papelerías', 'tu papelería', 'cliente', 2, 'regreso a clases, fin de cursos, Día del Niño y temporada de proyectos escolares',
  [('Listas de útiles armadas', 'Recibir la lista y entregarla completa ahorra tiempo a los papás en regreso a clases.'),
   ('Copias e impresiones', 'Son compras pequeñas pero frecuentes: lo que trae al estudiante cada semana.'),
   ('Pedidos por WhatsApp', 'Mandar el archivo y recoger la impresión ya lista ahorra filas.'),
   ('Alianzas con escuelas cercanas', 'Una escuela puede recomendar tu papelería para sus listas de útiles.'),
   ('Temporadas escolares', 'Proyectos, maquetas y fin de cursos: anuncia lo que se va a necesitar.')],
  'sellos por compra («10 compras = un cuaderno») y puntos dobles en listas de útiles',
  [('¿Cómo vendo más en regreso a clases?', 'Avisa a tus clientes antes que nadie, ofrece armar la lista completa y dales puntos dobles en esa compra.')]),
 ('abarrotes', 'tiendas de abarrotes', 'tu tienda', 'cliente', 3, 'quincenas, fines de semana, partidos y temporada de calor',
  [('Surtido de lo que más se pide', 'Que nunca falte lo básico: el cliente que no encuentra algo se va a otra tienda y puede no volver.'),
   ('Servicio a domicilio por WhatsApp', 'Tus vecinos agradecen pedir sin salir de casa.'),
   ('Combos de fin de semana', 'Botana + refresco + hielo para el partido o la reunión.'),
   ('Trato de vecino', 'Conocer a tus clientes por su nombre es algo que la tienda de cadena no puede copiar.'),
   ('Monedero propio', 'Las tiendas de cadena premian cada compra. Tu tienda puede hacer lo mismo con tu nombre.')],
  'cashback en cada compra (por ejemplo 2%), con avisos de ofertas a tus vecinos',
  [('¿Cómo compite una tienda de abarrotes con las de cadena?', 'Con trato personal, servicio a domicilio y un programa de lealtad propio que premie cada compra.')]),
]


def post(slug, plural, tu, cli, cover, fechas, estr, idea, extra):
    titulo = plural[0].upper() + plural[1:]
    steps = ''.join(f'<div class="rx-step"><b>{i}</b><p><b>{t}.</b> {d}</p></div>' for i, (t, d) in enumerate(estr, 1))
    n = len(estr) + 1
    return {
        'slug': f'estrategias-de-marketing-para-{slug}',
        'cover': cover,
        'title': f'Estrategias de marketing para {plural}: {n} ideas y la que más clientes trae de vuelta',
        'short_title': f'Marketing para {plural}',
        'description': f'{n} estrategias de marketing para {plural} en México, cuáles cuestan más y cuáles traen al {cli} de vuelta. Por qué un programa de lealtad rinde más que los anuncios, los volantes o bajar precios.',
        'date': '2026-12-28',
        'audience': 'negocios',
        'answer': f'Las mejores estrategias de marketing para {plural} combinan atraer clientes nuevos con hacer que regresen. De todas, la que más rinde es un programa de lealtad, porque trabaja con quien ya te compró: conseguir un {cli} nuevo cuesta de 5 a 25 veces más que conservarlo (Harvard Business Review) y el 83% de los consumidores en México prefiere comprar donde hay programa de lealtad (EY 2025).',
        'body': STYLE + f'''
<p>Casi todo el marketing de {plural} se gasta en conseguir gente nueva: anuncios, volantes, promociones. Pero el {cli} que más vale es el que ya te conoce y puede regresar la próxima semana. Estas son {n} estrategias que funcionan, ordenadas de la que atrae a la que retiene.</p>

<h2>{len(estr)} estrategias que funcionan en {plural}</h2>
{steps}
<h2>{n}. La que más rinde: un programa de lealtad</h2>
<p>Las estrategias de arriba atraen o mejoran la experiencia, pero ninguna asegura que el {cli} regrese. Un programa de lealtad sí: le da una razón concreta para volver (un premio que se acerca) y te deja recordárselo en su celular. Para {tu} funciona bien: <b>{idea}</b>.</p>
{DATA}
''' + mid(f'Crea la tarjeta de lealtad de {tu} hoy, sin app.', REGISTRO, 'Crear mi tarjeta gratis') + f'''
<h2>Comparación: qué estrategia trae al {cli} de vuelta</h2>
<table>
<tr><th>Estrategia</th><th>Costo</th><th>¿Hace que regresen?</th></tr>
<tr><td>Anuncios en redes</td><td>Pagas cada vez</td><td>Poco: llegan a desconocidos</td></tr>
<tr><td>Volantes y lonas</td><td>Pagas cada vez</td><td>No</td></tr>
<tr><td>Bajar precios</td><td>Pierdes margen</td><td>No: se van con quien baje más</td></tr>
<tr><td>Publicar en redes</td><td>Tu tiempo</td><td>Poco: el algoritmo decide quién lo ve</td></tr>
<tr><td><b>Programa de lealtad</b></td><td>Desde $5 al día</td><td><b>Sí: premio + aviso en su celular</b></td></tr>
</table>

<h2>Fechas clave para {plural}</h2>
<p>Planea tus mensajes alrededor de {fechas}. Con una tarjeta en el Wallet, el aviso llega directo al celular de quien ya te compró, sin pagar anuncios. Más ideas en el <a href="/blog/calendario-de-promociones-para-negocios-en-mexico">calendario de promociones</a>.</p>

<h2>Cómo empezar esta semana</h2>
<ol>
<li>Define el premio: que se alcance pronto (de 6 a 10 visitas, o un porcentaje de cashback).</li>
<li>Pon un QR en el mostrador: tu {cli} se registra con su nombre y WhatsApp y guarda la tarjeta en Apple o Google Wallet.</li>
<li>Programa tres avisos: bienvenida, «te falta poco» y «te extrañamos».</li>
</ol>
<p>Ve ejemplos de premios y mensajes para tu giro en <a href="/{slug}">programa de lealtad para {plural}</a>.</p>
''',
        'faq': [
            (f'¿Cuál es la mejor estrategia de marketing para {plural}?', f'La que hace que el {cli} regrese: un programa de lealtad. Atraer clientes nuevos con anuncios cuesta más y no asegura que vuelvan.'),
            *extra,
            ('¿Un programa de lealtad es mejor que bajar precios?', 'Sí. Bajar precios reduce tu margen y atrae a quien busca lo más barato; un programa de lealtad premia a quien ya te compra y le da una razón para volver.'),
            (f'¿Cuánto cuesta un programa de lealtad para {plural}?', 'Con Retenia, desde $5 pesos al día con el plan Inicio (pago anual, más IVA) y 14 días de prueba gratis.'),
        ],
    }


POSTS_9 = [post(*g) for g in G]
