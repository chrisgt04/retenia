"""Páginas de funciones de retenia.mx (/menu-digital, /agenda-de-citas, /tarjeta-de-suscripcion). Las arma build_funciones.py.

Reglas: solo lo que la plataforma hace hoy (diciembre 2026); precio = «desde $5 pesos al día» (plan Inicio, pago anual,
más IVA) y estas funciones vienen incluidas en todos los planes de Retenia; el cobro en línea es con el Mercado Pago o
Clip del propio negocio (el dinero le llega directo) y el cobro mensual automático solo con Mercado Pago.
"""

FUNCIONES = [
    {
        'slug': 'menu-digital',
        'name': 'Menú digital',
        'img': 2,
        'title': 'Menú digital con pedidos por WhatsApp para restaurantes | Retenia',
        'h1': 'Menú digital con pedidos por WhatsApp, incluido en tu plan',
        'description': 'Menú digital para restaurantes, cafeterías y fondas: tus clientes eligen, personalizan y te mandan el pedido por WhatsApp con folio. Cobra con Mercado Pago o Clip. Incluido desde $5 pesos al día.',
        'answer': 'Con el <strong>menú digital de Retenia</strong> tus clientes ven tus productos con foto y precio, eligen tamaño y extras, y te mandan el pedido <strong>directo a tu WhatsApp</strong>, ya armado y con folio. Cobras en efectivo, por transferencia o con tu liga de Mercado Pago o Clip, y cada pedido queda guardado en el historial del cliente. Viene incluido en tu plan, sin comisión por pedido.',
        'features': [
            ('Pedidos completos por WhatsApp', 'El cliente arma su pedido (tamaño, salsa, extras y notas) y te llega a tu WhatsApp con folio, total y forma de pago.'),
            ('A domicilio o para recoger', 'Tú eliges cómo entregas; el cliente pone su dirección o la hora en que pasa.'),
            ('Cobra como quieras', 'Efectivo, transferencia con tus datos o tu liga de cobro de Mercado Pago o Clip.'),
            ('Personalizaciones una sola vez', 'Creas tus salsas, términos o extras una vez y los usas en todo el menú. ¿Se acabó algo? Lo marcas agotado y se quita de todos lados.'),
            ('Pedidos en tu panel', 'Los ves en una lista: nuevo, preparando, listo y entregado.'),
            ('El cliente queda guardado', 'Cada pedido se liga al cliente por su WhatsApp, aunque todavía no tenga tarjeta de lealtad.'),
        ],
        'steps': [
            ('Da de alta tus productos', 'Nombre, foto, precio y tamaños. Agrupa por categorías: entradas, bebidas, postres.'),
            ('Activa tu menú', 'Pon tu WhatsApp, cómo entregas y cómo cobras. Te damos tu liga para compartir.'),
            ('Recibe pedidos', 'Comparte la liga en redes, en tu perfil de Google o en un QR en la mesa: los pedidos te llegan por WhatsApp.'),
        ],
        'giros': [('restaurantes', 'Restaurantes'), ('cafeterias', 'Cafeterías')],
        'faq': [
            ('¿Cobran comisión por cada pedido?', 'No. El menú digital viene incluido en tu plan de Retenia: no hay comisión por pedido como en las apps de reparto.'),
            ('¿Necesito WhatsApp Business?', 'No es obligatorio: el pedido llega al número de WhatsApp que pongas. Con WhatsApp Business puedes contestar más rápido con respuestas guardadas.'),
            ('¿Puedo cobrar en línea?', 'Sí. Al terminar su pedido, el cliente ve tu liga de Mercado Pago o Clip para pagar; también puedes aceptar efectivo y transferencia.'),
            ('¿Sirve para estéticas o gimnasios?', 'Sí. Al elegir tu tipo de negocio, el menú se vuelve lista de servicios con agenda de citas (estéticas, barberías, spas) o de planes con inscripción (gimnasios, pilates).'),
            ('¿Cuánto cuesta?', 'Viene incluido en tu plan de Retenia, desde $5 pesos al día con el plan Inicio (pago anual, más IVA), con prueba gratis.'),
        ],
    },
    {
        'slug': 'agenda-de-citas',
        'name': 'Agenda de citas',
        'img': 3,
        'title': 'Agenda de citas en línea para estéticas y barberías | Retenia',
        'h1': 'Agenda de citas en línea para estéticas, barberías y spas',
        'description': 'Tus clientes eligen su servicio, día y hora libre desde un calendario, sin empalmes según tus sillas o cabinas. Tú confirmas, mueves o agendas a mano desde tu panel. Incluido desde $5 pesos al día.',
        'answer': 'La <strong>agenda de Retenia</strong> deja que tus clientes pidan su cita solos: eligen el servicio, ven un <strong>calendario del mes con las horas libres</strong> y te mandan la solicitud por WhatsApp. Las horas ocupadas no se ofrecen (según cuántas sillas o cabinas tienes) y tú ves todo en una agenda de semana o día donde confirmas, mueves o creas citas.',
        'features': [
            ('Calendario con horas libres', 'El cliente ve el mes, elige un día abierto y solo le salen las horas que quedan libres según la duración del servicio.'),
            ('Sin empalmes', 'Configuras cuántas sillas o cabinas tienes; una hora se aparta en cuanto alguien la pide.'),
            ('Agenda de semana y día', 'Cada cita en su hora y del alto de su duración, con color por estado y la línea de «ahora».'),
            ('Confirma, mueve o cancela', 'Con un toque. Al mover, solo te deja elegir horas libres.'),
            ('Citas a mano', '¿Te llamaron? Toca un hueco y agéndala; queda confirmada y en el historial del cliente.'),
            ('Tu horario', 'Días que abres, hora de apertura y cierre, y cada cuánto empiezan las citas.'),
        ],
        'steps': [
            ('Elige «Estética / barbería / spa»', 'Tus productos se vuelven servicios con duración (corte 45 min, tinte 2 h).'),
            ('Pon tu horario y tus sillas', 'Días, horas y cuántas citas atiendes a la vez.'),
            ('Comparte tu liga', 'Tus clientes piden su cita y tú la confirmas desde la agenda.'),
        ],
        'giros': [('esteticas', 'Estéticas y barberías')],
        'faq': [
            ('¿Se pueden empalmar dos citas?', 'No. Las citas nuevas y confirmadas apartan su hora; si tienes 2 sillas, se aceptan 2 citas a la misma hora, nunca más. El servidor lo vuelve a revisar al guardar.'),
            ('¿Cómo le llega la cita al negocio?', 'Como solicitud por WhatsApp con el servicio, día y hora, y aparece en tu agenda como «nueva» para que la confirmes.'),
            ('¿Puedo agendar citas que me piden por teléfono?', 'Sí. Desde la agenda tocas un hueco o «Nueva cita», eliges servicios y hora libre, y queda confirmada.'),
            ('¿Mis clientes necesitan una app?', 'No. Abren tu liga desde el celular y eligen su cita; no descargan nada.'),
            ('¿Cuánto cuesta?', 'La agenda viene incluida en tu plan de Retenia, desde $5 pesos al día con el plan Inicio (pago anual, más IVA).'),
        ],
    },
    {
        'slug': 'tarjeta-de-suscripcion',
        'name': 'Tarjeta de suscripción',
        'img': 5,
        'title': 'Paquetes de clases y membresías con cobro automático | Retenia',
        'h1': 'Vende paquetes de clases y membresías con cobro automático',
        'description': 'Tarjeta de suscripción en Apple y Google Wallet: tu cliente compra su paquete de visitas en línea con tu Mercado Pago o Clip y en cada clase se descuenta una. Cobro mensual automático, vencimientos y recordatorios.',
        'answer': 'La <strong>tarjeta de suscripción de Retenia</strong> es para vender <strong>paquetes de clases o visitas</strong>: tu cliente lo compra desde su tarjeta con tu Mercado Pago o Clip (el dinero te llega directo), las visitas se cargan solas y en cada clase se descuenta una. Con Mercado Pago también se cobra <strong>cada mes en automático</strong>, y Retenia le avisa antes de que venzan y le recuerda su clase si deja de venir.',
        'features': [
            ('Paquete de visitas en su Wallet', 'Un ícono por visita: las disponibles se ven llenas y las usadas apagadas. Siempre sabe cuántas le quedan.'),
            ('Compra en línea', 'Con tu Mercado Pago o Clip: paga desde su tarjeta y las visitas se cargan solas al aprobarse el pago.'),
            ('Cobro mensual automático', 'Con Mercado Pago se cobra cada mes y se recargan sus visitas; cancela cuando quiera desde su tarjeta.'),
            ('Vencimiento', 'Tú decides cuántos días duran las visitas desde que compra; al vencer se quitan y se le avisa.'),
            ('Recordatorios', 'Aviso unos días antes de vencer y recordatorio de su clase si lleva días sin venir.'),
            ('Usar visitas en caja', 'Tu equipo escanea su tarjeta y descuenta 1 o más visitas; si paga en caja, carga el paquete ahí mismo.'),
        ],
        'steps': [
            ('Crea tu paquete', 'Nombre, cuántas visitas trae y precio; elige si se cobra una vez o cada mes.'),
            ('Conecta tu Mercado Pago o Clip', 'Desde tu panel; el dinero de cada venta te llega directo.'),
            ('Tus clientes compran y vienen', 'Compran desde su tarjeta, se descuenta una visita en cada clase y Retenia les recuerda volver.'),
        ],
        'giros': [('gimnasios', 'Gimnasios y estudios'), ('esteticas', 'Estéticas y spas')],
        'faq': [
            ('¿Para qué negocios sirve?', 'Para cualquiera que venda por paquete o membresía: pilates, yoga, gimnasios, box, clases de baile, natación, estéticas, lavado de autos o consultorios.'),
            ('¿El dinero me llega a mí?', 'Sí. Conectas tu propia cuenta de Mercado Pago o Clip y cada compra te llega directo; Retenia no cobra comisión por venta.'),
            ('¿Se puede cobrar cada mes en automático?', 'Sí, con Mercado Pago: tu cliente se suscribe una vez y cada mes se le cobra y se recargan sus visitas. Con Clip, el cliente compra su paquete cada vez.'),
            ('¿Las visitas vencen?', 'Tú lo decides: por ejemplo, 30 días después de comprar. Le avisamos unos días antes y, si no las usa, se vencen. También puedes dejar que no venzan.'),
            ('¿Cuánto cuesta?', 'La tarjeta de suscripción viene incluida en tu plan de Retenia, desde $5 pesos al día con el plan Inicio (pago anual, más IVA).'),
        ],
    },
]
