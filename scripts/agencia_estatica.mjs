// Convierte agencia.html (bundle de 1.1 MB que se arma en el navegador) en HTML plano: misma página ya armada,
// imágenes y fuente como archivos en assets/agencia/, sin el runtime del bundle. Respaldo en agencia.bundle.html.
// Uso (con `python3 -m http.server 8765` corriendo en la raíz del repo):  node scripts/agencia_estatica.mjs
import { createRequire } from 'node:module';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { mkdirSync, readFileSync, writeFileSync, copyFileSync, existsSync, unlinkSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const require = createRequire(resolve(root, '../retenia-platform/package.json'));
const { chromium } = require('@playwright/test');
const SRC = existsSync(resolve(root, 'agencia.bundle.html')) ? 'agencia.bundle.html' : 'agencia.html';
const OUT = resolve(root, 'assets/agencia');
mkdirSync(OUT, { recursive: true });

const original = readFileSync(resolve(root, SRC), 'utf8');
if (SRC === 'agencia.html') copyFileSync(resolve(root, 'agencia.html'), resolve(root, 'agencia.bundle.html'));

// Cabecera original sin lo del bundle (su estilo de "Unpacking…" y el aviso <noscript>).
let head = original.slice(original.indexOf('<head>') + 6, original.indexOf('</head>'));
head = head.replace(/\s*<style>\*\{margin: 0;padding: 0;box-sizing: border-box;\}body\{background: #faf9f5;display: flex;[\s\S]*?<\/style>/, '')
           .replace(/\s*<noscript>[\s\S]*?<\/noscript>/, '');

const b = await chromium.launch();
const page = await (await b.newContext({ viewport: { width: 1280, height: 900 } })).newPage();
await page.route(/google-analytics|googletagmanager|facebook|clarity/, r => r.abort());
await page.goto(`http://localhost:8765/${SRC}`, { waitUntil: 'networkidle' });
await page.waitForFunction(() => document.documentElement.getAttribute('data-rtfx') === '1', null, { timeout: 20000 });

const snap = await page.evaluate(async () => {
  const toB64 = async url => { const buf = await (await fetch(url)).arrayBuffer(); let s = ''; const a = new Uint8Array(buf); for (let i = 0; i < a.length; i += 32768) s += String.fromCharCode.apply(null, a.subarray(i, i + 32768)); return btoa(s); };
  const blobs = {};
  for (const img of document.images) if (img.src.startsWith('blob:') && !blobs[img.src]) blobs[img.src] = { type: (await (await fetch(img.src)).blob()).type, b64: await toB64(img.src) };
  // Estilos: fuera los del bundle (placeholders, <x-dc>) y el que inyecta el script de animaciones (se vuelve a inyectar solo).
  const styles = [...document.querySelectorAll('style')].map(s => s.textContent)
    .filter(t => !t.includes('.sc-placeholder') && !t.startsWith('x-dc{') && !t.includes('.rv{opacity:0'));
  const body = document.body.cloneNode(true);
  body.querySelectorAll('script, x-dc, #__bundler_loading, #__bundler_placeholder, #__bundler_thumbnail, [data-dc-script]').forEach(e => e.remove());
  // Marcas del script de animaciones: se quitan para que al cargar las vuelva a poner (y anime igual).
  body.querySelectorAll('.rv, .rv-ico, .rv-card, .in').forEach(e => e.classList.remove('rv', 'rv-ico', 'rv-card', 'in'));
  body.querySelectorAll('[class=""]').forEach(e => e.removeAttribute('class'));
  return { blobs, styles, body: body.innerHTML, bodyAttrs: [...document.body.attributes].map(a => `${a.name}="${a.value}"`).join(' ') };
});
await b.close();

const save = (buf, ext) => { const h = createHash('sha1').update(buf).digest('hex').slice(0, 10); writeFileSync(resolve(OUT, `${h}.${ext}`), buf); return `/assets/agencia/${h}.${ext}`; };
let body = snap.body;
for (const [url, { type, b64 }] of Object.entries(snap.blobs)) {
  let buf = Buffer.from(b64, 'base64'), path;
  if (/png|jpe?g/.test(type)) {
    const tmp = resolve(OUT, 'tmp.' + (type.includes('png') ? 'png' : 'jpg'));
    writeFileSync(tmp, buf);
    execFileSync('cwebp', ['-quiet', '-q', '82', tmp, '-o', tmp + '.webp']);
    path = save(readFileSync(tmp + '.webp'), 'webp'); unlinkSync(tmp); unlinkSync(tmp + '.webp');
  } else path = save(buf, (type.split('/')[1] || 'bin').replace('svg+xml', 'svg'));
  body = body.split(url).join(path);
}
// Fuentes en base64 → archivos woff2.
let css = snap.styles.join('\n').replace(/url\((["']?)data:font\/woff2;base64,([^)"']+)\1\)/g, (_, q, d) => `url(${save(Buffer.from(d, 'base64'), 'woff2')})`);

const html = `<!DOCTYPE html>
<html lang="es">
<head>${head}
  <style>${css}</style>
</head>
<body${snap.bodyAttrs ? ' ' + snap.bodyAttrs : ''}>
${body}
</body>
</html>
`;
writeFileSync(resolve(root, 'agencia.html'), html);
console.log(`agencia.html: ${(original.length / 1024).toFixed(0)} KB → ${(html.length / 1024).toFixed(0)} KB; imágenes ${Object.keys(snap.blobs).length}; respaldo agencia.bundle.html`);
