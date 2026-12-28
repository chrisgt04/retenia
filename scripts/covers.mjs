// Portadas del blog (1200×630, JPG): gradiente de Retenia, título del artículo y la foto del giro (heroimages/N.png).
// Uso (necesita Playwright; lo toma del repo de la plataforma):
//   node scripts/covers.mjs   →  blog/img/<slug>.jpg
// La lista sale de scripts/blog_posts.py (slug, short_title, cover, audience) vía `python3 scripts/build_blog.py --json`.
import { execFileSync } from 'node:child_process';
import { readFileSync, mkdirSync } from 'node:fs';
import { createRequire } from 'node:module';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const require = createRequire(resolve(root, '../retenia-platform/package.json'));
const { chromium } = require('@playwright/test');

const posts = JSON.parse(execFileSync('python3', ['scripts/build_blog.py', '--json'], { cwd: root, encoding: 'utf8' }));
const b64 = f => readFileSync(resolve(root, f)).toString('base64');
const logo = b64('assets/logo.png');
mkdirSync(resolve(root, 'blog/img'), { recursive: true });

const html = p => `<!doctype html><html><head><meta charset="utf-8"><style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@700&family=Instrument+Sans:wght@600&display=block');
body{margin:0;width:1200px;height:630px;overflow:hidden;position:relative;font-family:'Instrument Sans',sans-serif;color:#fff;
background:radial-gradient(70% 100% at 0% 0%,#1f9371 0%,#0e4a3b 55%,#0a100e 100%)}
.k{position:absolute;left:72px;top:64px;background:rgba(168,235,211,.18);border:1px solid rgba(168,235,211,.45);color:#a8ebd3;border-radius:999px;padding:9px 20px;font-size:24px}
h1{position:absolute;left:72px;top:130px;width:700px;font-family:'Bricolage Grotesque',sans-serif;font-size:62px;line-height:1.04;letter-spacing:-.02em;margin:0}
.logo{position:absolute;left:72px;bottom:58px;height:56px}
.circle{position:absolute;right:40px;bottom:-140px;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,#7fd9b0 0%,#1f9371 70%)}
.fig{position:absolute;right:70px;bottom:0;height:600px}
</style></head><body><span class="k">${p.audience === 'agencias' ? 'Para agencias' : p.audience === 'plazas' ? 'Para plazas' : 'Blog de Retenia'}</span><h1>${p.short_title}</h1>
<div class="circle"></div>${p.cover ? `<img class="fig" src="data:image/png;base64,${b64(`heroimages/${p.cover}.png`)}">` : ''}
<img class="logo" src="data:image/png;base64,${logo}"></body></html>`;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1200, height: 630 } });
for (const p of posts) {
  await page.setContent(html(p), { waitUntil: 'networkidle' });
  await page.waitForTimeout(400);
  await page.screenshot({ path: resolve(root, `blog/img/${p.slug}.jpg`), type: 'jpeg', quality: 82 });
  console.log('portada →', `blog/img/${p.slug}.jpg`);
}
await browser.close();
