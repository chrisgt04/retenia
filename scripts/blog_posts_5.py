# Quinta tanda (17-dic-2026): artículo gancho del anuncio de agencias («Comenta NEGOCIO»). Guía de la oportunidad
# (mercado, números) a lo que incluye Retenia para agencias (mismos beneficios, pasos y planes que /agencia) y a
# /agencia/agendar, con gráficas en HTML/CSS (sin JS). Solo datos con fuente; precios = los de la landing de agencias.

# Gráficas y tarjetas en CSS puro; se ven igual en celular (anchos en %).
STYLE = '''<style>
.rx-kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:18px 0}
.rx-kpi{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 14px;text-align:center}
.rx-kpi b{display:block;font-family:'Bricolage Grotesque',sans-serif;font-size:clamp(26px,6vw,38px);line-height:1;color:var(--gd)}
.rx-kpi span{display:block;font-size:14px;color:var(--muted);margin-top:6px;line-height:1.3}
.rx-chart{background:#fff;border:1px solid var(--line);border-radius:20px;padding:18px 18px 12px;margin:18px 0}
.rx-chart h4{margin:0 0 12px;font-size:16px}
.rx-row{margin:0 0 12px}.rx-row .l{display:flex;justify-content:space-between;gap:10px;font-size:15px;margin-bottom:5px}
.rx-row .l b{font-variant-numeric:tabular-nums}
.rx-bar{height:14px;border-radius:999px;background:#eef0ec;overflow:hidden}
.rx-bar i{display:block;height:100%;border-radius:999px;background:var(--g)}
.rx-bar i.d{background:#e8b96b}.rx-bar i.k{background:#0e4a3b}
.rx-src{font-size:13px;color:var(--muted);margin:6px 0 0}
.rx-split{display:flex;height:46px;border-radius:14px;overflow:hidden;font-size:14px;font-weight:600}
.rx-split div{display:flex;align-items:center;justify-content:center;color:#fff;padding:0 8px;white-space:nowrap}
.rx-cols{display:flex;align-items:flex-end;gap:12px;height:210px;margin:8px 0 4px;padding-top:26px}
.rx-cols div{flex:1;background:var(--g);border-radius:12px 12px 4px 4px;position:relative;min-width:0}
.rx-cols div span{position:absolute;top:-24px;left:-6px;right:-6px;text-align:center;font-size:14px;font-weight:700;color:var(--gd)}
.rx-cols-l{display:flex;gap:12px}.rx-cols-l span{flex:1;text-align:center;font-size:13px;color:var(--muted);line-height:1.3}
.rx-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px;margin:18px 0}
.rx-card{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px}
.rx-card i{display:flex;width:38px;height:38px;border-radius:12px;background:#eef6f1;align-items:center;justify-content:center;font-style:normal;font-size:20px;margin-bottom:8px}
.rx-card b{display:block;font-size:17px;margin-bottom:4px}.rx-card p{margin:0;font-size:15px;color:var(--muted);line-height:1.45}
.rx-chips{display:flex;gap:10px;flex-wrap:wrap;margin:10px 0 4px}
.rx-chips span{background:#0e4a3b;color:#fff;border-radius:999px;padding:8px 16px;font-weight:700;font-size:18px}
.rx-demo{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:18px 0}
.rx-msg{background:#dcf8c6;border-radius:16px 16px 16px 4px;padding:12px 14px;font-size:15px;margin-top:8px}
.rx-msg small{display:block;color:var(--muted);font-size:12px;margin-top:4px}
.rx-plans{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:18px 0}
.rx-plan{background:#fff;border:1px solid var(--line);border-radius:20px;padding:18px}
.rx-plan.hi{border:2px solid var(--g)}
.rx-plan h4{margin:0;font-size:18px}.rx-plan .p{font-family:'Bricolage Grotesque',sans-serif;font-size:34px;font-weight:700;margin:6px 0 0}
.rx-plan .p small{font-size:14px;font-weight:500;color:var(--muted)}.rx-plan ul{margin:10px 0 0;padding-left:18px;font-size:15px}
.rx-step{display:flex;gap:12px;align-items:flex-start;margin:12px 0}
.rx-step b{flex:none;width:34px;height:34px;border-radius:50%;background:var(--gd);color:#fff;display:flex;align-items:center;justify-content:center;font-size:15px}
.rx-step p{margin:4px 0 0}
.rx-mid{background:#eef6f1;border-radius:18px;padding:16px 18px;margin:26px 0;display:flex;gap:12px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.rx-mid p{margin:0;font-weight:600}.rx-mid a{background:var(--ink);color:#fff;text-decoration:none;border-radius:999px;padding:12px 18px;font-weight:600;font-size:15px}
@media(max-width:560px){.rx-kpis{grid-template-columns:1fr 1fr}.rx-kpis .rx-kpi:last-child{grid-column:1/-1}.rx-demo,.rx-plans{grid-template-columns:1fr}}
/* Botón fijo abajo que sigue el scroll (aparece tras el primer bloque; se esconde al llegar al botón final). */
.rx-sticky{position:fixed;left:0;right:0;bottom:0;z-index:20;padding:10px 16px calc(10px + env(safe-area-inset-bottom));background:rgba(250,249,245,.94);backdrop-filter:blur(10px);border-top:1px solid var(--line);display:flex;justify-content:center;transform:translateY(110%);transition:transform .35s cubic-bezier(.2,.7,.2,1)}
.rx-sticky.on{transform:none}
.rx-sticky a{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;max-width:520px;min-height:50px;border-radius:999px;background:var(--ink);color:#fff;text-decoration:none;font-weight:700;font-size:17px}
.rx-sticky a small{font-weight:500;opacity:.75;font-size:14px}
body{padding-bottom:76px}
/* Animaciones (solo con JS; sin JS o con «reducir movimiento» todo se ve fijo). */
.rx-js .rx-rv{opacity:0;transform:translateY(22px);transition:opacity .6s ease,transform .6s cubic-bezier(.2,.7,.2,1);transition-delay:var(--d,0s)}
.rx-js .rx-rv.in{opacity:1;transform:none}
.rx-js .rx-bar i,.rx-js .rx-split div{transform:scaleX(0);transform-origin:left;transition:transform 1.1s cubic-bezier(.2,.7,.2,1);transition-delay:var(--d,.15s)}
.rx-js .in .rx-bar i,.rx-js .in .rx-split div{transform:none}
.rx-js .rx-cols div{transform:scaleY(0);transform-origin:bottom;transition:transform 1s cubic-bezier(.2,.7,.2,1);transition-delay:var(--d,.1s)}
.rx-js .in .rx-cols div{transform:none}
.rx-js .rx-msg{opacity:0;transform:translateY(10px) scale(.96);transition:all .45s ease;transition-delay:var(--d,0s)}
.rx-js .in .rx-msg{opacity:1;transform:none}
.rx-chips span{animation:rx-float 3.2s ease-in-out infinite}.rx-chips span:nth-child(2){animation-delay:.4s}.rx-chips span:nth-child(3){animation-delay:.8s}
@keyframes rx-float{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
.rx-mid a{transition:transform .2s}.rx-mid a:hover{transform:translateY(-2px)}
.rx-pulse{animation:rx-pulse 2.2s ease-out infinite}
@keyframes rx-pulse{0%{box-shadow:0 0 0 0 rgba(31,147,113,.45)}70%{box-shadow:0 0 0 14px rgba(31,147,113,0)}100%{box-shadow:0 0 0 0 rgba(31,147,113,0)}}
.rx-toast{display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:10px 14px;margin:14px 0;box-shadow:0 8px 24px rgba(14,26,21,.08);font-size:15px}
.rx-toast i{width:10px;height:10px;border-radius:50%;background:var(--g);flex:none}
.rx-toast b{font-weight:600}.rx-toast span{color:var(--muted);font-size:13px;margin-left:auto;white-space:nowrap}
@media(prefers-reduced-motion:reduce){.rx-js .rx-rv,.rx-js .rx-bar i,.rx-js .rx-split div,.rx-js .rx-cols div,.rx-js .rx-msg{opacity:1!important;transform:none!important;transition:none!important}.rx-chips span,.rx-pulse{animation:none}}
</style>'''

AGENDAR = '/agencia/agendar?utm_source=blog&utm_medium=articulo&utm_campaign=negocio-tarjetas-lealtad'

# Aparecen al hacer scroll (con escalonado), barras y columnas crecen, números cuentan, el aviso de «escaneó» va cambiando.
SCRIPT = '''<div class="rx-sticky" id="rx-sticky"><a href="'''+AGENDAR+'''">Agendar demo <small>· 30 min, gratis</small></a></div>
<script>
(function(){
  var st=document.getElementById('rx-sticky'), first=document.querySelector('.rx-kpis'), last=document.querySelector('.cta-box')||[].slice.call(document.querySelectorAll('.rx-mid')).pop();
  function upd(){ if(!st) return; var y=scrollY+innerHeight, a=first?first.getBoundingClientRect().bottom<0:scrollY>400, b=last?last.getBoundingClientRect().top<innerHeight-60:false; st.classList.toggle('on', a&&!b); }
  addEventListener('scroll',upd,{passive:true}); upd();
  if(!('IntersectionObserver' in window)) return;
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.add('rx-js');
  var sel='.rx-chart,.rx-kpi,.rx-card,.rx-plan,.rx-step,.rx-mid,.rx-toast,.rx-split';
  document.querySelectorAll('.rx-kpis,.rx-grid,.rx-plans,.rx-demo').forEach(function(g){
    [].forEach.call(g.children,function(c,i){c.style.setProperty('--d',(i*0.08)+'s');});
  });
  document.querySelectorAll('.rx-chart').forEach(function(c){
    c.querySelectorAll('.rx-bar i,.rx-cols div,.rx-msg').forEach(function(b,i){b.style.setProperty('--d',(0.15+i*0.15)+'s');});
  });
  function count(el){
    var t=el.textContent, m=t.match(/[\\d,.]+/); if(!m||reduce) return;
    var raw=m[0], to=parseFloat(raw.replace(/,/g,'')), dec=(raw.split('.')[1]||'').length, comma=raw.indexOf(',')>-1;
    if(!isFinite(to)||to===0) return;
    var pre=t.slice(0,m.index), post=t.slice(m.index+raw.length), t0=null, dur=1200;
    function f(n){var s=n.toFixed(dec); if(comma) s=Number(s).toLocaleString('en-US',{minimumFractionDigits:dec,maximumFractionDigits:dec}); return pre+s+post;}
    function step(ts){t0=t0||ts; var k=Math.min(1,(ts-t0)/dur); k=1-Math.pow(1-k,3); el.textContent=f(to*k); if(k<1) requestAnimationFrame(step); else el.textContent=t;}
    el.textContent=f(0); requestAnimationFrame(step);
  }
  var io=new IntersectionObserver(function(es){es.forEach(function(e){
    if(!e.isIntersecting) return; var el=e.target; el.classList.add('in'); io.unobserve(el);
    var nums=[].slice.call(el.querySelectorAll('.rx-cols span,.rx-row .l b')); if(el.matches('.rx-kpi')) nums.push(el.querySelector('b'));
    nums.forEach(function(n){ if(n&&!n.dataset.done){n.dataset.done=1; count(n);} });
  });},{threshold:.25});
  document.querySelectorAll(sel).forEach(function(el){el.classList.add('rx-rv'); io.observe(el);});
  var box=document.querySelector('.rx-toast'), k=0, who=[['María G. escaneó su tarjeta','+1 sello · ahora'],['Nuevo negocio: Iron Gym','activado con tu marca'],['Luis R. ganó su recompensa','hace 1 min'],['Ana P. guardó su tarjeta','Apple Wallet'],['Te extrañamos, Carlos','WhatsApp enviado solo']];
  if(box&&!reduce) setInterval(function(){k=(k+1)%who.length; box.style.opacity=0; setTimeout(function(){box.querySelector('b').textContent=who[k][0]; box.querySelector('span').textContent=who[k][1]; box.style.opacity=1;},250);},2600);
})();
</script>'''



def card(icon, title, text):
    return f'<div class="rx-card"><i>{icon}</i><b>{title}</b><p>{text}</p></div>'


POSTS_5 = [
{
  'slug': 'como-empezar-un-negocio-de-tarjetas-de-lealtad',
  'cover': 1,
  'title': 'Cómo empezar tu propio negocio de tarjetas de lealtad (sin programar y con tu marca)',
  'short_title': 'Cómo empezar tu negocio de tarjetas de lealtad',
  'description': '7 millones de negocios en México y el 92% sin programa de lealtad digital. Véndeles tarjetas de lealtad con tu marca: lo que incluye, cuánto ganas y cómo empezar en 3 pasos.',
  'date': '2026-12-17',
  'audience': 'agencias',
  'answer': 'Vende tarjetas de lealtad y WhatsApp automático con tu marca, sin programar. Pagas un costo fijo en pesos (desde $2,799 al mes), tú pones el precio y te quedas con el margen cada mes.',
  'body': STYLE + f'''
<h2>7 millones de negocios. Casi ninguno tiene lealtad.</h2>
<div class="rx-kpis">
<div class="rx-kpi"><b>7 M</b><span>negocios en México</span></div>
<div class="rx-kpi"><b>95.4%</b><span>son micronegocios</span></div>
<div class="rx-kpi"><b>92%</b><span>sin lealtad digital</span></div>
</div>
<div class="rx-chart"><h4>De cada 100 negocios…</h4>
<div class="rx-split"><div style="width:92%;background:#0e4a3b">92 sin lealtad digital</div><div style="width:8%;background:#7fd9b0;color:#0a100e">8</div></div>
<p class="rx-src">Más de 6 millones de posibles clientes (estimado). Fuentes: INEGI, Censos Económicos 2024; encuesta de Retenia a 10,000 negocios (2026).</p>
</div>

<h2>Por qué el dueño dice que sí</h2>
<div class="rx-chart"><h4>Conseguir un cliente nuevo cuesta hasta 25× más que conservarlo</h4>
<div class="rx-row"><div class="l"><span>Conservar</span><b>1×</b></div><div class="rx-bar"><i style="width:4%"></i></div></div>
<div class="rx-row"><div class="l"><span>Conseguir uno nuevo</span><b>5× a 25×</b></div><div class="rx-bar"><i class="d" style="width:100%"></i></div></div>
<p class="rx-src">Harvard Business Review, «The Value of Keeping the Right Customers» (2014).</p>
</div>
<div class="rx-chart"><h4>+5% de retención = hasta +95% de utilidades</h4>
<div class="rx-row"><div class="l"><span>Escenario bajo</span><b>+25%</b></div><div class="rx-bar"><i style="width:26%"></i></div></div>
<div class="rx-row"><div class="l"><span>Escenario alto</span><b>+95%</b></div><div class="rx-bar"><i class="k" style="width:100%"></i></div></div>
<p class="rx-src">Bain &amp; Company (Frederick Reichheld).</p>
</div>
<div class="rx-kpis">
<div class="rx-kpi"><b>98.6 M</b><span>usan smartphone</span></div>
<div class="rx-kpi"><b>93%</b><span>usan WhatsApp</span></div>
<div class="rx-kpi"><b>0</b><span>apps que descargar</span></div>
</div>
<p class="rx-src">INEGI, ENDUTIH 2024.</p>

<h2>Tu plataforma, con tu marca</h2>
<div class="rx-toast" style="transition:opacity .25s"><i class="rx-pulse"></i><b>María G. escaneó su tarjeta</b><span>+1 sello · ahora</span></div>
<div class="rx-grid">
{card('💵', 'Pagas en pesos', 'Costo fijo en MXN, sin tipo de cambio.')}
{card('🏷️', 'Tu marca', 'Tu nombre, logo y dominio. Sin rastro de Retenia.')}
{card('🌐', 'Tu sitio web', 'Tu página de ventas con tu marca, lista para compartir.')}
{card('🛠️', 'Sin programar', 'Altas desde el panel o por WhatsApp.')}
{card('📲', 'Tarjetas en el wallet', 'Apple y Google Wallet. Sin apps.')}
{card('💬', 'WhatsApp automático', 'Bienvenida, «te extrañamos» y cumpleaños.')}
{card('📊', 'Tablero por negocio', 'Quién vino hoy y sus mejores clientes.')}
{card('🎬', 'Videos de capacitación', 'Tus clientes aprenden solos.')}
</div>

<div class="rx-mid"><p>¿Lo vemos con tu marca?</p><a href="{AGENDAR}">Agendar llamada de 30 min</a></div>

<h2>Se vende solo en la demo</h2>
<div class="rx-demo">
<div class="rx-chart"><h4>Tus mejores clientes</h4>
<div class="rx-row"><div class="l"><span>María G.</span><b>14 visitas</b></div><div class="rx-bar"><i style="width:100%"></i></div></div>
<div class="rx-row"><div class="l"><span>Luis R.</span><b>11 visitas</b></div><div class="rx-bar"><i style="width:79%"></i></div></div>
<div class="rx-row"><div class="l"><span>Ana P.</span><b>9 visitas</b></div><div class="rx-bar"><i style="width:64%"></i></div></div>
<div class="rx-row"><div class="l"><span>Carlos M.</span><b>8 visitas</b></div><div class="rx-bar"><i style="width:57%"></i></div></div>
</div>
<div class="rx-chart"><h4>WhatsApp que se manda solo</h4>
<div class="rx-msg">María, te extrañamos. Hoy tu sello cuenta doble. ☕<small>Enviado solo · ahora</small></div>
<div class="rx-msg">¡Feliz cumpleaños, Luis! 🎂 Tu bebida de hoy va por nuestra cuenta.<small>Enviado solo · ayer</small></div>
</div>
</div>

<h2>Cuánto ganas</h2>
<div class="rx-chips"><span>$799</span><span>$1,499</span><span>$2,999</span></div>
<p class="rx-src" style="margin-bottom:10px">Tú pones el precio por negocio, al mes: desde $799 hasta $3,000.</p>
<div class="rx-chart"><h4>Te queda al mes cobrando $2,999 por negocio</h4>
<div class="rx-cols"><div style="height:8%"><span>$12,196</span></div><div style="height:18%"><span>$26,491</span></div><div style="height:39%"><span>$56,481</span></div><div style="height:100%"><span>$146,451</span></div></div>
<div class="rx-cols-l"><span>5 negocios</span><span>10</span><span>20</span><span>50</span></div>
<p class="rx-src">5 negocios: plan Agencia ($2,799). 10 o más: plan Ilimitado ($3,499). Ejemplo ilustrativo.</p>
</div>
<div class="rx-chart"><h4>Con 20 negocios, según tu precio</h4>
<div class="rx-row"><div class="l"><span>$799</span><b>$12,481/mes</b></div><div class="rx-bar"><i style="width:22%"></i></div></div>
<div class="rx-row"><div class="l"><span>$1,499</span><b>$26,481/mes</b></div><div class="rx-bar"><i style="width:47%"></i></div></div>
<div class="rx-row"><div class="l"><span>$2,999</span><b>$56,481/mes</b></div><div class="rx-bar"><i class="k" style="width:100%"></i></div></div>
</div>
<div class="rx-plans">
<div class="rx-plan"><h4>Agencia</h4><p class="p">$2,799 <small>MXN/mes</small></p><ul><li>5 negocios incluidos</li><li>$150 + IVA por negocio extra</li></ul></div>
<div class="rx-plan hi"><h4>Ilimitado</h4><p class="p">$3,499 <small>MXN/mes</small></p><ul><li>Negocios ilimitados</li><li>Conviene desde 10</li></ul></div>
</div>

<h2>3 pasos</h2>
<div class="rx-step"><b>1</b><p><strong>Agenda una llamada:</strong> configuramos tu marca.</p></div>
<div class="rx-step"><b>2</b><p><strong>Da de alta a tus negocios:</strong> panel o WhatsApp.</p></div>
<div class="rx-step"><b>3</b><p><strong>Cobra cada mes</strong> y quédate el margen.</p></div>

<div class="rx-mid"><p>Lanza tu marca de lealtad este mes.</p><a class="rx-pulse" href="{AGENDAR}">Agendar mi llamada</a></div>
''' + SCRIPT,
  'faq': [
    ('¿Necesito saber programar o tener una agencia?', 'No. Das de alta a tus negocios desde el panel o por WhatsApp. Puedes empezar solo, como emprendedor.'),
    ('¿Mis clientes van a ver la marca Retenia?', 'No. Ven tu nombre, tu logo y tu dominio.'),
    ('¿Cuánto cuesta?', 'Plan Agencia: $2,799 MXN al mes con 5 negocios ($150 + IVA por negocio extra). Plan Ilimitado: $3,499 MXN al mes. Tú decides cuánto cobras.'),
  ],
},
]
