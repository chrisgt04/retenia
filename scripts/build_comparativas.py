#!/usr/bin/env python3
"""Genera /comparativa (índice) y /comparativa/<slug> con el diseño del blog, y los agrega a sitemap.xml.

Uso: python3 scripts/build_comparativas.py   (contenido en scripts/comparativas.py)
"""
import re
from datetime import date

from build_blog import BASE, FOOT, ROOT, SAME_AS, esc, head
from build_giros import SIGNUP
from comparativas import COMPARATIVAS

OUT = ROOT / 'comparativa'


def build(c):
    path = f'/comparativa/{c["slug"]}'
    other = c['name'].split(' vs ')[-1]
    rows = ''.join(f'<tr><td>{esc(k)}</td><td>{esc(a)}</td><td>{esc(b)}</td></tr>' for k, a, b in c['rows'])
    head_a, head_b = ('Retenia', other) if ' vs ' in c['name'] else ('Digital', 'Papel')
    if c['slug'].startswith('tarjeta-digital'):
        head_a, head_b = 'Tarjeta digital', 'Tarjeta de papel'
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in c['faq'])
    ld = [
        {'@context': 'https://schema.org', '@type': 'Article', 'headline': c['title'], 'description': c['description'], 'url': f'{BASE}{path}', 'inLanguage': 'es-MX',
         'datePublished': '2026-12-11', 'dateModified': date.today().isoformat(),
         'author': {'@type': 'Organization', 'name': 'Retenia', 'url': f'{BASE}/'},
         'publisher': {'@type': 'Organization', 'name': 'Retenia', 'url': f'{BASE}/', 'logo': {'@type': 'ImageObject', 'url': f'{BASE}/assets/logo.png'}, 'sameAs': SAME_AS}},
        {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in c['faq']]},
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Inicio', 'item': f'{BASE}/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Comparativas', 'item': f'{BASE}/comparativa'},
            {'@type': 'ListItem', 'position': 3, 'name': c['name'], 'item': f'{BASE}{path}'}]},
    ]
    others = ''.join(f'<a href="/comparativa/{x["slug"]}">{esc(x["name"])}</a>' for x in COMPARATIVAS if x['slug'] != c['slug'])
    out = head(c['title'], c['description'], path, ld=ld, kind='article') + f'''<main class="wrap">
<nav class="crumbs" aria-label="Migas de pan"><a href="/">Inicio</a> › <a href="/comparativa">Comparativas</a> › {esc(c["name"])}</nav>
<h1>{esc(c["title"].split(':')[0])}</h1>
<p class="meta">Actualizado el 11 de diciembre de 2026 · Escrito por el equipo de Retenia</p>
<div class="answer"><b>En corto</b>{c["answer"]}</div>
<p class="disclosure">Esta comparativa la hace Retenia. De otras plataformas solo ponemos lo que publican en su sitio; donde dice «Consultar», no lo pudimos verificar: pregúntalo directamente.</p>
<h2>Frente a frente</h2>
<table><thead><tr><th></th><th>{esc(head_a)}</th><th>{esc(head_b)}</th></tr></thead><tbody>{rows}</tbody></table>
{c["body"]}
<div class="cta-box"><h3>Pruébalo con tu negocio</h3><p>Desde $5 pesos al día, más IVA. Sin contratos.</p>
<div class="btns"><a class="btn g" href="{SIGNUP}">Prueba gratis</a><a class="btn w" href="/agendar">Agendar demo gratis</a></div></div>
<section class="faq"><h2>Preguntas frecuentes</h2>{faq}</section>
<section class="related"><h2>Más comparativas</h2>{others}<a href="/blog/mejores-plataformas-tarjetas-de-lealtad-mexico">Las mejores plataformas de tarjetas de lealtad en México →</a></section>
</main>
''' + FOOT
    OUT.mkdir(exist_ok=True)
    (OUT / f'{c["slug"]}.html').write_text(out)


def build_index():
    cards = ''.join(f'<a class="card" href="/comparativa/{c["slug"]}"><span>Comparativa</span><h2>{esc(c["name"])}</h2><p>{esc(c["description"])}</p></a>' for c in COMPARATIVAS)
    ld = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Comparativas de Retenia', 'url': f'{BASE}/comparativa', 'inLanguage': 'es-MX',
           'hasPart': [{'@type': 'Article', 'headline': c['title'], 'url': f'{BASE}/comparativa/{c["slug"]}'} for c in COMPARATIVAS]}]
    out = head('Comparativas: Retenia frente a otras opciones | Retenia', 'Compara Retenia con otras plataformas de tarjetas de lealtad y con la tarjeta de papel: precios publicados y funciones, de forma honesta.', '/comparativa', ld=ld, kind='website') + f'''<main class="wrap">
<nav class="crumbs" aria-label="Migas de pan"><a href="/">Inicio</a> › Comparativas</nav>
<h1>Comparativas</h1><p>Retenia frente a otras opciones, con precios publicados y sin letras chiquitas.</p>
<div class="cards">{cards}<a class="card" href="/blog/tarjeta-de-sellos-papel-vs-digital"><span>Guía</span><h2>Tarjeta de sellos de papel vs digital</h2><p>Costo, fraude, datos del cliente y cuánto regresan: la comparación completa.</p></a><a class="card" href="/blog/mejores-plataformas-tarjetas-de-lealtad-mexico"><span>Guía</span><h2>Las mejores plataformas de tarjetas de lealtad en México</h2><p>Precios publicados de cada opción y para quién es cada una.</p></a></div>
</main>
''' + FOOT
    (ROOT / 'comparativa.html').write_text(out)


def update_sitemap():
    today = date.today().isoformat()
    sm = ROOT / 'sitemap.xml'
    s = sm.read_text()
    s = re.sub(rf'\s*<url><loc>{re.escape(BASE)}/comparativa[^<]*</loc>.*?</url>', '', s, flags=re.S)
    urls = [f'  <url><loc>{BASE}/comparativa</loc><lastmod>{today}</lastmod><changefreq>monthly</changefreq><priority>0.6</priority></url>']
    urls += [f'  <url><loc>{BASE}/comparativa/{c["slug"]}</loc><lastmod>{today}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>' for c in COMPARATIVAS]
    sm.write_text(s.replace('</urlset>', '\n'.join(urls) + '\n</urlset>'))


if __name__ == '__main__':
    for c in COMPARATIVAS:
        build(c)
    build_index()
    update_sitemap()
    print(f'{len(COMPARATIVAS)} comparativas + índice /comparativa')
