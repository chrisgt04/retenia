"""Comparativas honestas (retenia.mx/comparativa/<slug>). Las arma build_comparativas.py.

Regla: de cada competidor solo lo que publica en su sitio (verificado para el artículo de plataformas, 6-dic-2026);
lo que no verificamos dice «Consultar». Nada de afirmar que a otro le falta algo que no revisamos.
"""

RETENIA = 'Retenia'

COMPARATIVAS = [
    {
        'slug': 'retenia-vs-boomerangme',
        'name': 'Retenia vs Boomerangme',
        'title': 'Retenia vs Boomerangme: comparativa 2026 para negocios en México',
        'description': 'Retenia y Boomerangme frente a frente: precio en pesos o dólares, WhatsApp, menú digital, agenda, paquetes con cobro automático y soporte en México.',
        'answer': 'Las dos hacen tarjetas de lealtad en Apple y Google Wallet. <strong>Boomerangme</strong> es una plataforma global que publica planes desde USD 69 al mes. <strong>Retenia</strong> es mexicana: cobra en pesos (desde $5 pesos al día), manda mensajes por WhatsApp y suma menú digital, agenda de citas y paquetes con cobro automático en el mismo plan.',
        'rows': [
            ('Precio publicado', 'Desde $5 pesos al día (plan Inicio, pago anual, más IVA)', 'Desde USD 69 al mes'),
            ('Moneda y facturación', 'Pesos mexicanos', 'Dólares'),
            ('Apple Wallet y Google Wallet', 'Sí', 'Sí'),
            ('Mensajes automáticos por WhatsApp', 'Sí, con tu número', 'Consultar'),
            ('Menú digital con pedidos por WhatsApp', 'Sí, incluido', 'Consultar'),
            ('Agenda de citas sin empalmes', 'Sí, incluida', 'Consultar'),
            ('Paquetes de clases con cobro automático (Mercado Pago)', 'Sí, incluido', 'Consultar'),
            ('Marca blanca para agencias', 'Sí', 'Sí'),
            ('Soporte', 'En español, desde México', 'Global'),
        ],
        'body': '''
<h2>¿Puedo cambiarme de Boomerangme a Retenia?</h2>
<p>Sí. Ya hemos pasado negocios de Boomerangme a Retenia conservando a sus clientes y su historial: las tarjetas que tus clientes ya tienen se pueden seguir escaneando y sus sellos se respetan. Agenda una demo y lo revisamos con tus datos.</p>
<h2>¿Cuál me conviene?</h2>
<ul>
<li><strong>Si vendes en México y quieres pagar en pesos</strong>, con WhatsApp y más funciones en el mismo plan: Retenia.</li>
<li><strong>Si tu negocio opera en varios países</strong> y prefieres una plataforma global: Boomerangme puede funcionarte.</li>
</ul>
''',
        'faq': [
            ('¿Retenia es más barato que Boomerangme?', 'Retenia empieza en $5 pesos al día (plan Inicio, pago anual, más IVA); Boomerangme publica planes desde USD 69 al mes. Compara con el tipo de cambio del día y lo que incluye cada plan.'),
            ('¿Pierdo a mis clientes si me cambio?', 'No. Pasamos a tus clientes con su historial y las tarjetas que ya tienen se siguen escaneando.'),
        ],
    },
    {
        'slug': 'retenia-vs-loyalty-card',
        'name': 'Retenia vs Loyalty.Card',
        'title': 'Retenia vs Loyalty.Card: ¿cuál conviene a tu negocio? (2026)',
        'description': 'Comparativa entre Retenia y Loyalty.Card: precios publicados, tipos de tarjeta, WhatsApp automático, menú digital, agenda y paquetes con cobro en línea.',
        'answer': '<strong>Loyalty.Card</strong> ofrece tarjetas de sellos en Apple y Google Wallet desde $299 + IVA al mes: buena opción si solo necesitas la tarjeta. <strong>Retenia</strong> empieza en $5 pesos al día y además de la tarjeta trae mensajes por WhatsApp, menú digital, agenda de citas y paquetes con cobro automático.',
        'rows': [
            ('Precio publicado', 'Desde $5 pesos al día (plan Inicio, pago anual, más IVA)', 'Desde $299 + IVA al mes'),
            ('Apple Wallet y Google Wallet', 'Sí', 'Sí'),
            ('Tipos de tarjeta', 'Sellos, puntos, cashback, membresía, cupón, regalo, referidos, descuento y suscripción', 'Sellos (consulta otros)'),
            ('Mensajes automáticos por WhatsApp', 'Sí, con tu número', 'Consultar'),
            ('Menú digital con pedidos por WhatsApp', 'Sí, incluido', 'Consultar'),
            ('Agenda de citas', 'Sí, incluida', 'Consultar'),
            ('Paquetes con cobro en línea', 'Sí (Mercado Pago o Clip)', 'Consultar'),
            ('Marca blanca para agencias', 'Sí', 'Consultar'),
        ],
        'body': '''
<h2>¿Cuál me conviene?</h2>
<ul>
<li><strong>Solo quieres reemplazar la tarjeta de papel</strong> con sellos digitales: Loyalty.Card cumple.</li>
<li><strong>Quieres que tus clientes regresen más</strong> con mensajes, cumpleaños, reseñas y además vender en línea (menú, citas o paquetes): Retenia.</li>
</ul>
''',
        'faq': [
            ('¿Qué incluye Retenia que no sea la tarjeta?', 'Mensajes automáticos (cumpleaños, «te extrañamos», reseñas), WhatsApp con tu número, menú digital con pedidos, agenda de citas y paquetes con cobro en línea, todo en el mismo plan.'),
        ],
    },
]
