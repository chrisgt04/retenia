#!/usr/bin/env python3
"""Genera la documentación pública de la API de Retenia: /developers (una sola página, fácil de leer para personas e
IAs como Gemini, ChatGPT o Claude) y /developers/openapi.json (OpenAPI 3.1, para importar en herramientas y agentes).
La fuente de verdad es el código de la plataforma (src/app/api/v1 y src/lib/company-api.server.ts); si cambia, actualizar
aquí y volver a correr. También agrega /developers al sitemap.

Uso: python3 scripts/build_developers.py
"""
import json
import re
from datetime import date

from build_blog import BASE, ROOT, FOOT, esc, head

API = 'https://club.retenia.mx/api/v1'
MCP = 'https://club.retenia.mx/api/mcp/negocio'

# ── Datos de cada endpoint (los mismos que la documentación del panel, en Integraciones) ──
ENDPOINTS = [
    {
        'id': 'listar-tarjetas', 'method': 'GET', 'path': '/tarjetas', 'op': 'listarTarjetas',
        'summary': 'Listar tarjetas', 'desc': 'Las tarjetas (programas de lealtad) del negocio: sellos, puntos, cashback, cupón…, si están activas y su liga de registro.',
        'params': [],
        'curl': f'curl {API}/tarjetas \\\n  -H "Authorization: Bearer rtn_neg_TU_LLAVE"',
        'resp': {'ok': True, 'data': [{'id': '946bdb50-…', 'nombre': 'Club del café', 'tipo': 'stamp', 'tipo_nombre': 'Sellos', 'activa': True, 'liga_registro': 'https://club.retenia.mx/c/mi-negocio?t=946bdb50-…'}]},
    },
    {
        'id': 'buscar-cliente', 'method': 'GET', 'path': '/clientes', 'op': 'buscarCliente',
        'summary': 'Buscar cliente', 'desc': 'Un cliente con todas sus tarjetas, su saldo y sus recompensas disponibles. Se busca por teléfono o por el serial de su tarjeta.',
        'params': [('telefono', 'query', 'Teléfono a 10 dígitos. Uno de telefono o serial.'), ('serial', 'query', 'Serial de la tarjeta (el código del QR).')],
        'curl': f'curl "{API}/clientes?telefono=5512345678" \\\n  -H "Authorization: Bearer rtn_neg_TU_LLAVE"',
        'resp': {'ok': True, 'data': {'cliente': {'id': '…', 'nombre': 'Ana López', 'telefono': '5512345678', 'correo': None, 'cumpleanos': '1990-05-14', 'desde': '2026-11-02T18:20:00Z'},
                 'tarjetas': [{'serial': '1c5e6a3afc3b6a7d459f1900', 'tarjeta_id': '946bdb50-…', 'tarjeta': 'Club del café', 'tipo': 'stamp', 'tipo_nombre': 'Sellos', 'saldo': '7 sellos', 'detalle': '3 para tu premio', 'recompensas_disponibles': 0, 'ultima_visita': '2026-12-20T17:05:00Z', 'desde': '2026-11-02T18:20:00Z', 'liga_tarjeta': 'https://club.retenia.mx/p/1c5e6a3afc3b6a7d459f1900'}]}},
    },
    {
        'id': 'registrar-cliente', 'method': 'POST', 'path': '/clientes', 'op': 'registrarCliente',
        'summary': 'Registrar cliente', 'desc': 'Registra a un cliente y le da su tarjeta. Si ya la tenía, regresa la misma con nuevo: false. Responde la liga para que la agregue a Apple Wallet o Google Wallet.',
        'params': [('telefono', 'body', 'Obligatorio, 10 dígitos.'), ('nombre', 'body', 'Opcional.'), ('correo', 'body', 'Opcional.'), ('cumpleanos', 'body', 'Opcional, AAAA-MM-DD.'), ('tarjeta_id', 'body', 'Opcional. Si no se manda, la primera tarjeta activa del negocio.')],
        'curl': f'curl -X POST {API}/clientes \\\n  -H "Authorization: Bearer rtn_neg_TU_LLAVE" -H "Content-Type: application/json" \\\n  -d \'{{"telefono":"5512345678","nombre":"Ana López"}}\'',
        'resp': {'ok': True, 'data': {'nuevo': True, 'cliente_id': '…', 'serial': '1c5e6a3afc3b6a7d459f1900', 'tarjeta': 'Club del café', 'liga_tarjeta': 'https://club.retenia.mx/p/1c5e6a3afc3b6a7d459f1900'}},
    },
    {
        'id': 'sumar-visita', 'method': 'POST', 'path': '/visitas', 'op': 'sumarVisita',
        'summary': 'Sumar visita o compra', 'desc': 'Suma una visita o compra con las mismas reglas que el escáner de caja (compra mínima, máximo por día, premios y avisos al Wallet): sellos, puntos o cashback según la tarjeta. En tarjeta de regalo carga saldo; en membresía renueva.',
        'params': [('telefono | serial', 'body', 'Quién (uno de los dos).'), ('monto', 'body', 'Monto de la compra en pesos. Obligatorio en puntos, cashback y regalo.'), ('sellos', 'body', 'Sellos a sumar (tarjeta de sellos; por defecto 1).'), ('producto', 'body', 'Qué compró (opcional, para métricas).'), ('renovar_dias', 'body', 'Membresía: días a renovar.'), ('tarjeta_id', 'body', 'Si el cliente tiene varias tarjetas.'), ('sucursal_id', 'body', 'Sucursal donde fue la compra (opcional).'), ('clave', 'body', 'Opcional: id único de la venta (8–60 caracteres). Si reintentas con la misma clave no se duplica.')],
        'curl': f'curl -X POST {API}/visitas \\\n  -H "Authorization: Bearer rtn_neg_TU_LLAVE" -H "Content-Type: application/json" \\\n  -d \'{{"telefono":"5512345678","monto":185.50,"producto":"Combo","clave":"venta-10234"}}\'',
        'resp': {'ok': True, 'data': {'mensaje': '+1 sello', 'tarjeta': {'serial': '1c5e6a3afc3b6a7d459f1900', 'cliente': 'Ana López', 'tarjeta': 'Club del café', 'tipo': 'stamp', 'saldo': {'sellos': 8, 'puntos': 0, 'pesos': 0}, 'recompensas_disponibles': 0, 'liga_tarjeta': 'https://club.retenia.mx/p/1c5e6a3afc3b6a7d459f1900'}}},
    },
    {
        'id': 'canjear', 'method': 'POST', 'path': '/canjes', 'op': 'canjear',
        'summary': 'Canjear recompensa', 'desc': 'Canjea la recompensa del cliente: el premio de la tarjeta de sellos o cupón, un nivel de puntos, un monto de cashback o saldo de regalo, o un premio intermedio.',
        'params': [('telefono | serial', 'body', 'Quién (uno de los dos).'), ('recompensa', 'body', 'Puntos: índice del nivel a canjear (0 = el primero).'), ('monto', 'body', 'Cashback o tarjeta de regalo: pesos a usar.'), ('hito', 'body', 'Sellos: número de sello del premio intermedio.'), ('tarjeta_id', 'body', 'Si el cliente tiene varias tarjetas.'), ('clave', 'body', 'Opcional: id único para no duplicar si reintentas.')],
        'curl': f'curl -X POST {API}/canjes \\\n  -H "Authorization: Bearer rtn_neg_TU_LLAVE" -H "Content-Type: application/json" \\\n  -d \'{{"telefono":"5512345678"}}\'',
        'resp': {'ok': True, 'data': {'mensaje': 'Recompensa canjeada', 'tarjeta': {'serial': '1c5e6a3afc3b6a7d459f1900', 'cliente': 'Ana López', 'tarjeta': 'Club del café', 'tipo': 'stamp', 'saldo': {'sellos': 0, 'puntos': 0, 'pesos': 0}, 'recompensas_disponibles': 0, 'liga_tarjeta': 'https://club.retenia.mx/p/1c5e6a3afc3b6a7d459f1900'}}},
    },
]

ERRORS = [('400', 'Faltan datos o vienen mal (por ejemplo, el teléfono no tiene 10 dígitos).'), ('401', 'Llave inválida o revocada.'),
          ('402', 'El negocio está en pausa por falta de pago.'), ('404', 'Cliente o tarjeta no encontrados.'),
          ('422', 'La regla de la tarjeta no lo permite (por ejemplo «Ya sumó hoy» o «Aún no tiene premio»); el motivo viene en error.'), ('500', 'Error interno; reintenta (usa clave para no duplicar).')]

TOOLS = [('listar_tarjetas', 'Las tarjetas del negocio.'), ('buscar_cliente', 'Un cliente por teléfono o serial, con saldos.'),
         ('registrar_cliente', 'Registra a un cliente y le da su tarjeta.'), ('sumar_visita', 'Suma una visita o compra.'), ('canjear', 'Canjea una recompensa.')]

FAQ = [
    ('¿Cómo obtengo una llave de la API de Retenia?', 'En el panel de tu negocio, en Integraciones, con el botón «Crear llave». La llave empieza con rtn_neg_ y se manda en el encabezado Authorization: Bearer.'),
    ('¿La API sirve para conectar mi punto de venta?', 'Sí. Cada venta puede sumar sola a la tarjeta del cliente con POST /visitas, con las mismas reglas que el escáner de caja.'),
    ('¿Puedo usar Retenia con Gemini, ChatGPT o Claude?', 'Sí. El servidor MCP de Retenia (https://club.retenia.mx/api/mcp/negocio) se conecta con la misma llave en Gemini CLI, Claude, ChatGPT (conectores) y otros clientes MCP. También hay un archivo OpenAPI en https://retenia.mx/developers/openapi.json.'),
    ('¿Cómo evito sumar dos veces la misma venta?', 'Manda el campo clave con un id único de la venta. Si reintentas con la misma clave, no se duplica.'),
    ('¿En qué formato van los montos y teléfonos?', 'Montos en pesos mexicanos (por ejemplo 185.50) y teléfonos a 10 dígitos.'),
    ('¿Las agencias con marca blanca pueden usar la API?', 'Sí. Cada negocio crea su llave en su panel; si la agencia tiene dominio propio, la URL base también funciona con ese dominio.'),
]


def openapi():
    def schema_for(e):
        props, req = {}, []
        for name, where, d in e['params']:
            if where != 'body':
                continue
            for n in name.split(' | '):
                t = 'number' if n == 'monto' else 'integer' if n in ('sellos', 'renovar_dias', 'recompensa', 'hito') else 'string'
                props[n] = {'type': t, 'description': d}
            if name == 'telefono' and 'Obligatorio' in d:
                req.append('telefono')
        s = {'type': 'object', 'properties': props}
        if req:
            s['required'] = req
        return s
    paths = {}
    for e in ENDPOINTS:
        op = {'operationId': e['op'], 'summary': e['summary'], 'description': e['desc'], 'security': [{'llave': []}],
              'responses': {'200': {'description': 'OK', 'content': {'application/json': {'example': e['resp']}}},
                            **{c: {'$ref': f'#/components/responses/E{c}'} for c, _ in ERRORS if c in ('400', '401', '402', '404', '422')}}}
        q = [{'name': n, 'in': 'query', 'required': False, 'schema': {'type': 'string'}, 'description': d} for n, w, d in e['params'] if w == 'query']
        if q:
            op['parameters'] = q
        if e['method'] == 'POST':
            op['requestBody'] = {'required': True, 'content': {'application/json': {'schema': schema_for(e)}}}
        paths.setdefault(e['path'], {})[e['method'].lower()] = op
    return {
        'openapi': '3.1.0',
        'info': {'title': 'API de Retenia', 'version': '1.0.0',
                 'description': 'API REST para tarjetas de lealtad en Apple Wallet y Google Wallet de un negocio en Retenia: registrar clientes, sumar visitas o compras y canjear recompensas. Montos en pesos mexicanos; teléfonos a 10 dígitos. Respuestas JSON {ok, data} o {ok:false, error}.',
                 'contact': {'name': 'Retenia', 'url': f'{BASE}/developers', 'email': 'hola@retenia.mx'}},
        'servers': [{'url': API}],
        'externalDocs': {'url': f'{BASE}/developers'},
        'components': {
            'securitySchemes': {'llave': {'type': 'http', 'scheme': 'bearer', 'description': 'Llave del negocio (rtn_neg_…), creada en el panel en Integraciones.'}},
            'responses': {f'E{c}': {'description': d, 'content': {'application/json': {'example': {'ok': False, 'error': d}}}} for c, d in ERRORS},
        },
        'paths': paths,
    }


CSS_EXTRA = '''<style>
.dv-wrap{max-width:900px}.dv-wrap td,.dv-wrap li,.dv-wrap p{overflow-wrap:anywhere}.dv-ep td:first-child{white-space:normal!important}
.dv-toc{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 8px}.dv-toc a{background:#fff;border:1px solid var(--line);border-radius:999px;padding:7px 14px;text-decoration:none;color:var(--ink);font-size:15px}
pre{background:#0e1a15;color:#e8f3ee;border-radius:16px;padding:16px 18px;overflow-x:auto;font-size:14px;line-height:1.5;margin:10px 0 18px}
pre code{background:none;padding:0;color:inherit;font-size:inherit}
.dv-ep{background:#fff;border:1px solid var(--line);border-radius:20px;padding:18px 20px;margin:18px 0}
.dv-ep h3{margin:0;font-size:20px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.dv-m{font:600 13px/1 ui-monospace,monospace;color:#fff;border-radius:8px;padding:6px 9px}.dv-m.GET{background:#1f9371}.dv-m.POST{background:#0e4a3b}
.dv-p{font-family:ui-monospace,monospace;font-size:16px}
.dv-ep table{font-size:15px}.dv-ep td:first-child{font-family:ui-monospace,monospace;white-space:nowrap}
.dv-box{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:14px 0}.dv-box div{background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px}
.dv-box small{display:block;color:var(--muted);font-size:13px}.dv-box code{word-break:break-all}
@media(max-width:600px){.dv-box{grid-template-columns:1fr}}
</style>'''


def page():
    toc = ''.join(f'<a href="#{a}">{t}</a>' for a, t in [('empezar', 'Empezar'), ('autenticacion', 'Llave'), ('endpoints', 'Endpoints'), ('errores', 'Errores'), ('mcp', 'IA (MCP)'), ('openapi', 'OpenAPI')])
    eps = ''
    for e in ENDPOINTS:
        rows = ''.join(f'<tr><td>{esc(n)}</td><td>{esc(d)}</td></tr>' for n, w, d in e['params'])
        tbl = f'<table><tr><th>Campo</th><th>Descripción</th></tr>{rows}</table>' if rows else ''
        eps += f'''<section class="dv-ep" id="{e['id']}"><h3><span class="dv-m {e['method']}">{e['method']}</span><span class="dv-p">{e['path']}</span> · {esc(e['summary'])}</h3>
<p>{esc(e['desc'])}</p>{tbl}<pre><code>{esc(e['curl'])}</code></pre><p><b>Respuesta</b></p><pre><code>{esc(json.dumps(e['resp'], ensure_ascii=False, indent=2))}</code></pre></section>'''
    errs = ''.join(f'<tr><td><code>{c}</code></td><td>{esc(d)}</td></tr>' for c, d in ERRORS)
    tools = ''.join(f'<tr><td><code>{n}</code></td><td>{esc(d)}</td></tr>' for n, d in TOOLS)
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQ)
    gemini = json.dumps({'mcpServers': {'retenia': {'httpUrl': MCP, 'headers': {'Authorization': 'Bearer rtn_neg_TU_LLAVE'}}}}, indent=2)
    desktop = json.dumps({'mcpServers': {'retenia': {'command': 'npx', 'args': ['mcp-remote', MCP, '--header', 'Authorization: Bearer rtn_neg_TU_LLAVE']}}}, indent=2)
    title = 'API de Retenia: documentación para desarrolladores e IA (REST, MCP y OpenAPI)'
    desc = 'Documentación de la API de Retenia: registra clientes, suma visitas y canjea recompensas de tarjetas de lealtad en Apple y Google Wallet desde tu punto de venta, tu web o tu IA (Gemini, ChatGPT, Claude) con MCP y OpenAPI.'
    ld = [{'@context': 'https://schema.org', '@type': 'TechArticle', 'headline': title, 'description': desc, 'inLanguage': 'es-MX', 'url': f'{BASE}/developers',
           'dateModified': date.today().isoformat(), 'author': {'@type': 'Organization', 'name': 'Retenia', 'url': f'{BASE}/'}},
          {'@context': 'https://schema.org', '@type': 'WebAPI', 'name': 'API de Retenia', 'description': 'API REST y servidor MCP para tarjetas de lealtad en Apple Wallet y Google Wallet.',
           'documentation': f'{BASE}/developers', 'url': API, 'provider': {'@type': 'Organization', 'name': 'Retenia', 'url': f'{BASE}/'}},
          {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}]
    out = head(title, desc, '/developers', ld=ld, kind='website') + CSS_EXTRA + f'''<main class="wrap dv-wrap">
<nav class="crumbs" aria-label="Migas de pan"><a href="/">Inicio</a> › Desarrolladores</nav>
<h1>API de Retenia</h1>
<p class="meta">REST, MCP y OpenAPI · para tu punto de venta, tu web o tu IA</p>
<div class="answer"><b>Respuesta corta</b>La API de Retenia permite a un negocio registrar clientes, sumar visitas o compras y canjear recompensas de sus tarjetas de lealtad en Apple Wallet y Google Wallet. Se usa con una llave del negocio (<code>Authorization: Bearer rtn_neg_…</code>) en <code>{API}</code>, o desde una IA como Gemini, ChatGPT o Claude con el servidor MCP <code>{MCP}</code>.</div>
<div class="dv-toc">{toc}</div>

<h2 id="empezar">Empezar en 3 pasos</h2>
<ol><li>Entra al panel de tu negocio en <a href="https://club.retenia.mx/login">club.retenia.mx</a> → <b>Integraciones</b> → <b>Crear llave</b>.</li>
<li>Guarda la llave como una contraseña (empieza con <code>rtn_neg_</code>).</li>
<li>Prueba la primera llamada:</li></ol>
<pre><code>curl {API}/tarjetas \\
  -H "Authorization: Bearer rtn_neg_TU_LLAVE"</code></pre>

<h2 id="autenticacion">Llave y formato</h2>
<div class="dv-box"><div><small>URL base</small><code>{API}</code></div><div><small>Encabezado</small><code>Authorization: Bearer rtn_neg_…</code></div></div>
<ul><li>Cada llave opera solo sobre su negocio. Revócala desde Integraciones si se comparte por error.</li>
<li>Respuestas JSON: <code>{{"ok": true, "data": …}}</code> o <code>{{"ok": false, "error": "…"}}</code>.</li>
<li>Montos en pesos mexicanos (<code>185.50</code>); teléfonos a 10 dígitos; fechas <code>AAAA-MM-DD</code>.</li>
<li>Agencias con marca blanca: la misma API funciona con el dominio propio de la agencia.</li></ul>

<h2 id="endpoints">Endpoints</h2>
{eps}

<h2 id="errores">Errores</h2>
<table><tr><th>Código</th><th>Significado</th></tr>{errs}</table>

<h2 id="mcp">Conectar una IA (MCP): Gemini, ChatGPT, Claude</h2>
<p>Con la misma llave, una IA consulta y opera el programa de lealtad en palabras: «¿cuántos sellos tiene Ana?», «súmale una visita de $200 al 5512345678», «canjea su premio». Antes de cambiar datos, la IA debe confirmar con la persona.</p>
<div class="dv-box"><div><small>Servidor MCP (HTTP)</small><code>{MCP}</code></div><div><small>Encabezado</small><code>Authorization: Bearer rtn_neg_…</code></div></div>
<h3>Gemini CLI</h3><p>En <code>~/.gemini/settings.json</code>:</p><pre><code>{esc(gemini)}</code></pre>
<h3>Claude Code</h3><pre><code>claude mcp add --transport http retenia {MCP} \\
  --header "Authorization: Bearer rtn_neg_TU_LLAVE"</code></pre>
<h3>Claude Desktop, Cursor y otros</h3><pre><code>{esc(desktop)}</code></pre>
<h3>ChatGPT</h3><p>En los clientes que permiten agregar un conector o servidor MCP remoto, usa la URL del servidor y el encabezado de autorización de arriba.</p>
<h3>Herramientas</h3><table><tr><th>Herramienta</th><th>Qué hace</th></tr>{tools}</table>

<h2 id="openapi">OpenAPI</h2>
<p>La especificación completa en OpenAPI 3.1, para importarla en Gemini (function calling), agentes, Postman o generadores de código: <a href="/developers/openapi.json">retenia.mx/developers/openapi.json</a>.</p>

<section class="faq"><h2>Preguntas frecuentes</h2>{faq}</section>
<div class="cta-box"><h3>¿Aún no tienes Retenia?</h3><p>Crea tu tarjeta de lealtad y conecta tu sistema el mismo día.</p><div class="btns"><a class="btn g" href="https://club.retenia.mx/registro?origen=developers">Crear mi cuenta</a><a class="btn w" href="/agendar">Agendar demo</a></div></div>
</main>
''' + FOOT
    (ROOT / 'developers.html').write_text(out)
    (ROOT / 'developers').mkdir(exist_ok=True)
    (ROOT / 'developers' / 'openapi.json').write_text(json.dumps(openapi(), ensure_ascii=False, indent=2) + '\n')


def update_sitemap():
    sm = ROOT / 'sitemap.xml'
    s = re.sub(r'\s*<url><loc>https://retenia\.mx/developers</loc>.*?</url>', '', sm.read_text(), flags=re.S)
    url = f'  <url><loc>{BASE}/developers</loc><lastmod>{date.today().isoformat()}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>'
    sm.write_text(s.replace('</urlset>', url + '\n</urlset>'))


if __name__ == '__main__':
    page()
    update_sitemap()
    print('developers.html, developers/openapi.json y sitemap generados')
