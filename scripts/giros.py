"""Contenido de las landings por giro (retenia.mx/<slug>). Lo arma scripts/build_giros.py.

Reglas: nada que la plataforma no haga hoy; precio = «desde $5 pesos al día» (plan Inicio, pago anual, más IVA);
las funciones que no vienen en todos los planes se dicen «según tu plan».
"""

GIROS = [
    {
        'slug': 'cafeterias',
        'name': 'Cafeterías',
        'img': 4,
        'title': 'Tarjeta de lealtad digital para cafeterías | Retenia',
        'h1': 'Tarjeta de lealtad digital para tu cafetería',
        'description': 'Tarjeta de sellos para cafeterías en Apple y Google Wallet: el cliente se registra con un QR, junta sellos en cada café y recibe avisos para volver. Desde $5 pesos al día.',
        'answer': 'Con Retenia tu cafetería tiene una <strong>tarjeta de sellos digital</strong> que tus clientes guardan en Apple Wallet o Google Wallet escaneando un QR en caja, sin descargar apps. Cada café suma un sello desde el celular de tu barista y, cuando alguien deja de venir, le llega un aviso para regresar.',
        'why': [
            ('El café es la compra más repetible que hay', 'Un cliente puede venir 3 o 4 veces por semana. Una tarjeta de sellos convierte esa costumbre en lealtad: al décimo café, uno gratis.'),
            ('Adiós a la tarjeta de cartón', 'Se pierde, se olvida en otra bolsa y cualquiera la puede sellar. La digital vive en el celular y cada sello queda registrado.'),
            ('Ves quién es tu cliente frecuente', 'Sabes quién viene diario, quién dejó de venir y a quién le falta un sello para su café gratis.'),
        ],
        'ideas': [
            '10 sellos = café gratis (el clásico que todos entienden)',
            'Sello doble antes de las 10 a.m. para llenar las mañanas flojas',
            'Postre o pan de cortesía en su cumpleaños',
            'Cashback del 5% para quien compra granos o bolsas de café',
            'Invita a un amigo: los dos ganan un sello',
        ],
        'messages': [
            ('Bienvenida', '¡Ya tienes tu tarjeta de Aroma Café! Tu primer sello va por nuestra cuenta.'),
            ('Te falta poco', 'Te falta 1 sello para tu café gratis. Hoy te esperamos.'),
            ('Te extrañamos', 'Hace 2 semanas que no te vemos. Esta semana tu sello cuenta doble.'),
        ],
        'faq': [
            ('¿Cuántos sellos debo pedir para el café gratis?', 'Lo más común son 8 a 10 sellos. Si tu ticket promedio es bajo, 10 funciona bien; si vendes bebidas caras, 8 motiva más. Lo cambias cuando quieras desde el panel.'),
            ('¿Cómo sello si hay fila?', 'Tu barista escanea el QR de la tarjeta del cliente con su celular y suma el sello en un segundo. No necesitas equipo especial ni computadora en caja.'),
            ('¿Mis clientes tienen que descargar una app?', 'No. Escanean un QR, ponen su nombre y WhatsApp, y la tarjeta se guarda en Apple Wallet o Google Wallet.'),
            ('¿Cuánto cuesta para una cafetería?', 'Desde $5 pesos al día con el plan Inicio (pago anual, más IVA) y 14 días de prueba gratis, sin contratos.'),
        ],
    },
    {
        'slug': 'restaurantes',
        'name': 'Restaurantes',
        'img': 1,
        'title': 'Programa de lealtad para restaurantes | Retenia',
        'h1': 'Programa de lealtad para restaurantes que hace que tus comensales regresen',
        'description': 'Programa de lealtad para restaurantes con puntos, sellos o cashback en Apple y Google Wallet, mensajes para que regresen y tablero de clientes. Desde $5 pesos al día.',
        'answer': 'Retenia le da a tu restaurante un <strong>programa de lealtad digital</strong>: tus comensales guardan su tarjeta en Apple Wallet o Google Wallet con un QR en la mesa o en caja, acumulan puntos, sellos o cashback con cada visita, y reciben avisos para volver el fin de semana o en su cumpleaños.',
        'why': [
            ('Un comensal que regresa vale más que uno nuevo', 'Conseguir mesas nuevas con anuncios cuesta. Que quien ya te conoce vuelva una vez más al mes es más barato y más rentable.'),
            ('Puntos que se sienten como dinero', 'Con cashback o puntos, cada consumo suma para la próxima visita. Funciona mejor que un descuento suelto que nadie recuerda.'),
            ('Sabes quién es tu cliente', 'Nombre, WhatsApp, cumpleaños y cada cuánto viene: datos tuyos, no de una app de reparto.'),
        ],
        'ideas': [
            '5% de cashback en cada consumo para usar en la siguiente visita',
            'Postre o bebida de cortesía en el cumpleaños',
            '6 visitas = entrada o platillo de la casa gratis',
            'Promo entre semana para los clientes que solo vienen en fin de semana',
            'Invita a un amigo: los dos ganan puntos',
        ],
        'messages': [
            ('Bienvenida', 'Gracias por venir a La Terraza. Ya tienes tu tarjeta: en cada visita juntas 5% para la próxima.'),
            ('Cumpleaños', '¡Feliz cumpleaños! Esta semana tu postre va por nuestra cuenta.'),
            ('Te extrañamos', 'Hace un mes que no te vemos. Tienes $120 de saldo esperándote.'),
        ],
        'faq': [
            ('¿Puntos, sellos o cashback para un restaurante?', 'Si el ticket varía mucho, el cashback (un % de cada consumo) es lo más justo. Si es un ticket parecido, como comida corrida o taquería, los sellos son más simples.'),
            ('¿Funciona con varias sucursales?', 'Sí. La tarjeta sirve en todas tus sucursales y ves cuántas visitas tiene cada una. El número de sucursales depende de tu plan.'),
            ('¿Mis meseros pueden registrar las visitas?', 'Sí. Cada empleado entra con su acceso solo al escáner y suma puntos o sellos desde su celular.'),
            ('¿Cuánto cuesta para un restaurante?', 'Desde $5 pesos al día con el plan Inicio (pago anual, más IVA) y 14 días de prueba gratis, sin contratos.'),
        ],
    },
    {
        'slug': 'esteticas',
        'name': 'Estéticas y barberías',
        'img': 2,
        'title': 'Tarjeta de lealtad para estéticas, salones y barberías | Retenia',
        'h1': 'Tarjeta de lealtad para estéticas, salones de belleza y barberías',
        'description': 'Tarjeta de lealtad digital para estéticas, salones y barberías: sellos por corte o servicio, recordatorio para su próxima cita y regalo de cumpleaños. Desde $5 pesos al día.',
        'answer': 'Con Retenia tu estética o barbería tiene una <strong>tarjeta de lealtad digital</strong> en Apple Wallet o Google Wallet: cada corte, tinte o manicure suma un sello y, cuando ya le toca volver, tu cliente recibe un aviso en su celular para agendar.',
        'why': [
            ('Tus clientes ya tienen una frecuencia', 'Un corte cada 3 o 4 semanas, uñas cada 15 días. Si se te van con otro, casi nunca es por el precio: es porque nadie les recordó volver.'),
            ('El regalo correcto en el momento correcto', 'Un servicio gratis al quinto corte o un tratamiento de cortesía en su cumpleaños hace que tu clienta no se cambie de salón.'),
            ('Ves a quién perdiste', 'El tablero te dice quién no ha vuelto en más de un mes, para escribirle antes de que se vaya con la competencia.'),
        ],
        'ideas': [
            '5 cortes = el sexto gratis',
            'Tratamiento o hidratación de cortesía en su cumpleaños',
            'Sello doble entre semana para llenar los martes y miércoles',
            'Invita a una amiga: las dos ganan un servicio con descuento',
            'Membresía mensual de barba o uñas con visitas incluidas',
        ],
        'messages': [
            ('Te toca', 'Ya pasaron 4 semanas de tu último corte. ¿Te apartamos lugar esta semana?'),
            ('Te falta poco', 'Te falta 1 sello para tu corte gratis.'),
            ('Cumpleaños', '¡Feliz cumpleaños! Tu hidratación va por nuestra cuenta este mes.'),
        ],
        'faq': [
            ('¿Sirve si tengo varios estilistas o barberos?', 'Sí. Cada uno entra con su acceso al escáner y suma sellos desde su celular; tú ves todo en el panel.'),
            ('¿Puedo dar sellos distintos por servicio?', 'Puedes usar sellos por visita o puntos por monto gastado, para que un tinte valga más que un corte.'),
            ('¿Mis clientes tienen que descargar una app?', 'No. Escanean un QR y la tarjeta se guarda en Apple Wallet o Google Wallet.'),
            ('¿Cuánto cuesta para una estética o barbería?', 'Desde $5 pesos al día con el plan Inicio (pago anual, más IVA) y 14 días de prueba gratis, sin contratos.'),
        ],
    },
    {
        'slug': 'gimnasios',
        'name': 'Gimnasios',
        'img': 5,
        'title': 'Programa de lealtad para gimnasios y estudios | Retenia',
        'h1': 'Programa de lealtad para gimnasios, box y estudios',
        'description': 'Programa de lealtad para gimnasios: membresía en Apple y Google Wallet, visitas registradas con QR, premios por constancia y avisos a quien deja de venir. Desde $5 pesos al día.',
        'answer': 'Retenia le da a tu gimnasio o estudio una <strong>tarjeta digital de membresía y lealtad</strong> en Apple Wallet o Google Wallet: cada visita queda registrada con un escaneo, premias la constancia y detectas a quien dejó de venir antes de que cancele.',
        'why': [
            ('La cancelación empieza cuando dejan de venir', 'Un socio que falta 2 semanas está a un paso de no renovar. Un aviso a tiempo lo regresa.'),
            ('Premia la constancia, no solo el pago', 'Una playera a las 20 visitas o una clase gratis a las 10 hacen que tu comunidad quiera seguir viniendo.'),
            ('Membresía en el celular', 'Sin credenciales de plástico: la tarjeta vive en el wallet y se escanea en recepción.'),
        ],
        'ideas': [
            '10 visitas = clase o sesión gratis',
            'Membresía con días incluidos que se van descontando',
            'Reto del mes: 12 visitas = playera o shaker',
            'Trae a un amigo: los dos ganan una visita',
            'Regalo de cumpleaños: una semana extra',
        ],
        'messages': [
            ('Te extrañamos', 'Llevas 10 días sin venir. Esta semana tu visita cuenta doble.'),
            ('Te falta poco', 'Te faltan 2 visitas para tu clase gratis.'),
            ('Bienvenida', '¡Bienvenido a Box Norte! Ya tienes tu tarjeta: guárdala en tu wallet.'),
        ],
        'faq': [
            ('¿Sirve para membresías con días o clases?', 'Sí. Puedes usar una tarjeta de afiliación con días incluidos, o sellos por visita para premiar la constancia.'),
            ('¿Cómo se registra la visita?', 'En recepción escanean el QR de la tarjeta con un celular. No necesitas torniquete ni lector especial.'),
            ('¿Puedo avisar a quien dejó de venir?', 'Sí. Retenia detecta quién no ha vuelto y le manda un aviso al celular; los mensajes automáticos dependen de tu plan.'),
            ('¿Cuánto cuesta para un gimnasio?', 'Desde $5 pesos al día con el plan Inicio (pago anual, más IVA) y 14 días de prueba gratis, sin contratos.'),
        ],
    },
    {
        'slug': 'consultorios',
        'name': 'Consultorios y clínicas',
        'img': 3,
        'title': 'Programa de lealtad para consultorios y clínicas | Retenia',
        'h1': 'Programa de lealtad para consultorios, clínicas y spas',
        'description': 'Programa de lealtad para consultorios y clínicas: tarjeta en Apple y Google Wallet, recordatorio de su próxima visita y beneficios para pacientes frecuentes. Desde $5 pesos al día.',
        'answer': 'Con Retenia tu consultorio o clínica tiene una <strong>tarjeta de paciente frecuente</strong> en Apple Wallet o Google Wallet: cada consulta o sesión queda registrada, das beneficios a quien sigue su tratamiento y le recuerdas cuándo le toca volver.',
        'why': [
            ('Tratamientos que se completan', 'En fisioterapia, dental, estética o nutrición, el resultado depende de que el paciente regrese. Un recordatorio y un beneficio por constancia ayudan a que termine su tratamiento.'),
            ('Pacientes que te recomiendan', 'Un beneficio para quien trae a un familiar o amigo es la forma más natural de crecer un consultorio.'),
            ('Todo en su celular', 'La tarjeta vive en el wallet del paciente: sin cartoncitos ni apps que nadie descarga.'),
        ],
        'ideas': [
            '5 sesiones = la sexta con descuento',
            'Limpieza dental o valoración de cortesía al año',
            'Recordatorio de su revisión cada 6 meses',
            'Paciente que recomienda: los dos ganan un beneficio',
            'Paquetes con sesiones incluidas que se van descontando',
        ],
        'messages': [
            ('Te toca', 'Ya pasaron 6 meses de tu última limpieza. ¿Agendamos tu revisión?'),
            ('Te falta poco', 'Te falta 1 sesión para tu beneficio de paciente frecuente.'),
            ('Bienvenida', 'Gracias por tu primera visita. Ya tienes tu tarjeta de paciente frecuente.'),
        ],
        'faq': [
            ('¿Retenia guarda expedientes o datos médicos?', 'No. Solo guarda nombre, WhatsApp y las visitas para el programa de lealtad; no es un expediente clínico.'),
            ('¿Sirve para paquetes de sesiones?', 'Sí. Puedes usar una tarjeta con sesiones incluidas que se descuentan en cada visita, o sellos por consulta.'),
            ('¿Mis pacientes tienen que descargar una app?', 'No. Escanean un QR y la tarjeta se guarda en Apple Wallet o Google Wallet.'),
            ('¿Cuánto cuesta para un consultorio?', 'Desde $5 pesos al día con el plan Inicio (pago anual, más IVA) y 14 días de prueba gratis, sin contratos.'),
        ],
    },
]
