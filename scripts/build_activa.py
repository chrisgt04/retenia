#!/usr/bin/env python3
"""retenia.mx/activa: página para dueños que ya tienen su tarjeta pero aún no mandan avisos (llegan desde el push de
activación o por WhatsApp). Tres pasos y el botón a su panel. Con ?n=<slug> los botones abren directo esa pantalla de su
negocio. No se indexa (es para clientes, no para Google).

Uso: python3 scripts/build_activa.py
"""
from build_blog import ROOT, FOOT, head

PANEL = 'https://club.retenia.mx'
WA = 'https://wa.me/528128790466?text=' + 'Hola%2C%20quiero%20ayuda%20para%20mandar%20mi%20primer%20aviso%20en%20Retenia'

CSS = '''<style>
.ac{max-width:720px}
.ac-hero{display:grid;grid-template-columns:minmax(0,1fr) 200px;gap:28px;align-items:center;margin:8px 0 10px}
.ac-hero p.lead{font-size:19px;color:var(--muted);margin:0 0 18px}
.ac-phone{width:200px;height:360px;border-radius:38px;background:#0e1a15;padding:9px;box-shadow:0 24px 50px -24px rgba(0,0,0,.5);margin:0 auto}
.ac-screen{height:100%;border-radius:30px;background:linear-gradient(160deg,#2b4a3f,#0e1a15);padding:42px 10px 10px;position:relative;overflow:hidden}
.ac-time{color:#fff;text-align:center;font:600 44px/1 'Bricolage Grotesque',sans-serif;opacity:.95}.ac-date{color:#dfeee7;text-align:center;font-size:12px;margin-top:4px}
.ac-notif{position:absolute;left:10px;right:10px;top:150px;background:rgba(255,255,255,.92);border-radius:16px;padding:10px 11px;font-size:12px;line-height:1.35;color:#0e1a15;animation:ac-in 4s ease-in-out infinite}
.ac-notif b{display:flex;align-items:center;gap:6px;font-size:11.5px}.ac-notif b i{width:16px;height:16px;border-radius:4px;background:var(--g);display:inline-block}
.ac-notif small{float:right;color:#777;font-size:10px}
@keyframes ac-in{0%,8%{transform:translateY(-18px);opacity:0}16%,88%{transform:none;opacity:1}100%{opacity:0}}
.ac-steps{counter-reset:s;display:grid;gap:14px;margin:18px 0}
.ac-step{background:#fff;border:1px solid var(--line);border-radius:20px;padding:18px 20px;display:grid;grid-template-columns:40px minmax(0,1fr);gap:14px}
.ac-step>span{width:40px;height:40px;border-radius:50%;background:var(--gd);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700}
.ac-step h3{margin:2px 0 4px;font-size:19px}.ac-step p{margin:0;color:var(--muted);font-size:16px}
.ac-step a.go{display:inline-flex;margin-top:10px;font-weight:600;font-size:15px}
.ac-ex{background:#eef6f1;border-radius:14px;padding:10px 14px;margin-top:10px;font-size:15px}
.ac-ex b{display:block;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--gd)}
.ac-help{margin:26px 0;text-align:center;color:var(--muted);font-size:15px}
@media(max-width:640px){.ac-hero{grid-template-columns:1fr}.ac-phone{order:-1;width:170px;height:300px}.ac-notif{top:120px}}
@media(prefers-reduced-motion:reduce){.ac-notif{animation:none}}
</style>'''

JS = '''<script>
(function(){
  var n=(new URLSearchParams(location.search).get('n')||'').toLowerCase();
  if(!/^[a-z0-9-]{2,60}$/.test(n))return;
  document.querySelectorAll('[data-p]').forEach(function(a){a.href='%s/negocio/'+n+'/'+a.getAttribute('data-p');});
})();
</script>''' % PANEL


def page():
    title = 'Manda tu primer aviso | Retenia'
    desc = 'Tu tarjeta ya está lista. Así mandas tu primer aviso a tus clientes, pones tu QR en caja y prendes los mensajes automáticos.'
    top = head(title, desc, '/activa', kind='website').replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n  <meta name="viewport"', 1)
    out = top + CSS + f'''<main class="wrap ac">
<section class="ac-hero">
<div>
<h1>Así le llega un aviso a tus clientes</h1>
<p class="lead">Tu tarjeta ya funciona. Con un aviso, tus clientes reciben en su celular tu promoción o un recordatorio para volver. Es gratis, ilimitado y sin WhatsApp.</p>
<div class="btns"><a class="btn g" style="background:var(--ink);color:#fff" data-p="mensajes" href="{PANEL}/login">Mandar mi primer aviso</a></div>
</div>
<div class="ac-phone" aria-hidden="true"><div class="ac-screen"><div class="ac-time">10:24</div><div class="ac-date">martes</div>
<div class="ac-notif"><b><i></i>Tu negocio<small>ahora</small></b>Te falta 1 sello para tu premio. ¿Te esperamos hoy?</div></div></div>
</section>

<h2>3 pasos para que tus clientes regresen</h2>
<div class="ac-steps">
<div class="ac-step"><span>1</span><div><h3>Manda tu primer aviso</h3>
<p>En tu panel entra a <b>Mensajes push</b>, escribe tu mensaje y toca <b>Enviar</b>. Les llega a todos los que tienen tu tarjeta.</p>
<div class="ac-ex"><b>Ideas para empezar</b>«Esta semana tu sello cuenta doble» · «Te falta 1 sello para tu premio» · «Hoy tenemos promoción: ven por ella»</div>
<a class="go" data-p="mensajes" href="{PANEL}/login">Ir a Mensajes push →</a></div></div>
<div class="ac-step"><span>2</span><div><h3>Pon tu QR en caja</h3>
<p>Entre más clientes tengan tu tarjeta, más gente recibe tus avisos. En <b>Tarjetas</b> descarga tu QR, imprímelo y ponlo donde pagan. Invítalos: «¿Ya tienes tu tarjeta? Escanea aquí».</p>
<a class="go" data-p="tarjetas" href="{PANEL}/login">Descargar mi QR →</a></div></div>
<div class="ac-step"><span>3</span><div><h3>Prende los mensajes automáticos</h3>
<p>En <b>Automatizaciones</b> activa la bienvenida, el «te extrañamos» para quien deja de venir y el de cumpleaños: se mandan solos. Vienen desde el plan Growth; si tienes otro plan, mándalos tú a mano desde Mensajes push.</p>
<a class="go" data-p="automatizaciones" href="{PANEL}/login">Prender automáticos →</a></div></div>
</div>

<p class="ac-help">¿Te ayudamos? <a href="{WA}">Escríbenos por WhatsApp</a> y lo hacemos contigo en 5 minutos.</p>
</main>
{JS}
''' + FOOT
    (ROOT / 'activa.html').write_text(out)


if __name__ == '__main__':
    page()
    print('activa.html generado')
