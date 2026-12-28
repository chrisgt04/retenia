#!/usr/bin/env python3
"""Genera el blog estático de retenia.mx (blog/index.html y blog/<slug>.html) y actualiza sitemap.xml.

Uso: python3 scripts/build_blog.py   (los artículos viven en scripts/blog_posts.py)
"""
import html
import json
import re
from datetime import date
from pathlib import Path

from blog_posts import POSTS

ROOT = Path(__file__).resolve().parent.parent
BASE = 'https://retenia.mx'
SAME_AS = ['https://www.instagram.com/retenia.mx/', 'https://www.facebook.com/retenia.mx', 'https://www.linkedin.com/company/retenia/']
MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
PIXEL = re.search(r'  <!-- Meta Pixel -->.*?<!-- End Meta Pixel -->', (ROOT / 'index.html').read_text(), re.S).group(0)

GTM = '''  <!-- Google tag (GTM-N2DQ926B) -->
  <script async src="https://www.googletagmanager.com/gtm.js?id=GTM-N2DQ926B"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){dataLayer.push(arguments);}
    gtag('js', new Date());
  </script>'''

CSS = '''
:root{--g:#1f9371;--gd:#0e4a3b;--mint:#a8ebd3;--ink:#0e1a15;--muted:#46524d;--cream:#faf9f5;--line:#e6e4dc}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--cream);color:var(--ink);font-family:'Instrument Sans',system-ui,sans-serif;font-size:18px;line-height:1.65}
a{color:var(--gd)}img{max-width:100%;height:auto}
.top{position:sticky;top:0;z-index:10;background:rgba(250,249,245,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.top .in{max-width:1100px;margin:0 auto;padding:12px 20px;display:flex;align-items:center;justify-content:space-between;gap:12px}
.top img{height:26px;display:block}.top nav{display:flex;gap:6px;align-items:center;flex-wrap:wrap}
.top nav a{text-decoration:none;color:var(--ink);font-size:15px;font-weight:500;padding:8px 12px;border-radius:999px}
.top nav a.cta{background:var(--ink);color:#fff}
.wrap{max-width:760px;margin:0 auto;padding:28px 20px 64px}
.crumbs{font-size:14px;color:var(--muted)}.crumbs a{color:var(--muted)}
h1{font-family:'Bricolage Grotesque',sans-serif;font-size:clamp(32px,5vw,46px);line-height:1.08;letter-spacing:-.02em;margin:14px 0 10px}
.meta{font-size:14px;color:var(--muted);margin-bottom:22px}
h2{font-family:'Bricolage Grotesque',sans-serif;font-size:27px;line-height:1.2;margin:40px 0 10px;letter-spacing:-.01em}
.answer{background:#fff;border:1px solid var(--line);border-left:5px solid var(--g);border-radius:18px;padding:18px 20px;margin:0 0 26px}
.answer b{display:block;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--gd);margin-bottom:4px}
.disclosure{background:#fff7e6;border-radius:14px;padding:12px 16px;font-size:15px}
table{width:100%;border-collapse:collapse;margin:16px 0;font-size:16px;background:#fff;border-radius:14px;overflow:hidden;display:block;overflow-x:auto}
th,td{text-align:left;padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top}th{background:#eef6f1;font-weight:600}
li{margin:6px 0}code{background:#eef0ec;padding:2px 6px;border-radius:6px;font-size:.9em;overflow-wrap:anywhere}
.cta-box{margin:42px 0;background:linear-gradient(135deg,var(--gd),#0a100e);color:#fff;border-radius:24px;padding:26px}
.cta-box h3{font-family:'Bricolage Grotesque',sans-serif;font-size:26px;margin:0 0 6px}.cta-box p{margin:0 0 16px;color:rgba(255,255,255,.85)}
.btns{display:flex;gap:10px;flex-wrap:wrap}.btn{display:inline-flex;align-items:center;min-height:48px;padding:0 22px;border-radius:999px;font-weight:600;text-decoration:none;font-size:16px}
.btn.g{background:#7fd9b0;color:#0a100e}.btn.w{background:rgba(255,255,255,.12);color:#fff;border:1px solid rgba(255,255,255,.35)}
.faq details{background:#fff;border:1px solid var(--line);border-radius:16px;padding:0 18px;margin:10px 0}
.faq summary{cursor:pointer;font-weight:600;padding:14px 0}.faq details p{margin:0 0 14px;color:var(--muted)}
.related a{display:block;background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 18px;margin:10px 0;text-decoration:none;color:var(--ink);font-weight:600}
.cards{display:grid;gap:14px;margin-top:22px}.card{display:block;background:#fff;border:1px solid var(--line);border-radius:20px;padding:20px;text-decoration:none;color:var(--ink)}
.card span{font-size:13px;color:var(--g);font-weight:600;text-transform:uppercase;letter-spacing:.05em}.card h2{font-size:23px;margin:6px 0}.card p{margin:0;color:var(--muted);font-size:16px}
.cover{display:block;width:100%;height:auto;border-radius:22px;margin:0 0 22px;aspect-ratio:1200/630;object-fit:cover}
.card img{display:block;width:100%;height:auto;border-radius:14px;margin-bottom:12px;aspect-ratio:1200/630;object-fit:cover}
figure.giro{margin:8px 0 12px;display:flex;justify-content:center;background:radial-gradient(circle at 50% 70%,#cfeee0 0%,#eef6f1 60%,transparent 61%);border-radius:22px}
figure.giro img{height:240px;width:auto}
.wide{max-width:1100px}.wide .cards{grid-template-columns:repeat(auto-fill,minmax(320px,1fr))}.wide .card h2{font-size:21px}
footer{border-top:1px solid var(--line);font-size:14px;color:var(--muted)}footer .in{max-width:1100px;margin:0 auto;padding:22px 20px;display:flex;gap:14px;flex-wrap:wrap;justify-content:space-between}footer a{color:var(--muted)}
@media(max-width:640px){body{font-size:17px}.top nav a:not(.cta){display:none}h2{font-size:24px}}
'''


def esc(s):
    return html.escape(s, quote=True)


def fecha(d):
    y, m, dd = map(int, d.split('-'))
    return f'{dd} de {MESES[m - 1]} de {y}'


def head(title, desc, path, og='/assets/og/home.png', ld=None, kind='article'):
    lds = ''.join(f'\n  <script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
{GTM}
  <title>{esc(title)}</title>
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="description" content="{esc(desc)}">
  <link rel="canonical" href="{BASE}{path}">
  <meta property="og:type" content="{kind}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{BASE}{path}">
  <meta property="og:image" content="{BASE}{og}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:site_name" content="Retenia">
  <meta property="og:locale" content="es_MX">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/assets/favicon.png?v=2">
  <link rel="apple-touch-icon" href="/assets/favicon.png?v=2">
  <link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@700&family=Instrument+Sans:wght@400;500;600&display=swap" onload="this.onload=null;this.rel='stylesheet'">
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@700&family=Instrument+Sans:wght@400;500;600&display=swap"></noscript>
  <style>{CSS}</style>{lds}
{PIXEL}
  <script src="/assets/track.js" defer></script>
</head>
<body>
<header class="top"><div class="in"><a href="/" aria-label="Retenia, inicio"><img src="/assets/logo-dark.png" alt="Retenia" width="110" height="26"></a>
<nav><a href="/blog">Blog</a><a href="/#precios">Precios</a><a href="/agencia">Para agencias</a><a class="cta" href="/agendar">Agendar demo</a></nav></div></header>
'''


FOOT = '''<footer><div class="in"><span>© 2026 Retenia · Hecho en México</span><span><a href="/">Inicio</a> · <a href="/cafeterias">Cafeterías</a> · <a href="/restaurantes">Restaurantes</a> · <a href="/esteticas">Estéticas</a> · <a href="/gimnasios">Gimnasios</a> · <a href="/consultorios">Consultorios</a> · <a href="/giros">Más giros</a> · <a href="/menu-digital">Menú digital</a> · <a href="/agenda-de-citas">Agenda de citas</a> · <a href="/tarjeta-de-suscripcion">Paquetes de clases</a> · <a href="/tipos-de-tarjeta">Tipos de tarjeta</a> · <a href="/comparativa">Comparativas</a> · <a href="/blog">Blog</a> · <a href="/agencia">Para agencias</a> · <a href="/privacidad">Aviso de privacidad</a> · <a href="https://www.instagram.com/retenia.mx/" rel="me noopener" target="_blank">Instagram</a> · <a href="https://www.facebook.com/retenia.mx" rel="me noopener" target="_blank">Facebook</a> · <a href="https://www.linkedin.com/company/retenia/" rel="me noopener" target="_blank">LinkedIn</a></span></div></footer>
</body>
</html>
'''


def cta(audience):
    if audience == 'plazas':
        return ('<div class="cta-box"><h3>Tu plaza en 3D, con tus tiendas, rutas y ofertas</h3><p>Mapa en el celular del visitante, tarjeta de la plaza en Wallet y datos de cada visita. Sin apps.</p>'
                '<div class="btns"><a class="btn g" href="/agendar">Agendar demo gratis</a><a class="btn w" href="/plazas">Ver Retenia Plazas</a></div></div>')
    if audience == 'agencias':
        return ('<div class="cta-box"><h3>Lanza tu marca de lealtad este mes</h3><p>Tu nombre, tu logo y tu dominio. Tú pones el precio y te quedas con el margen.</p>'
                '<div class="btns"><a class="btn g" href="/agencia/agendar">Agendar llamada</a><a class="btn w" href="/agencia">Ver Retenia para agencias</a></div></div>')
    return ('<div class="cta-box"><h3>Haz que tus clientes regresen desde este mes</h3><p>Tarjeta en Apple y Google Wallet + WhatsApp automático. Prueba gratis y sin contratos.</p>'
            '<div class="btns"><a class="btn g" href="https://club.retenia.mx/registro?origen=web">Crear mi tarjeta</a><a class="btn w" href="/agendar">Agendar demo gratis</a></div></div>')


def build_post(p):
    path = f'/blog/{p["slug"]}'
    org = {'@type': 'Organization', 'name': 'Retenia', 'url': f'{BASE}/', 'logo': {'@type': 'ImageObject', 'url': f'{BASE}/assets/logo.png'}, 'sameAs': SAME_AS}
    ld = [
        {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': p['title'], 'description': p['description'],
         'datePublished': p['date'], 'dateModified': p.get('updated', p['date']), 'inLanguage': 'es-MX',
         'mainEntityOfPage': f'{BASE}{path}', 'image': f'{BASE}/blog/img/{p["slug"]}.jpg',
         'author': {'@type': 'Organization', 'name': 'Equipo Retenia', 'url': f'{BASE}/'}, 'publisher': org},
        {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]},
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Inicio', 'item': f'{BASE}/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Blog', 'item': f'{BASE}/blog'},
            {'@type': 'ListItem', 'position': 3, 'name': p['short_title'], 'item': f'{BASE}{path}'}]},
    ]
    related = [x for x in POSTS if x['slug'] != p['slug'] and x['audience'] == p['audience']][:3] or [x for x in POSTS if x['slug'] != p['slug']][:3]
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in p['faq'])
    rel = ''.join(f'<a href="/blog/{x["slug"]}">{esc(x["short_title"])} →</a>' for x in related)
    cover = f'<img class="cover" src="/blog/img/{p["slug"]}.jpg" alt="{esc(p["short_title"])}" width="1200" height="630">'
    out = head(p['title'], p['description'], path, f'/blog/img/{p["slug"]}.jpg', ld) + f'''<main class="wrap">
<nav class="crumbs" aria-label="Migas de pan"><a href="/">Inicio</a> › <a href="/blog">Blog</a> › {esc(p["short_title"])}</nav>
<article>
<h1>{esc(p["title"])}</h1>
<p class="meta">Por el equipo de Retenia · {fecha(p["date"])}</p>
{cover}
<div class="answer"><b>Respuesta corta</b>{p["answer"]}</div>
{p["body"].strip()}
{cta(p["audience"])}
<section class="faq"><h2>Preguntas frecuentes</h2>{faq}</section>
</article>
<section class="related"><h2>Sigue leyendo</h2>{rel}</section>
</main>
''' + FOOT
    (ROOT / 'blog').mkdir(exist_ok=True)
    (ROOT / 'blog' / f'{p["slug"]}.html').write_text(out)


def build_index():
    ld = [{'@context': 'https://schema.org', '@type': 'Blog', 'name': 'Blog de Retenia', 'url': f'{BASE}/blog', 'inLanguage': 'es-MX',
           'blogPost': [{'@type': 'BlogPosting', 'headline': p['title'], 'url': f'{BASE}/blog/{p["slug"]}', 'datePublished': p['date']} for p in POSTS]}]
    cards = ''.join(f'<a class="card" href="/blog/{p["slug"]}"><img src="/blog/img/{p["slug"]}.jpg" alt="" width="1200" height="630" loading="lazy"><span>{"Para agencias" if p["audience"] == "agencias" else "Para plazas" if p["audience"] == "plazas" else "Para negocios"}</span><h2>{esc(p["title"])}</h2><p>{esc(p["description"])}</p></a>' for p in POSTS)
    out = head('Blog de Retenia: tarjetas de lealtad y clientes que regresan', 'Guías prácticas para negocios y agencias en México: tarjetas de lealtad digitales, programas por giro, precios y cómo hacer que tus clientes regresen.', '/blog', ld=ld, kind='website') + f'''<main class="wrap wide">
<h1>Blog de Retenia</h1>
<p class="meta">Guías prácticas para que tus clientes regresen: tarjetas de lealtad digitales, ideas por giro, precios y marca blanca para agencias.</p>
<div class="cards">{cards}</div>
{cta("negocios")}
</main>
''' + FOOT
    (ROOT / 'blog' / 'index.html').write_text(out)


def update_sitemap():
    today = date.today().isoformat()
    sm = ROOT / 'sitemap.xml'
    s = re.sub(r'\s*<url><loc>https://retenia\.mx/blog[^<]*</loc>.*?</url>', '', sm.read_text(), flags=re.S)
    urls = [f'  <url><loc>{BASE}/blog</loc><lastmod>{today}</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>']
    urls += [f'  <url><loc>{BASE}/blog/{p["slug"]}</loc><lastmod>{p.get("updated", p["date"])}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>' for p in POSTS]
    sm.write_text(s.replace('</urlset>', '\n'.join(urls) + '\n</urlset>'))


if __name__ == '__main__':
    import sys
    if '--json' in sys.argv:
        print(json.dumps([{k: p.get(k) for k in ('slug', 'short_title', 'cover', 'audience')} for p in POSTS], ensure_ascii=False))
        sys.exit()
    for p in POSTS:
        build_post(p)
    build_index()
    update_sitemap()
    print(f'{len(POSTS)} artículos + índice; sitemap actualizado')
