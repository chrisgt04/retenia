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

from build_blog import BASE, ROOT, esc, head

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


CSS_DOCS = '''<style>
body.docs{font-size:16px;line-height:1.65;background:#fff}
.dk-top{position:sticky;top:0;z-index:30;height:60px;background:rgba(255,255,255,.94);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.dk-top .in{height:100%;display:flex;align-items:center;gap:14px;padding:0 20px}
.dk-brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink)}.dk-brand img{height:24px;display:block}
.dk-pill{font-size:13px;font-weight:600;color:var(--gd);background:#e3f4ec;border-radius:999px;padding:3px 10px}
.dk-links{margin-left:auto;display:flex;gap:4px;align-items:center}
.dk-links a{font-size:14px;font-weight:500;color:var(--ink);text-decoration:none;padding:7px 12px;border-radius:999px}.dk-links a:hover{background:#f2f1ec}
.dk-links a.cta{background:var(--ink);color:#fff}
.dk-menu{display:none;margin-left:auto;border:1px solid var(--line);background:#fff;border-radius:10px;height:38px;padding:0 12px;font:600 14px 'Instrument Sans',sans-serif;color:var(--ink);align-items:center;gap:6px}
.dk-grid{display:grid;grid-template-columns:270px minmax(0,1fr);max-width:1320px;margin:0 auto}
.dk-side{position:sticky;top:60px;height:calc(100vh - 60px);overflow-y:auto;border-right:1px solid var(--line);padding:22px 14px 40px;background:#fcfcfa}
.dk-side h4{font-size:12px;letter-spacing:.07em;text-transform:uppercase;color:var(--muted);margin:18px 10px 6px;font-weight:600}.dk-side h4:first-child{margin-top:0}
.dk-side a{display:flex;align-items:center;gap:8px;font-size:14.5px;color:var(--ink);text-decoration:none;padding:6px 10px;border-radius:8px;line-height:1.35}
.dk-side a:hover{background:#f1f0ea}.dk-side a.on{background:#e3f4ec;color:var(--gd);font-weight:600}
.dk-m{font:700 10.5px/1 ui-monospace,SFMono-Regular,Menlo,monospace;border-radius:5px;padding:4px 5px;min-width:38px;text-align:center;flex:none}
.dk-m.GET{background:#ddf3ea;color:#11704f}.dk-m.POST{background:#e2ecff;color:#2450a8}
.dk-main{min-width:0;padding:36px 48px 80px;max-width:900px}
.dk-main h1{font-size:clamp(30px,4vw,40px);margin:4px 0 10px}
.dk-lead{font-size:18px;color:var(--muted);margin:0 0 22px}
.dk-main h2{font-size:26px;margin:0 0 10px;padding-top:8px}
.dk-main h3{font-size:17px;margin:26px 0 8px}
.dk-sec{padding:34px 0;border-top:1px solid var(--line);scroll-margin-top:70px}.dk-sec:first-of-type{border-top:0;padding-top:0}
.dk-sec h3{scroll-margin-top:76px}
.dk-ep-head{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:6px}
.dk-ep-head .dk-m{font-size:12px;padding:6px 8px}.dk-ep-head code{font-size:15px;background:none;padding:0;color:var(--ink);font-weight:600}
.dk-cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:18px 0}
.dk-card{display:block;border:1px solid var(--line);border-radius:14px;padding:16px;text-decoration:none;color:var(--ink);background:#fff}
.dk-card:hover{border-color:var(--g)}.dk-card b{display:block;font-size:15.5px}.dk-card span{font-size:14px;color:var(--muted)}
.dk-kv{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:14px 0}
.dk-kv div{border:1px solid var(--line);border-radius:12px;padding:12px 14px;background:#fcfcfa}.dk-kv small{display:block;font-size:12px;color:var(--muted);margin-bottom:2px}
.dk-kv code{background:none;padding:0;font-size:13.5px;word-break:break-all}
.dk-params{border:1px solid var(--line);border-radius:14px;margin:10px 0 18px;overflow:hidden}
.dk-param{padding:12px 16px;border-top:1px solid var(--line)}.dk-param:first-child{border-top:0}
.dk-param .n{font:600 14px ui-monospace,SFMono-Regular,Menlo,monospace}.dk-param .t{font-size:12.5px;color:var(--muted);margin-left:8px}
.dk-param .r{font-size:11.5px;font-weight:600;color:#b4501f;background:#fdeee4;border-radius:999px;padding:2px 8px;margin-left:8px}
.dk-param p{margin:3px 0 0;font-size:14.5px;color:var(--muted)}
.dk-code{background:#0e1a15;border-radius:14px;margin:10px 0 18px;overflow:hidden}
.dk-code .bar{display:flex;align-items:center;justify-content:space-between;padding:8px 10px 8px 16px;border-bottom:1px solid rgba(255,255,255,.08);font-size:12.5px;color:#9fb5ab;font-weight:500}
.dk-code button{background:rgba(255,255,255,.08);border:0;color:#e8f3ee;border-radius:7px;padding:5px 10px;font:500 12px 'Instrument Sans',sans-serif;cursor:pointer}
.dk-code pre{margin:0;padding:14px 16px;overflow-x:auto;color:#e8f3ee;font-size:13.5px;line-height:1.55}
.dk-code pre code{background:none;padding:0;color:inherit;font-size:inherit;overflow-wrap:normal}
.dk-main table{display:table;font-size:14.5px;border:1px solid var(--line);border-radius:14px;overflow:hidden}
.dk-main th{background:#f6f6f2}.dk-main td code{white-space:nowrap}
.dk-note{background:#f3faf6;border:1px solid #cdeadd;border-radius:12px;padding:12px 16px;font-size:15px;margin:14px 0}
.dk-main .faq details{border-radius:12px}
.dk-foot{border-top:1px solid var(--line);margin-top:40px;padding-top:20px;font-size:14px;color:var(--muted);display:flex;gap:16px;flex-wrap:wrap}
.dk-foot a{color:var(--muted)}
.dk-shade{display:none}
@media(max-width:960px){
  .dk-grid{grid-template-columns:1fr}.dk-links{display:none}.dk-menu{display:inline-flex}
  .dk-side{position:fixed;top:60px;left:0;bottom:0;height:auto;width:min(86vw,320px);z-index:40;transform:translateX(-100%);transition:transform .2s}
  body.nav-open .dk-side{transform:none;box-shadow:0 10px 40px rgba(0,0,0,.12)}
  body.nav-open .dk-shade{display:block;position:fixed;inset:60px 0 0;background:rgba(14,26,21,.35);z-index:35}
  .dk-main{padding:26px 16px 60px}
  .dk-cards,.dk-kv{grid-template-columns:1fr}
}
</style>'''

JS_DOCS = '''<script>
(function(){
  var b=document.body;
  document.querySelector('.dk-menu').addEventListener('click',function(){b.classList.toggle('nav-open')});
  document.querySelector('.dk-shade').addEventListener('click',function(){b.classList.remove('nav-open')});
  var links=[].slice.call(document.querySelectorAll('.dk-side a[href^="#"]'));
  links.forEach(function(a){a.addEventListener('click',function(){b.classList.remove('nav-open')})});
  document.querySelectorAll('.dk-code button').forEach(function(btn){btn.addEventListener('click',function(){
    var t=btn.closest('.dk-code').querySelector('code').innerText;
    (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){btn.textContent='Copiado';setTimeout(function(){btn.textContent='Copiar'},1500)}).catch(function(){});
  })});
  var map={};links.forEach(function(a){map[a.getAttribute('href').slice(1)]=a});
  var targets=Object.keys(map).map(function(id){return document.getElementById(id)}).filter(Boolean);
  function spy(){
    var cur=targets[0];
    for(var i=0;i<targets.length;i++){if(targets[i].getBoundingClientRect().top<120)cur=targets[i];}
    if((window.innerHeight+window.scrollY)>=document.body.scrollHeight-4)cur=targets[targets.length-1];
    links.forEach(function(a){a.classList.remove('on')});
    if(cur){var a=map[cur.id];a.classList.add('on');var s=document.querySelector('.dk-side');var r=a.getBoundingClientRect(),sr=s.getBoundingClientRect();if(r.top<sr.top||r.bottom>sr.bottom)a.scrollIntoView({block:'nearest'});}
  }
  window.addEventListener('scroll',spy,{passive:true});spy();
})();
</script>'''

REPO = 'https://github.com/chrisgt04/tarjeta-lealtad-wallet'


def code(src, label):
    return f'<div class="dk-code"><div class="bar"><span>{esc(label)}</span><button type="button">Copiar</button></div><pre><code>{esc(src)}</code></pre></div>'


def ptype(n):
    return 'number' if n == 'monto' else 'integer' if n in ('sellos', 'renovar_dias', 'recompensa', 'hito') else 'string'


def params_html(e):
    if not e['params']:
        return '<p class="dk-note">No lleva parámetros: solo la llave en el encabezado.</p>'
    rows = ''
    for n, where, d in e['params']:
        names = n.split(' | ')
        t = ' o '.join(sorted({ptype(x) for x in names}))
        req = d.startswith('Obligatorio') or ' | ' in n
        rows += f'<div class="dk-param"><span class="n">{esc(n)}</span><span class="t">{t} · {"query" if where == "query" else "body"}</span>{"<span class=r>requerido</span>" if req else ""}<p>{esc(d)}</p></div>'
    return f'<div class="dk-params">{rows}</div>'


def page():
    side_eps = ''.join(f'<a href="#{e["id"]}"><span class="dk-m {e["method"]}">{e["method"]}</span>{esc(e["summary"])}</a>' for e in ENDPOINTS)
    side = f'''<aside class="dk-side" aria-label="Contenido de la documentación">
<h4>Empezar</h4><a href="#introduccion">Introducción</a><a href="#inicio-rapido">Inicio rápido</a><a href="#autenticacion">Autenticación</a><a href="#respuestas">Respuestas y errores</a>
<h4>API REST</h4>{side_eps}
<h4>IA y agentes (MCP)</h4><a href="#mcp">Servidor MCP</a><a href="#gemini">Gemini</a><a href="#claude">Claude</a><a href="#chatgpt">ChatGPT y otros</a><a href="#herramientas">Herramientas</a>
<h4>Recursos</h4><a href="#openapi">OpenAPI</a><a href="#codigo-abierto">Generador de código abierto</a><a href="#faq">Preguntas frecuentes</a>
</aside>'''
    eps = ''
    for e in ENDPOINTS:
        eps += f'''<section class="dk-sec" id="{e['id']}"><div class="dk-ep-head"><span class="dk-m {e['method']}">{e['method']}</span><code>{e['path']}</code></div>
<h2>{esc(e['summary'])}</h2><p>{esc(e['desc'])}</p>
<h3>Parámetros</h3>{params_html(e)}
<h3>Solicitud</h3>{code(e['curl'], 'cURL')}
<h3>Respuesta</h3>{code(json.dumps(e['resp'], ensure_ascii=False, indent=2), '200 · application/json')}</section>'''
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
    top = head(title, desc, '/developers', ld=ld, kind='website').split('<body>')[0]
    out = top + CSS_DOCS + f'''<body class="docs">
<header class="dk-top"><div class="in"><a class="dk-brand" href="/" aria-label="Retenia, inicio"><img src="/assets/logo-dark.png" alt="Retenia" width="102" height="24"></a><span class="dk-pill">Docs</span>
<nav class="dk-links"><a href="#inicio-rapido">Inicio rápido</a><a href="/developers/openapi.json">OpenAPI</a><a href="{REPO}">GitHub</a><a class="cta" href="https://club.retenia.mx/login">Abrir panel</a></nav>
<button class="dk-menu" type="button" aria-label="Abrir menú">☰ Menú</button></div></header>
<div class="dk-shade"></div>
<div class="dk-grid">{side}
<main class="dk-main">
<section class="dk-sec" id="introduccion">
<h1>API de Retenia</h1>
<p class="dk-lead">Conecta tu punto de venta, tu página web o tu IA con el programa de lealtad de tu negocio: registra clientes, suma visitas o compras y canjea recompensas en tarjetas de Apple Wallet y Google Wallet.</p>
<div class="dk-cards">
<a class="dk-card" href="#inicio-rapido"><b>Inicio rápido</b><span>Tu primera llamada en 3 pasos.</span></a>
<a class="dk-card" href="#sumar-visita"><b>Sumar una compra</b><span>Cada venta suma sola a la tarjeta.</span></a>
<a class="dk-card" href="#mcp"><b>Conectar una IA</b><span>Gemini, Claude o ChatGPT con MCP.</span></a>
<a class="dk-card" href="#openapi"><b>OpenAPI 3.1</b><span>Para agentes, Postman y generadores.</span></a>
</div>
</section>

<section class="dk-sec" id="inicio-rapido"><h2>Inicio rápido</h2>
<ol><li>Entra al panel de tu negocio en <a href="https://club.retenia.mx/login">club.retenia.mx</a> → <b>Integraciones</b> → <b>Crear llave</b>.</li>
<li>Guarda la llave como una contraseña (empieza con <code>rtn_neg_</code>).</li>
<li>Prueba la primera llamada:</li></ol>
{code(f'curl {API}/tarjetas \\\n  -H "Authorization: Bearer rtn_neg_TU_LLAVE"', 'cURL')}
</section>

<section class="dk-sec" id="autenticacion"><h2>Autenticación</h2>
<p>Todas las llamadas llevan la llave del negocio en el encabezado <code>Authorization</code>.</p>
<div class="dk-kv"><div><small>URL base</small><code>{API}</code></div><div><small>Encabezado</small><code>Authorization: Bearer rtn_neg_…</code></div></div>
<ul><li>Cada llave opera solo sobre su negocio. Revócala desde Integraciones si se comparte por error.</li>
<li>Agencias con marca blanca: la misma API funciona con el dominio propio de la agencia.</li></ul>
</section>

<section class="dk-sec" id="respuestas"><h2>Respuestas y errores</h2>
<p>Todas las respuestas son JSON. Montos en pesos mexicanos (<code>185.50</code>), teléfonos a 10 dígitos y fechas <code>AAAA-MM-DD</code>.</p>
{code('{ "ok": true, "data": { … } }\n{ "ok": false, "error": "Ya sumó hoy" }', 'Formato')}
<table><tr><th>Código</th><th>Significado</th></tr>{errs}</table>
<p class="dk-note">Para no duplicar una venta si reintentas, manda <code>clave</code> con un id único de la venta.</p>
</section>

{eps}

<section class="dk-sec" id="mcp"><h2>Servidor MCP para IA</h2>
<p>Con la misma llave, una IA consulta y opera el programa de lealtad en palabras: «¿cuántos sellos tiene Ana?», «súmale una visita de $200 al 5512345678», «canjea su premio». Antes de cambiar datos, la IA confirma con la persona.</p>
<div class="dk-kv"><div><small>Servidor MCP (HTTP)</small><code>{MCP}</code></div><div><small>Encabezado</small><code>Authorization: Bearer rtn_neg_…</code></div></div>
<h3 id="gemini">Gemini CLI</h3><p>En <code>~/.gemini/settings.json</code>:</p>{code(gemini, 'settings.json')}
<h3 id="claude">Claude</h3><p>Claude Code (terminal):</p>{code(f'claude mcp add --transport http retenia {MCP} \\\n  --header "Authorization: Bearer rtn_neg_TU_LLAVE"', 'Terminal')}
<p>Claude Desktop, Cursor y otros clientes con archivo de configuración:</p>{code(desktop, 'JSON')}
<h3 id="chatgpt">ChatGPT y otros</h3><p>En los clientes que permiten agregar un conector o servidor MCP remoto, usa la URL del servidor y el encabezado de autorización de arriba.</p>
<h3 id="herramientas">Herramientas</h3><table><tr><th>Herramienta</th><th>Qué hace</th></tr>{tools}</table>
</section>

<section class="dk-sec" id="openapi"><h2>OpenAPI</h2>
<p>La especificación completa en OpenAPI 3.1, para importarla en Gemini (function calling), agentes, Postman o generadores de código.</p>
<div class="dk-kv"><div><small>Archivo</small><code><a href="/developers/openapi.json">retenia.mx/developers/openapi.json</a></code></div><div><small>Versión</small><code>OpenAPI 3.1.0 · API 1.0.0</code></div></div>
</section>

<section class="dk-sec" id="codigo-abierto"><h2>Generador de código abierto</h2>
<p><a href="{REPO}">tarjeta-lealtad-wallet</a> (MIT) genera tarjetas de lealtad estáticas para Apple Wallet y Google Wallet con tus propias credenciales. Útil para experimentar; para tarjetas que se actualizan solas, escáner, WhatsApp y panel, usa Retenia. <a href="/blog/como-crear-una-tarjeta-de-lealtad-gratis-codigo-abierto">Ver la guía</a>.</p>
</section>

<section class="dk-sec faq" id="faq"><h2>Preguntas frecuentes</h2>{faq}</section>
<div class="dk-foot"><span>© Retenia</span><a href="/">retenia.mx</a><a href="/blog">Blog</a><a href="/agendar">Agendar demo</a><a href="https://club.retenia.mx/registro?origen=developers">Crear cuenta</a></div>
</main></div>
{JS_DOCS}
</body>
</html>
'''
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
