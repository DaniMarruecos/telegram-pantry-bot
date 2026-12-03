// Test de humo: juega la partida entera en un móvil emulado y falla si algo se rompe.
// Uso: node regalo/smoke.test.js [carpeta_para_capturas]
const { chromium, devices } = require('playwright');
const path = require('path');
const shots = process.argv[2];

(async () => {
  const browser = await chromium.launch();

  // Maquetación: en varios tamaños de móvil el canvas ocupa el ancho y el botón clave se ve sin hacer scroll
  for (const [w, h] of [[320, 568], [360, 640], [375, 667], [390, 844], [412, 915]]) {
    const pg = await (await browser.newContext({ viewport: { width: w, height: h }, hasTouch: true, isMobile: true })).newPage();
    await pg.goto('file://' + path.join(__dirname, 'index.html'));
    await pg.evaluate(() => localStorage.setItem('pelicula', '{"reels":[1,1,1,0],"intro":1}')); await pg.reload();
    const visible = async (donde, txt) => {
      const b = await pg.locator('#panel button', { hasText: txt }).first().boundingBox();
      if (!b || b.y + b.height > h + 1) throw new Error(`${w}x${h} ${donde}: el botón «${txt}» queda fuera de la pantalla`);
      if (await pg.evaluate(() => document.documentElement.scrollWidth > innerWidth)) throw new Error(`${w}x${h} ${donde}: desborda a lo ancho`);
    };
    const ancho = async donde => { const c = await pg.locator('canvas').boundingBox(); if (c.width < Math.min(w, h - 245) - 1) throw new Error(`${w}x${h} ${donde}: canvas pequeño (${c.width})`); };
    const entra = async n => { await pg.locator('#panel button', { hasText: 'Seguir rodando' }).click(); await pg.locator('#panel button', { hasText: 'Plató ' + n }).click(); while (await pg.locator('#panel button').count() === 1 && await pg.locator('#panel button', { hasText: '▶' }).count()) await pg.locator('#panel button').click(); };
    await pg.locator('#panel button', { hasText: 'Seguir rodando' }).click(); await visible('estudio', 'Plató 4'); await pg.reload();
    await entra(1); await ancho('patio');
    await pg.reload(); await entra(2); await visible('cola', 'Falso');
    await pg.reload(); await entra(3); await ancho('escaparate'); await visible('escaparate', 'Pista');
    await pg.reload(); await entra(4); await ancho('callejón'); await visible('callejón', 'CHAS');
    await pg.context().close();
  }
  const page = await (await browser.newContext({ ...devices['iPhone 13'] })).newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.join(__dirname, 'index.html'));
  const shot = async n => { if (shots) await page.screenshot({ path: path.join(shots, n + '.png') }); };
  const btn = async txt => page.locator('#panel button', { hasText: txt }).first().click();
  const skip = async () => { while (await page.locator('#panel button', { hasText: /▶/ }).count() === 1 && await page.locator('#panel button').count() === 1) await btn('▶'); };
  const tap = async (x, y) => { const b = await page.locator('canvas').boundingBox(); await page.mouse.click(b.x + x / 180 * b.width, b.y + y / 180 * b.height); };
  const reels = () => page.evaluate(() => window.__g.reels.join(''));

  await shot('00-titulo');
  await btn('Empezar'); for (let i = 0; i < 4; i++) await btn('▶');
  await page.waitForTimeout(1900); await shot('01-entrada-a'); await page.waitForTimeout(1600); await shot('01-entrada-b');
  await skip(); await shot('02-plato');

  // Escena 1 (parejas): una pareja equivocada primero (debe cerrarse sola) y luego todas las buenas
  await btn('Plató 1'); await skip();
  const card = i => [9 + (i % 3) * 58 + 23, 16 + Math.floor(i / 3) * 41 + 16];
  const mazo = await page.evaluate(() => window.__g.mem.cards.map(c => c.k));
  const mal = mazo.findIndex(k => k !== mazo[0]);
  await tap(...card(0)); await tap(...card(mal)); await shot('10-patio'); await page.waitForTimeout(1100);
  if (await page.evaluate(() => window.__g.mem.cards.some(c => c.open))) throw new Error('escena 1: la pareja equivocada no se cierra');
  for (const k of [...new Set(mazo)]) { await tap(...card(mazo.indexOf(k))); await tap(...card(mazo.lastIndexOf(k))); }
  await page.waitForTimeout(900);
  await skip(); if (await reels() !== '1000') throw new Error('escena 1 no da rollo');

  // Escena 2: responde siempre la primera opción (hay fallos a propósito) y debe terminar igual
  await btn('Plató 2'); await skip();
  for (let i = 0; i < 8; i++) { if (i === 2) await shot('20-cola-personal'); if (i === 0) await shot('21-cola'); await page.locator('#panel button[data-a="a"]').first().click(); await btn('Continuar'); }
  await skip(); if (await reels() !== '1100') throw new Error('escena 2 no da rollo');

  // Persistencia: recargar a mitad de partida conserva los rollos, y un guardado corrupto no rompe
  await page.reload(); await btn('Seguir rodando');
  if (await reels() !== '1100') throw new Error('el progreso no sobrevive a recargar');
  await page.evaluate(() => localStorage.setItem('pelicula', '{"reels":"x"}')); await page.reload();
  if (await reels() !== '0000') throw new Error('guardado corrupto mal gestionado');
  await page.evaluate(() => localStorage.setItem('pelicula', '{"reels":[1,1,0,0],"intro":1}')); await page.reload(); await btn('Seguir rodando');

  // Escena 3: toque en falso + pista + las 5 diferencias
  await btn('Plató 3'); await skip();
  const slot = k => k < 8 ? [12 + (k % 4) * 39 + 19, 94 + 6 + Math.floor(k / 4) * 27 + 13] : [12 + (k - 8) * 78 + 39, 94 + 70];
  await tap(...slot(2)); await btn('pista'); await shot('30-escaparate');
  for (const k of [0, 1, 3, 6, 9]) await tap(...slot(k));
  await skip(); if (await reels() !== '1110') throw new Error('escena 3 no da rollo');

  // Escena 4: pulsa cuando hay nota en el marco
  await btn('Plató 4'); await skip();
  await page.waitForTimeout(2500); await shot('40-callejon');
  await page.evaluate(() => new Promise(res => { const iv = setInterval(() => { const g = window.__g; if (g.rit.fin) { clearInterval(iv); res(); } else if (g.rit.due()) document.querySelector('[data-a="s"]').click(); }, 40); }));
  await page.waitForTimeout(800); await skip();
  if (await reels() !== '1111') throw new Error('escena 4 no da rollo');

  // Final
  await skip(); await shot('50-estreno');
  await page.fill('#resp', 'París'); await btn('Comprobar');
  if (await page.locator('.ticket').count()) throw new Error('acepta una ciudad incorrecta');
  await page.fill('#resp', 'Roma'); await btn('pista');
  if (await page.inputValue('#resp') !== 'Roma') throw new Error('pedir pista borra lo escrito');
  await btn('pista'); await btn('pista');
  if (!await page.locator('#panel button', { hasText: 'Ver la respuesta' }).count()) throw new Error('sin salida tras las 3 pistas');
  await page.fill('#resp', 'nueva york'); await btn('Comprobar');
  if (!(await page.locator('.ticket').innerText()).includes('NUEVA YORK')) throw new Error('no aparecen los billetes');
  await page.waitForTimeout(600); await shot('51-premio');
  const ny = await page.evaluate(() => ['Nueva York', 'NEW YORK', 'ny', 'N.Y.', 'Nueva-York', 'nyc', 'Nueva York, EEUU', 'la Gran Manzana'].every(window.__g.esNY) && !['Boston', '', 'York'].some(window.__g.esNY));
  if (!ny) throw new Error('validación de la ciudad incorrecta');
  const pistas = await page.evaluate(() => { const m = window.__g.music; return ['estudio', 'patio', 'cine', 'joyeria', 'final'].every(n => { m.play(n); return m.cur && m.cur.mel.total > 0 && m.cur.mel.total % m.cur.bass.total === 0 && m.cur.mel.notes.every(x => x.f > 60 && x.f < 2200); }); });
  if (!pistas) throw new Error('alguna pista de música está mal escrita');
  if (errors.length) throw new Error('errores JS: ' + errors.join(' | '));
  await browser.close();
  console.log('OK: partida completa sin errores');
})().catch(e => { console.error('FALLO:', e.message); process.exit(1); });
