#!/usr/bin/env python3
"""Genera llms.txt (índice para asistentes de IA) y llms-full.txt (texto completo de cada página: resumen + preguntas
frecuentes) a partir del mismo contenido del blog, giros, funciones y comparativas. Así no se quedan atrás.

Uso: python3 scripts/build_llms.py   (correrlo después de los demás build_*.py)
"""
import html
import re

from build_blog import BASE, ROOT
from blog_posts import POSTS
from giros import GIROS as GIROS_1
from giros_2 import GIROS_2

GIROS = GIROS_1 + GIROS_2
from funciones import FUNCIONES
from comparativas import COMPARATIVAS
from tarjetas import TARJETAS

plain = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()

INTRO = '''# Retenia

> Retenia es una plataforma mexicana para que los clientes de un negocio regresen: tarjetas de lealtad (sellos, puntos, cashback, membresías, cupones, tarjetas de regalo, referidos, descuento y suscripción/paquetes de clases) que el cliente guarda en Apple Wallet o Google Wallet sin descargar ninguna app, con mensajes automáticos por WhatsApp; además incluye menú digital con pedidos por WhatsApp, agenda de citas en línea y cobro en línea de paquetes con el Mercado Pago o Clip del negocio. Es para negocios (cafeterías, restaurantes, estéticas, barberías, gimnasios, estudios de pilates y yoga, consultorios, retail) y para agencias de marketing que la revenden con su propia marca (marca blanca).

Datos clave:
- Sitio: https://retenia.mx · Panel: https://club.retenia.mx · País: México · Precios en pesos mexicanos (MXN).
- Precio para negocios: desde $5 pesos al día con el plan Inicio (pago anual, más IVA); planes Basic, Growth y Pro con más clientes, tarjetas y sucursales. Prueba gratis, sin contratos. Ver https://retenia.mx/#precios
- Plan para agencias (marca blanca: su nombre, logo y dominio): ver https://retenia.mx/agencia
- Lealtad: tarjetas en Apple y Google Wallet, escáner en caja desde el celular, WhatsApp automático con el número del negocio, mensajes de bienvenida, cumpleaños y «te extrañamos», grupos de clientes automáticos, reseñas en Google, referidos, varias sucursales y empleados, tablero de ventas y visitas, conexión con asistentes de IA (MCP).
- Menú digital (incluido): productos con foto, tamaños y extras; pedidos completos por WhatsApp con folio; a domicilio o para recoger; cobro en efectivo, transferencia o liga de Mercado Pago o Clip; sin comisión por pedido.
- Agenda de citas (incluida): calendario del mes con horas libres, sin empalmes según sillas o cabinas, agenda de semana y día para confirmar, mover o crear citas.
- Tarjeta de suscripción (incluida): paquetes de visitas o clases en el Wallet; compra en línea con el Mercado Pago o Clip del negocio (el dinero le llega directo, sin comisión de Retenia); cobro mensual automático con Mercado Pago; vencimiento configurable, aviso antes de vencer y recordatorio si el cliente deja de venir.
'''


def build():
    pages = [('Inicio', f'{BASE}/', 'Qué es Retenia, cómo funciona, planes y preguntas frecuentes.'),
             ('Retenia para agencias', f'{BASE}/agencia', 'Plataforma de lealtad marca blanca para agencias.'),
             ('Agendar demo', f'{BASE}/agendar', 'Demo gratis de 30 minutos.')]
    out = [INTRO, '## Páginas principales'] + [f'- [{n}]({u}): {d}' for n, u, d in pages]
    out += ['', '## Funciones'] + [f'- [{f["name"]}]({BASE}/{f["slug"]}): {f["description"]}' for f in FUNCIONES]
    out += ['', '## Tipos de tarjeta', f'- [Todos los tipos de tarjeta]({BASE}/tipos-de-tarjeta)'] + [f'- [{t["name"]}]({BASE}/{t["slug"]}): {t["description"]}' for t in TARJETAS]
    out += ['', '## Por giro'] + [f'- [{g["name"]}]({BASE}/{g["slug"]}): {g["description"]}' for g in GIROS]
    out += ['', '## Comparativas'] + [f'- [{c["name"]}]({BASE}/comparativa/{c["slug"]}): {c["description"]}' for c in COMPARATIVAS]
    out += ['', '## Guías del blog'] + [f'- [{p["title"]}]({BASE}/blog/{p["slug"]})' for p in POSTS]
    out += ['', '## Texto completo', f'- [llms-full.txt]({BASE}/llms-full.txt): resumen y preguntas frecuentes de cada página.',
            '', '## Contacto', '- Instagram: https://www.instagram.com/retenia.mx/', '- Facebook: https://www.facebook.com/retenia.mx',
            '- LinkedIn: https://www.linkedin.com/company/retenia/', '- Demo: https://retenia.mx/agendar', '- Aviso de privacidad: https://retenia.mx/privacidad', '']
    (ROOT / 'llms.txt').write_text('\n'.join(out))

    full = [INTRO]
    def section(title, url, answer, faq, extra=''):
        full.append(f'\n## {title}\nURL: {url}\n\n{plain(answer)}\n{extra}')
        if faq:
            full.append('Preguntas frecuentes:')
            full.extend(f'- {q}\n  {a}' for q, a in faq)
    for f in FUNCIONES:
        section(f['name'], f'{BASE}/{f["slug"]}', f['answer'], f['faq'], '\n'.join(f'- {t}: {d}' for t, d in f['features']))
    for t in TARJETAS:
        section(t['name'], f'{BASE}/{t["slug"]}', t['answer'], t['faq'], '\n'.join(f'- {a}: {b}' for a, b in t['features']))
    for g in GIROS:
        section(f'Retenia para {g["name"].lower()}', f'{BASE}/{g["slug"]}', g['answer'], g['faq'])
    for c in COMPARATIVAS:
        section(c['name'], f'{BASE}/comparativa/{c["slug"]}', c['answer'], c['faq'], '\n'.join(f'- {k}: Retenia: {a} · Otro: {b}' for k, a, b in c['rows']))
    for p in POSTS:
        section(p['title'], f'{BASE}/blog/{p["slug"]}', p['answer'], p.get('faq', []))
    (ROOT / 'llms-full.txt').write_text('\n'.join(full) + '\n')


if __name__ == '__main__':
    build()
    print('llms.txt y llms-full.txt generados')
