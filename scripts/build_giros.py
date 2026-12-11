#!/usr/bin/env python3
"""Genera las landings por giro de retenia.mx (/<slug>.html) con el diseño del blog y las agrega a sitemap.xml.

Uso: python3 scripts/build_giros.py   (el contenido vive en scripts/giros.py)
"""
import re
from datetime import date

from build_blog import BASE, FOOT, ROOT, SAME_AS, esc, head
from giros import GIROS

SIGNUP = 'https://club.retenia.mx/registro?origen=web'
# Funciones que más le sirven a cada giro (páginas de build_funciones.py).
FUNCS = {'menu-digital': 'Menú digital con pedidos por WhatsApp', 'agenda-de-citas': 'Agenda de citas en línea', 'tarjeta-de-suscripcion': 'Paquetes de clases con cobro automático'}
GIRO_FUNCS = {'cafeterias': ['menu-digital'], 'restaurantes': ['menu-digital'], 'esteticas': ['agenda-de-citas', 'tarjeta-de-suscripcion'], 'gimnasios': ['tarjeta-de-suscripcion'], 'consultorios': ['agenda-de-citas', 'tarjeta-de-suscripcion']}

CSS = '''<style>
.g-hero{display:grid;gap:18px;align-items:center}.g-hero figure{margin:0;display:flex;justify-content:center;background:radial-gradient(circle at 50% 72%,#cfeee0 0%,#eef6f1 58%,transparent 59%);border-radius:24px}
.g-hero figure img{height:300px;width:auto}
.price{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px;background:#fff;border:1px solid var(--line);border-radius:22px;padding:20px 22px;margin:28px 0}
.price b{font-family:'Bricolage Grotesque',sans-serif;font-size:28px;display:block;line-height:1.1}.price small{color:var(--muted);font-size:14px}
.btn.d{background:var(--ink);color:#fff}
.why{display:grid;gap:12px}.why div{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 18px}.why h3{margin:0 0 4px;font-size:18px}.why p{margin:0;color:var(--muted);font-size:16px}
.msgs{display:grid;gap:10px}.msg{background:#fff;border:1px solid var(--line);border-radius:18px;padding:12px 16px;font-size:16px}.msg span{display:block;font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--g)}
.giros{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}.giros a{background:#fff;border:1px solid var(--line);border-radius:999px;padding:8px 14px;text-decoration:none;color:var(--ink);font-size:15px}
@media(max-width:859px){.g-hero figure{order:-1;max-width:260px;margin:0 auto}.g-hero figure img{height:190px}}
@media(min-width:860px){.g-hero{grid-template-columns:1.2fr 1fr}.why{grid-template-columns:repeat(3,1fr)}.msgs{grid-template-columns:repeat(3,1fr)}}
</style>'''

STEPS = [
    ('Pon tu QR en caja', 'Imprime el cartel o compártelo en redes: tu cliente lo escanea y en 20 segundos guarda su tarjeta en Apple o Google Wallet, sin descargar apps.'),
    ('Suma en cada visita', 'Tú o tu equipo escanean su tarjeta con el celular y se suma el sello, los puntos o el cashback al momento.'),
    ('Retenia lo trae de vuelta', 'Avisos al celular cuando le falta poco para su premio, en su cumpleaños o cuando deja de venir (los automáticos dependen de tu plan).'),
]


def build(g):
    path = f'/{g["slug"]}'
    others = ''.join(f'<a href="/{x["slug"]}">{esc(x["name"])}</a>' for x in GIROS if x['slug'] != g['slug'])
    ld = [
        {'@context': 'https://schema.org', '@type': 'WebPage', 'name': g['title'], 'description': g['description'], 'url': f'{BASE}{path}', 'inLanguage': 'es-MX',
         'about': {'@type': 'SoftwareApplication', 'name': 'Retenia', 'applicationCategory': 'BusinessApplication', 'operatingSystem': 'iOS, Android, Web',
                   'offers': {'@type': 'Offer', 'price': '178', 'priceCurrency': 'MXN', 'description': 'Plan Inicio, por mes más IVA; prueba de 14 días'}},
         'publisher': {'@type': 'Organization', 'name': 'Retenia', 'url': f'{BASE}/', 'logo': f'{BASE}/assets/logo.png', 'sameAs': SAME_AS}},
        {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in g['faq']]},
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Inicio', 'item': f'{BASE}/'},
            {'@type': 'ListItem', 'position': 2, 'name': g['name'], 'item': f'{BASE}{path}'}]},
    ]
    price = (f'<div class="price"><div><b>Desde $5 pesos al día</b><small>Plan Inicio con pago anual, más IVA · 14 días de prueba gratis · sin contratos</small></div>'
             f'<div class="btns"><a class="btn d" href="{SIGNUP}">Prueba 14 días gratis</a><a class="btn" style="border:1.5px solid var(--ink);color:var(--ink)" href="/#precios">Ver planes</a></div></div>')
    why = ''.join(f'<div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t, d in g['why'])
    steps = ''.join(f'<li><b>{esc(t)}.</b> {esc(d)}</li>' for t, d in STEPS)
    ideas = ''.join(f'<li>{esc(i)}</li>' for i in g['ideas'])
    msgs = ''.join(f'<div class="msg"><span>{esc(t)}</span>{esc(m)}</div>' for t, m in g['messages'])
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in g['faq'])
    out = head(g['title'], g['description'], path, ld=ld, kind='website').replace('</head>', CSS + '\n</head>', 1) + f'''<main class="wrap wide">
<nav class="crumbs" aria-label="Migas de pan"><a href="/">Inicio</a> › {esc(g["name"])}</nav>
<section class="g-hero">
<div><h1>{esc(g["h1"])}</h1><div class="answer"><b>En corto</b>{g["answer"]}</div></div>
<figure><img src="/heroimages/{g["img"]}.png" alt="" width="300" height="300" fetchpriority="high"></figure>
</section>
{price}
<h2>Por qué funciona en {esc(g["name"].lower())}</h2>
<div class="why">{why}</div>
<h2>Cómo funciona</h2>
<ol>{steps}</ol>
<h2>Ideas de premios para {esc(g["name"].lower())}</h2>
<ul>{ideas}</ul>
<h2>Mensajes que les llegan a tus clientes</h2>
<div class="msgs">{msgs}</div>
<div class="cta-box"><h3>Haz que tus clientes regresen desde este mes</h3><p>Tarjeta en Apple y Google Wallet con tu logo. Desde $5 pesos al día, más IVA.</p>
<div class="btns"><a class="btn g" href="{SIGNUP}">Prueba 14 días gratis</a><a class="btn w" href="/agendar">Agendar demo gratis</a></div></div>
<section class="faq"><h2>Preguntas frecuentes</h2>{faq}</section>
{''.join(f'<p><a href="/{s}"><b>{esc(FUNCS[s])}</b></a> — incluido en tu plan.</p>' for s in GIRO_FUNCS.get(g["slug"], [])) and '<h2>También para ' + esc(g["name"].lower()) + '</h2>' + ''.join(f'<p><a href="/{s}"><b>{esc(FUNCS[s])}</b></a> — incluido en tu plan.</p>' for s in GIRO_FUNCS.get(g["slug"], []))}
<section><h2>Otros giros</h2><div class="giros">{others}</div><p style="margin-top:14px"><a href="/blog/ideas-programa-de-lealtad-por-giro">Más ideas de programas de lealtad por giro →</a></p></section>
</main>
''' + FOOT
    (ROOT / f'{g["slug"]}.html').write_text(out)


def update_sitemap():
    today = date.today().isoformat()
    sm = ROOT / 'sitemap.xml'
    s = sm.read_text()
    for g in GIROS:
        s = re.sub(rf'\s*<url><loc>{re.escape(BASE)}/{g["slug"]}</loc>.*?</url>', '', s, flags=re.S)
    urls = [f'  <url><loc>{BASE}/{g["slug"]}</loc><lastmod>{today}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>' for g in GIROS]
    sm.write_text(s.replace('</urlset>', '\n'.join(urls) + '\n</urlset>'))


if __name__ == '__main__':
    for g in GIROS:
        build(g)
    update_sitemap()
    print(f'{len(GIROS)} landings por giro; sitemap actualizado:', ', '.join('/' + g['slug'] for g in GIROS))
