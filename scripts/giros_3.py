"""Tercera tanda de landings por giro (28-dic-2026). Mismas reglas que giros.py: nada que la plataforma no haga hoy,
precio «desde $5 pesos al día», funciones que no vienen en todos los planes «según tu plan». img None = sin foto.
Se eligieron giros que no compiten con páginas existentes (pastelerías ya va en /panaderias, talleres en /refaccionarias,
estéticas caninas en /veterinarias, estudios de yoga en /gimnasios).
"""
from giros_2 import APP, PRECIO

def faq(precio_de, extra):
    return [*extra, ('¿Mis clientes tienen que descargar una app?', APP), (f'¿Cuánto cuesta para {precio_de}?', PRECIO)]

GIROS_3 = [
    {
        'slug': 'bares-y-cervecerias', 'name': 'Bares y cervecerías', 'img': None,
        'title': 'Programa de lealtad para bares y cervecerías | Retenia',
        'h1': 'Programa de lealtad para bares y cervecerías',
        'description': 'Tarjeta de sellos, puntos o membresía para bares y cervecerías en Apple y Google Wallet: premia a tus clientes frecuentes y llénate los días flojos con avisos al celular. Desde $5 pesos al día.',
        'answer': 'Con Retenia tu bar o cervecería tiene una <strong>tarjeta de lealtad digital</strong> en Apple Wallet o Google Wallet: tus clientes se registran con un QR en la mesa o la barra, suman en cada visita o consumo y reciben avisos de tus noches especiales, su cumpleaños o cuando están cerca de su premio.',
        'why': [
            ('Los días flojos se llenan', 'Manda un aviso el martes o miércoles («hoy tu sello cuenta doble») a quienes ya te conocen, en vez de pagar publicidad para desconocidos.'),
            ('El cumpleaños trae a la mesa completa', 'Un regalo de cumpleaños hace que el festejo sea en tu bar: llega uno con la tarjeta y llegan sus amigos.'),
            ('Sabes quién es tu cliente de cada semana', 'Ves quién viene seguido, quién dejó de venir y a quién le falta poco para su premio, sin libretas ni tarjetas de papel que se pierden.'),
        ],
        'ideas': [
            '10 visitas = una cubeta o una ronda de cortesía',
            'Botana de cortesía al registrarse',
            'Sello doble los días más flojos de la semana',
            'Membresía mensual con beneficios para clientes frecuentes',
            'Invita a un amigo: los dos ganan un sello',
        ],
        'messages': [
            ('Bienvenida', '¡Ya tienes tu tarjeta de La Cervecería del Barrio! Junta 10 visitas y la ronda va por nuestra cuenta.'),
            ('Noche especial', 'Hoy hay partido en pantalla grande y tu sello cuenta doble. ¿Te apartamos mesa?'),
            ('Cumpleaños', '¡Feliz cumpleaños! Festeja con nosotros esta semana y tu primera ronda es de regalo.'),
        ],
        'faq': faq('un bar', [
            ('¿Sellos o puntos para un bar?', 'Sellos por visita si quieres algo simple («10 visitas = una ronda»); puntos por monto si el consumo varía mucho entre clientes.'),
            ('¿Puedo avisar de partidos, música en vivo o promociones?', 'Sí, mandas un mensaje a todos tus clientes o solo a un grupo y les llega al celular en su tarjeta.'),
        ]),
    },
    {
        'slug': 'pizzerias', 'name': 'Pizzerías', 'img': None,
        'title': 'Tarjeta de lealtad para pizzerías | Retenia',
        'h1': 'Tarjeta de lealtad digital para tu pizzería',
        'description': 'Tarjeta de sellos o puntos para pizzerías en Apple y Google Wallet: premia cada pedido en mostrador o a domicilio y trae de vuelta a quien dejó de pedir. Desde $5 pesos al día.',
        'answer': 'Retenia le da a tu pizzería una <strong>tarjeta de lealtad digital</strong> que tus clientes guardan en Apple Wallet o Google Wallet: cada pedido suma un sello o puntos y, cuando alguien deja de pedir, le llega un aviso para regresar. Sin app y sin tarjetas de papel.',
        'why': [
            ('Pedido directo, no por app de terceros', 'Un cliente con tu tarjeta tiene una razón para pedirte directo (y no pagar comisión a una plataforma de entregas).'),
            ('La pizza del viernes se vuelve costumbre', 'Un aviso el viernes en la tarde a quienes ya te piden («tu sello cuenta doble hoy») es más barato que cualquier anuncio.'),
            ('Funciona en mostrador y a domicilio', 'Escaneas la tarjeta en caja o buscas al cliente por su teléfono y sumas su pedido.'),
        ],
        'ideas': [
            '8 pizzas = 1 pizza gratis',
            'Refresco o postre de cortesía al registrarse',
            'Sello doble entre semana',
            'Pizza mediana gratis en su cumpleaños',
            'Invita a un amigo: los dos ganan un sello',
        ],
        'messages': [
            ('Bienvenida', '¡Ya tienes tu tarjeta de Pizzería Don Toño! Junta 8 pizzas y la novena es gratis.'),
            ('Viernes', '¿Pizza hoy? Tu sello cuenta doble todo el viernes.'),
            ('Te extrañamos', 'Hace un mes que no pides. Esta semana te regalamos un postre con tu pizza.'),
        ],
        'faq': faq('una pizzería', [
            ('¿Sirve para pedidos a domicilio?', 'Sí. Puedes sumar el pedido buscando al cliente por su teléfono, sin tener que escanear la tarjeta.'),
            ('¿Puedo conectarla con mi sistema de pedidos?', 'Sí, con la API de Retenia cada venta puede sumar sola a la tarjeta del cliente. La documentación está en retenia.mx/developers.'),
        ]),
    },
    {
        'slug': 'farmacias', 'name': 'Farmacias', 'img': None,
        'title': 'Programa de lealtad para farmacias independientes | Retenia',
        'h1': 'Programa de lealtad para farmacias independientes',
        'description': 'Tarjeta de puntos o cashback para farmacias independientes en Apple y Google Wallet: premia cada compra, avisa cuando toca resurtir y compite con las cadenas. Desde $5 pesos al día.',
        'answer': 'Con Retenia tu farmacia tiene una <strong>tarjeta de lealtad digital</strong> de puntos o cashback en Apple Wallet o Google Wallet: tus clientes acumulan en cada compra, ven su saldo en el celular y reciben avisos para volver. Es la forma de competir con el monedero de las grandes cadenas.',
        'why': [
            ('Competir con el monedero de las cadenas', 'Las cadenas grandes premian cada compra. Con Retenia tu farmacia de barrio ofrece lo mismo, con tu nombre y tus reglas.'),
            ('Compras que se repiten', 'Hay clientes que vuelven cada mes por lo mismo. Un aviso a tiempo hace que regresen contigo y no con la farmacia de enfrente.'),
            ('Saldo que se ve en el celular', 'Con cashback tu cliente ve en su Wallet cuántos pesos tiene para su siguiente compra.'),
        ],
        'ideas': [
            '3% de cashback en cada compra',
            'Puntos dobles en productos de cuidado personal',
            'Cupón de bienvenida al registrarse',
            'Regalo en su cumpleaños',
            'Aviso mensual para quienes compran cada mes',
        ],
        'messages': [
            ('Bienvenida', '¡Ya tienes tu tarjeta de Farmacia San Rafael! Cada compra te regresa 3% para la siguiente.'),
            ('Saldo', 'Tienes $85 de saldo en tu tarjeta. Úsalo en tu próxima compra.'),
            ('Te extrañamos', 'Hace tiempo que no te vemos. Esta semana tu cashback es doble.'),
        ],
        'faq': faq('una farmacia', [
            ('¿Puntos o cashback para una farmacia?', 'Cashback es el más fácil de entender: tu cliente ve un saldo en pesos. Puntos si prefieres un catálogo de premios.'),
            ('¿Puedo tener varias sucursales?', 'Sí, según tu plan puedes registrar tus sucursales y ver en cuál compra cada cliente.'),
        ]),
    },
    {
        'slug': 'florerias', 'name': 'Florerías', 'img': None,
        'title': 'Programa de lealtad para florerías | Retenia',
        'h1': 'Programa de lealtad para florerías',
        'description': 'Tarjeta de puntos o cashback para florerías en Apple y Google Wallet: recuerda a tus clientes las fechas importantes y premia cada arreglo. Desde $5 pesos al día.',
        'answer': 'Retenia le da a tu florería una <strong>tarjeta de lealtad digital</strong> en Apple Wallet o Google Wallet: tus clientes acumulan puntos o cashback en cada arreglo y les llegan avisos antes del 14 de febrero, el 10 de mayo y su propio cumpleaños.',
        'why': [
            ('Las fechas fuertes se anuncian solas', 'Antes del 14 de febrero o el 10 de mayo mandas un aviso a todos tus clientes y llegan pedidos antes de que busquen en otro lado.'),
            ('Un cliente de flores compra varias veces al año', 'Aniversarios, cumpleaños, condolencias: con la tarjeta, cada ocasión vuelve a ser contigo.'),
            ('Saldo que invita a regresar', 'Con cashback tu cliente sabe que tiene pesos guardados para su siguiente arreglo.'),
        ],
        'ideas': [
            '5% de cashback en cada arreglo',
            'Puntos dobles en pedidos anticipados del 14 de febrero',
            'Ramo pequeño de regalo en su cumpleaños',
            'Cupón de bienvenida al registrarse',
            'Invita a un amigo: los dos ganan saldo',
        ],
        'messages': [
            ('Bienvenida', '¡Ya tienes tu tarjeta de Florería Margarita! Cada arreglo te regresa 5% para el siguiente.'),
            ('Fecha especial', 'Faltan 10 días para el 10 de mayo. Aparta tu arreglo hoy y tus puntos cuentan doble.'),
            ('Saldo', 'Tienes $120 de saldo para tu próximo arreglo.'),
        ],
        'faq': faq('una florería', [
            ('¿Puedo mandar avisos antes del 14 de febrero y el 10 de mayo?', 'Sí. Programas el mensaje con anticipación y les llega a tus clientes al celular en su tarjeta.'),
            ('¿Sirve si vendo por WhatsApp?', 'Sí. Buscas al cliente por su teléfono y le sumas la compra aunque no venga a la tienda.'),
        ]),
    },
    {
        'slug': 'spas', 'name': 'Spas y masajes', 'img': None,
        'title': 'Programa de lealtad para spas y centros de masajes | Retenia',
        'h1': 'Programa de lealtad para spas y centros de masajes',
        'description': 'Tarjeta de sellos, membresía o paquetes para spas y centros de masajes en Apple y Google Wallet: premia cada sesión y recuerda a tus clientes que les toca su siguiente cita. Desde $5 pesos al día.',
        'answer': 'Con Retenia tu spa tiene una <strong>tarjeta de lealtad digital</strong> en Apple Wallet o Google Wallet: sellos por sesión, membresía mensual o paquetes de sesiones, con avisos para que tus clientes regresen y agenden su siguiente visita.',
        'why': [
            ('El bienestar es un hábito', 'Quien viene una vez al mes es tu mejor cliente. La tarjeta le recuerda volver antes de que se le olvide.'),
            ('Membresías y paquetes en el celular', 'Tus clientes ven cuántas sesiones les quedan o hasta cuándo es su membresía, en su Wallet.'),
            ('Reseñas después de la sesión', 'Según tu plan, después de la visita le puedes pedir una reseña en Google a quien salió contento.'),
        ],
        'ideas': [
            '6 sesiones = 1 masaje gratis',
            'Paquete de 5 sesiones con precio especial',
            'Membresía mensual con un masaje incluido',
            'Tratamiento de regalo en su cumpleaños',
            'Invita a un amigo: los dos ganan un sello',
        ],
        'messages': [
            ('Bienvenida', '¡Ya tienes tu tarjeta de Spa Alma! Junta 6 sesiones y la séptima es de regalo.'),
            ('Te toca', 'Hace un mes de tu último masaje. ¿Agendamos el siguiente?'),
            ('Cumpleaños', '¡Feliz cumpleaños! Te regalamos un tratamiento facial este mes.'),
        ],
        'faq': faq('un spa', [
            ('¿Puedo vender paquetes de sesiones?', 'Sí. Con la tarjeta de membresía o de paquetes tu cliente ve en su celular cuántas sesiones le quedan.'),
            ('¿Puedo agendar citas?', 'Sí, Retenia tiene agenda de citas según tu plan. Más información en retenia.mx/agenda-de-citas.'),
        ]),
    },
    {
        'slug': 'escuelas-y-academias', 'name': 'Escuelas y academias', 'img': None,
        'title': 'Programa de lealtad para escuelas y academias de clases | Retenia',
        'h1': 'Programa de lealtad para escuelas y academias',
        'description': 'Tarjeta de membresía, paquetes de clases o referidos para academias de idiomas, música, baile y regularización en Apple y Google Wallet. Desde $5 pesos al día.',
        'answer': 'Retenia le da a tu academia una <strong>tarjeta digital</strong> en Apple Wallet o Google Wallet para tus alumnos: membresía mensual, paquetes de clases o tarjeta de referidos, con avisos de renovación y recordatorios para que no dejen de venir.',
        'why': [
            ('Que no abandonen a la mitad', 'Ves quién dejó de venir y le mandas un aviso antes de que se dé de baja.'),
            ('Renovaciones sin perseguir a nadie', 'Tus alumnos ven en su Wallet hasta cuándo es su mensualidad o cuántas clases les quedan.'),
            ('Los alumnos traen alumnos', 'Con la tarjeta de referidos, quien invita a un amigo gana un beneficio cuando su amigo se inscribe.'),
        ],
        'ideas': [
            'Paquete de 8 clases con fecha de vencimiento',
            'Membresía mensual con renovación',
            'Invita a un amigo: una clase gratis para los dos',
            'Clase muestra gratis al registrarse',
            'Aviso a quien lleva 2 semanas sin venir',
        ],
        'messages': [
            ('Bienvenida', '¡Bienvenido a Academia Do Re Mi! Te quedan 8 clases en tu paquete.'),
            ('Renovación', 'Tu mensualidad vence el viernes. Renueva en recepción y sigue con tu grupo.'),
            ('Te extrañamos', 'Hace 2 semanas que no vienes a clase. Tu grupo te espera el jueves.'),
        ],
        'faq': faq('una academia', [
            ('¿Sirve para academias de idiomas, música o baile?', 'Sí. Funciona para cualquier academia que venda mensualidades o paquetes de clases.'),
            ('¿Puedo cobrar la mensualidad?', 'Según tu plan, puedes cobrar membresías con Mercado Pago y la tarjeta se renueva sola al pagar.'),
        ]),
    },
    {
        'slug': 'carnicerias', 'name': 'Carnicerías', 'img': None,
        'title': 'Tarjeta de lealtad para carnicerías | Retenia',
        'h1': 'Tarjeta de lealtad digital para tu carnicería',
        'description': 'Tarjeta de puntos o cashback para carnicerías y pollerías en Apple y Google Wallet: premia cada compra y avisa de tus ofertas de fin de semana. Desde $5 pesos al día.',
        'answer': 'Con Retenia tu carnicería tiene una <strong>tarjeta de lealtad digital</strong> en Apple Wallet o Google Wallet: tus clientes acumulan puntos o cashback en cada compra y les llegan avisos de tus ofertas del fin de semana o de la temporada de carne asada.',
        'why': [
            ('La compra de cada semana', 'Tus clientes compran seguido. Una tarjeta les da una razón para no cambiarse al súper.'),
            ('Ofertas que llegan al celular', 'El viernes avisas «paquete para asar con precio especial» y llegan el sábado temprano.'),
            ('Premia según cuánto compran', 'Con puntos o cashback por monto, quien más compra más gana.'),
        ],
        'ideas': [
            '3% de cashback en cada compra',
            'Puntos dobles los martes',
            'Kilo de regalo al juntar 1,000 puntos',
            'Aviso de paquetes para asar el fin de semana',
            'Regalo en su cumpleaños',
        ],
        'messages': [
            ('Bienvenida', '¡Ya tienes tu tarjeta de Carnicería La Res! Cada compra te regresa 3%.'),
            ('Fin de semana', 'Este sábado: paquete para asar con precio especial y tus puntos cuentan doble.'),
            ('Saldo', 'Tienes $60 de saldo para tu próxima compra.'),
        ],
        'faq': faq('una carnicería', [
            ('¿Puntos por monto o sellos por visita?', 'Por monto (puntos o cashback) funciona mejor porque las compras varían mucho entre clientes.'),
            ('¿Sirve para pollerías y salchichonerías?', 'Sí, funciona igual para cualquier negocio de compras frecuentes.'),
        ]),
    },
    {
        'slug': 'ferreterias', 'name': 'Ferreterías', 'img': None,
        'title': 'Programa de lealtad para ferreterías y tlapalerías | Retenia',
        'h1': 'Programa de lealtad para ferreterías y tlapalerías',
        'description': 'Tarjeta de puntos o cashback para ferreterías, tlapalerías y materiales en Apple y Google Wallet: premia a tus maestros y clientes frecuentes. Desde $5 pesos al día.',
        'answer': 'Retenia le da a tu ferretería una <strong>tarjeta de lealtad digital</strong> en Apple Wallet o Google Wallet: tus clientes (y los maestros que te compran cada semana) acumulan puntos o cashback en cada compra y ven su saldo en el celular.',
        'why': [
            ('Premia a los maestros que te compran diario', 'Plomeros, electricistas y albañiles compran muchas veces al mes. Con la tarjeta tienen una razón para comprarte siempre a ti.'),
            ('Compite con las grandes tiendas', 'Tu ferretería de barrio ofrece un programa de lealtad propio, con tu nombre.'),
            ('Saldo en pesos', 'Con cashback tu cliente ve cuánto ha ahorrado y lo usa en su siguiente compra.'),
        ],
        'ideas': [
            '2% de cashback en cada compra',
            'Nivel especial para maestros y contratistas',
            'Puntos dobles en temporada de lluvias',
            'Cupón de bienvenida al registrarse',
            'Regalo en su cumpleaños',
        ],
        'messages': [
            ('Bienvenida', '¡Ya tienes tu tarjeta de Ferretería El Tornillo! Cada compra te regresa 2%.'),
            ('Saldo', 'Tienes $150 de saldo para tu próxima compra.'),
            ('Temporada', 'Llegaron las lluvias: impermeabilizante con puntos dobles toda la semana.'),
        ],
        'faq': faq('una ferretería', [
            ('¿Puedo premiar distinto a los maestros?', 'Sí, puedes darles una tarjeta propia con más cashback o mandarles mensajes solo a ellos.'),
            ('¿Funciona con mi punto de venta?', 'Sí, con la API de Retenia cada venta puede sumar sola a la tarjeta del cliente.'),
        ]),
    },
    {
        'slug': 'papelerias', 'name': 'Papelerías', 'img': None,
        'title': 'Tarjeta de lealtad para papelerías | Retenia',
        'h1': 'Tarjeta de lealtad digital para tu papelería',
        'description': 'Tarjeta de sellos, puntos o cashback para papelerías y centros de copiado en Apple y Google Wallet: premia cada compra y avisa del regreso a clases. Desde $5 pesos al día.',
        'answer': 'Con Retenia tu papelería tiene una <strong>tarjeta de lealtad digital</strong> en Apple Wallet o Google Wallet: sellos por compra o puntos por monto, con avisos del regreso a clases para que las listas de útiles se compren contigo.',
        'why': [
            ('El regreso a clases es tuyo', 'Antes de agosto avisas a todos tus clientes y las listas de útiles llegan contigo y no al súper.'),
            ('Copias e impresiones todo el año', 'Estudiantes y oficinas vuelven cada semana. Un sello por compra les da una razón para elegirte.'),
            ('Rápido en mostrador', 'Escaneas la tarjeta con el celular y se suma en un segundo.'),
        ],
        'ideas': [
            '10 compras = un cuaderno gratis',
            'Puntos dobles en listas de útiles de regreso a clases',
            '50 copias gratis al juntar sellos',
            'Cupón de bienvenida al registrarse',
            'Invita a un amigo: los dos ganan un sello',
        ],
        'messages': [
            ('Bienvenida', '¡Ya tienes tu tarjeta de Papelería La Escolar! Junta 10 compras y gana un cuaderno.'),
            ('Regreso a clases', '¿Ya tienes la lista de útiles? Tráela esta semana y tus puntos cuentan doble.'),
            ('Te falta poco', 'Te falta 1 compra para tu premio.'),
        ],
        'faq': faq('una papelería', [
            ('¿Sellos o puntos para una papelería?', 'Sellos para compras chicas y frecuentes (copias, impresiones); puntos o cashback si las compras varían mucho, como en regreso a clases.'),
            ('¿Puedo avisar del regreso a clases?', 'Sí, programas el mensaje y les llega a tus clientes al celular.'),
        ]),
    },
    {
        'slug': 'abarrotes', 'name': 'Tiendas de abarrotes', 'img': None,
        'title': 'Tarjeta de lealtad para tiendas de abarrotes | Retenia',
        'h1': 'Tarjeta de lealtad digital para tu tienda de abarrotes',
        'description': 'Tarjeta de puntos o cashback para tiendas de abarrotes y misceláneas en Apple y Google Wallet: premia a tus clientes de todos los días y compite con las tiendas de cadena. Desde $5 pesos al día.',
        'answer': 'Retenia le da a tu tienda de abarrotes una <strong>tarjeta de lealtad digital</strong> en Apple Wallet o Google Wallet: tus vecinos acumulan puntos o cashback en cada compra y lo ven en su celular. Así compites con el monedero de las tiendas de cadena.',
        'why': [
            ('Tus vecinos te compran todos los días', 'Una tarjeta convierte esas compras diarias en una razón para no ir a la tienda de cadena.'),
            ('Sin terminal ni computadora', 'Sumas la compra escaneando la tarjeta con tu celular.'),
            ('Avisos de ofertas a tu colonia', 'Mandas un mensaje con la oferta del día y les llega al celular a tus clientes.'),
        ],
        'ideas': [
            '2% de cashback en cada compra',
            'Puntos dobles los días más flojos',
            'Refresco de regalo al juntar 500 puntos',
            'Cupón de bienvenida al registrarse',
            'Regalo en su cumpleaños',
        ],
        'messages': [
            ('Bienvenida', '¡Ya tienes tu tarjeta de Abarrotes Doña Mary! Cada compra te regresa 2%.'),
            ('Oferta', 'Hoy: puntos dobles en toda la tienda.'),
            ('Saldo', 'Tienes $40 de saldo para tu próxima compra.'),
        ],
        'faq': faq('una tienda de abarrotes', [
            ('¿Vale la pena para una tienda chica?', 'Sí. Cuesta desde $5 pesos al día y no necesitas computadora: todo se hace desde tu celular.'),
            ('¿Sirve para misceláneas y minisúpers?', 'Sí, funciona igual para cualquier tienda de compras diarias.'),
        ]),
    },
]
