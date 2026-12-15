#!/usr/bin/env python3
"""Genera las páginas de funciones de retenia.mx (/<slug>.html) con el diseño de los giros y las agrega a sitemap.xml.

Uso: python3 scripts/build_funciones.py   (el contenido vive en scripts/funciones.py)
"""
import re
from datetime import date

from build_blog import BASE, FOOT, ROOT, SAME_AS, esc, head
from build_giros import CSS as GIRO_CSS, SIGNUP
from funciones import FUNCIONES
from tarjetas import TARJETAS

# Tipos de tarjeta (incluye la de suscripción, que vive en FUNCIONES) para el índice /tipos-de-tarjeta.
TIPOS = TARJETAS + [f for f in FUNCIONES if f['slug'] == 'tarjeta-de-suscripcion']

CSS = GIRO_CSS.replace('</style>', '''.feat{display:grid;gap:12px}.feat div{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 18px}
.feat h3{margin:0 0 4px;font-size:18px}.feat p{margin:0;color:var(--muted);font-size:16px}
@media(min-width:860px){.feat{grid-template-columns:repeat(3,1fr)}}
</style>''')


def build(f):
    path = f'/{f["slug"]}'
    group = TIPOS if f in TIPOS else FUNCIONES
    others = ''.join(f'<a href="/{x["slug"]}">{esc(x["name"])}</a>' for x in group if x['slug'] != f['slug'])
    more = 'Más tipos de tarjeta' if group is TIPOS else 'Más funciones de Retenia'
    giros = ''.join(f'<a href="/{s}">{esc(n)}</a>' for s, n in f['giros'])
    ld = [
        {'@context': 'https://schema.org', '@type': 'WebPage', 'name': f['title'], 'description': f['description'], 'url': f'{BASE}{path}', 'inLanguage': 'es-MX',
         'about': {'@type': 'SoftwareApplication', 'name': f'Retenia · {f["name"]}', 'applicationCategory': 'BusinessApplication', 'operatingSystem': 'iOS, Android, Web',
                   'featureList': [t for t, _ in f['features']],
                   'offers': {'@type': 'Offer', 'price': '178', 'priceCurrency': 'MXN', 'description': 'Incluido en el plan Inicio (por mes, más IVA) y en todos los planes; prueba gratis'}},
         'publisher': {'@type': 'Organization', 'name': 'Retenia', 'url': f'{BASE}/', 'logo': f'{BASE}/assets/logo.png', 'sameAs': SAME_AS}},
        {'@context': 'https://schema.org', '@type': 'HowTo', 'name': f'Cómo usar {f["name"].lower()} de Retenia', 'inLanguage': 'es-MX',
         'step': [{'@type': 'HowToStep', 'position': i + 1, 'name': t, 'text': d} for i, (t, d) in enumerate(f['steps'])]},
        {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in f['faq']]},
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Inicio', 'item': f'{BASE}/'},
            {'@type': 'ListItem', 'position': 2, 'name': f['name'], 'item': f'{BASE}{path}'}]},
    ]
    price = (f'<div class="price"><div><b>Incluido en tu plan · desde $5 pesos al día</b><small>Plan Inicio con pago anual, más IVA · prueba gratis · sin contratos</small></div>'
             f'<div class="btns"><a class="btn d" href="{SIGNUP}">Pruébalo gratis</a><a class="btn" style="border:1.5px solid var(--ink);color:var(--ink)" href="/#precios">Ver planes</a></div></div>')
    feats = ''.join(f'<div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t, d in f['features'])
    steps = ''.join(f'<li><b>{esc(t)}.</b> {esc(d)}</li>' for t, d in f['steps'])
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in f['faq'])
    out = head(f['title'], f['description'], path, ld=ld, kind='website').replace('</head>', CSS + '\n</head>', 1) + f'''<main class="wrap wide">
<nav class="crumbs" aria-label="Migas de pan"><a href="/">Inicio</a> › {esc(f["name"])}</nav>
<section class="g-hero">
<div><h1>{esc(f["h1"])}</h1><div class="answer"><b>En corto</b>{f["answer"]}</div></div>
<figure><img src="/heroimages/{f["img"]}.webp" alt="" width="169" height="300" fetchpriority="high"></figure>
</section>
{price}
<h2>Qué incluye</h2>
<div class="feat">{feats}</div>
<h2>Cómo empezar</h2>
<ol>{steps}</ol>
<p>Y todo se conecta con tu programa de lealtad: tarjetas de sellos, puntos o cashback en Apple y Google Wallet, y mensajes para que tus clientes regresen.</p>
<div class="cta-box"><h3>Actívalo hoy en tu negocio</h3><p>Incluido en tu plan de Retenia. Desde $5 pesos al día, más IVA.</p>
<div class="btns"><a class="btn g" href="{SIGNUP}">Pruébalo gratis</a><a class="btn w" href="/agendar">Agendar demo gratis</a></div></div>
<section class="faq"><h2>Preguntas frecuentes</h2>{faq}</section>
<section><h2>Ideal para</h2><div class="giros">{giros}</div><h2>{more}</h2><div class="giros">{others}<a href="/tipos-de-tarjeta">Todos los tipos de tarjeta</a><a href="/comparativa">Comparativas</a><a href="/blog">Blog</a></div></section>
</main>
''' + FOOT
    (ROOT / f'{f["slug"]}.html').write_text(out)


def build_index():
    """/tipos-de-tarjeta: los 9 tipos en una página, con su explicación corta y liga a la página de cada uno."""
    plain = lambda s: re.sub(r'<[^>]+>', '', s)
    cards = ''.join(f'<a class="card" href="/{t["slug"]}"><span>Tipo de tarjeta</span><h2>{esc(t["name"])}</h2><p>{esc(plain(t["answer"]))}</p></a>' for t in TIPOS)
    ld = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Tipos de tarjeta de lealtad de Retenia', 'url': f'{BASE}/tipos-de-tarjeta', 'inLanguage': 'es-MX',
           'hasPart': [{'@type': 'WebPage', 'name': t['name'], 'url': f'{BASE}/{t["slug"]}'} for t in TIPOS]},
          {'@context': 'https://schema.org', '@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': t['name'], 'url': f'{BASE}/{t["slug"]}'} for i, t in enumerate(TIPOS)]}]
    out = head('Tipos de tarjeta de lealtad: sellos, puntos, cashback y más | Retenia', 'Los 9 tipos de tarjeta de lealtad de Retenia y cómo funciona cada uno: sellos, puntos, cashback, membresía, cupones, regalo, referidos, descuento y suscripción.', '/tipos-de-tarjeta', ld=ld, kind='website') + f'''<main class="wrap">
<nav class="crumbs" aria-label="Migas de pan"><a href="/">Inicio</a> › Tipos de tarjeta</nav>
<h1>Tipos de tarjeta de lealtad</h1>
<div class="answer"><b>En corto</b>Con Retenia eliges el tipo de tarjeta que mejor va con tu negocio; todas viven en Apple Wallet o Google Wallet de tus clientes, sin apps, y se escanean desde tu celular. Puedes tener varias a la vez según tu plan.</div>
<div class="cards">{cards}</div>
<p style="margin-top:22px"><a href="/blog/ideas-programa-de-lealtad-por-giro">¿Cuál elegir? Ideas por giro →</a></p>
</main>
''' + FOOT
    (ROOT / 'tipos-de-tarjeta.html').write_text(out)


def update_sitemap():
    today = date.today().isoformat()
    sm = ROOT / 'sitemap.xml'
    s = sm.read_text()
    s = re.sub(rf'\s*<url><loc>{re.escape(BASE)}/tipos-de-tarjeta</loc>.*?</url>', '', s, flags=re.S)
    for f in FUNCIONES + TARJETAS:
        s = re.sub(rf'\s*<url><loc>{re.escape(BASE)}/{f["slug"]}</loc>.*?</url>', '', s, flags=re.S)
    urls = [f'  <url><loc>{BASE}/{f["slug"]}</loc><lastmod>{today}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>' for f in FUNCIONES + TARJETAS]
    urls.append(f'  <url><loc>{BASE}/tipos-de-tarjeta</loc><lastmod>{today}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>')
    sm.write_text(s.replace('</urlset>', '\n'.join(urls) + '\n</urlset>'))


if __name__ == '__main__':
    for f in FUNCIONES + TARJETAS:
        build(f)
    build_index()
    update_sitemap()
    print(f'{len(FUNCIONES)} funciones + {len(TARJETAS)} tipos de tarjeta + /tipos-de-tarjeta')
